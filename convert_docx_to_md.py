import sys
import os
import zipfile
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional, Tuple


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def _qn(tag: str) -> str:
    # Qualify a WordprocessingML tag, e.g. 'p' -> '{w_ns}p'
    return f"{{{W_NS}}}{tag}"


def _qnr(tag: str) -> str:
    # Qualify a Relationships tag
    return f"{{{R_NS}}}{tag}"


def read_zip_xml(zz: zipfile.ZipFile, path: str) -> Optional[ET.ElementTree]:
    try:
        with zz.open(path) as fp:
            return ET.parse(fp)
    except KeyError:
        return None


def extract_text_runs(p: ET.Element) -> List[Tuple[str, bool, bool]]:
    # Returns list of (text, is_bold, is_italic)
    runs: List[Tuple[str, bool, bool]] = []
    for r in p.findall(_qn("r")):
        rPr = r.find(_qn("rPr"))
        is_bold = rPr is not None and rPr.find(_qn("b")) is not None
        is_italic = rPr is not None and rPr.find(_qn("i")) is not None

        texts = r.findall(_qn("t"))
        # Handle line breaks within run
        brs = r.findall(_qn("br"))
        if texts:
            for t in texts:
                txt = t.text or ""
                runs.append((txt, is_bold, is_italic))
        # Represent explicit <w:br/> as newline
        for _ in brs:
            runs.append(("\n", False, False))
    return runs


def runs_to_markdown(runs: List[Tuple[str, bool, bool]]) -> str:
    out_parts: List[str] = []
    for text, is_bold, is_italic in runs:
        fragment = text
        # Escape pipe in tables and some markdown reserved characters minimally
        fragment = fragment.replace("|", "\\|")
        if is_bold and is_italic:
            fragment = f"***{fragment}***"
        elif is_bold:
            fragment = f"**{fragment}**"
        elif is_italic:
            fragment = f"*{fragment}*"
        out_parts.append(fragment)
    return "".join(out_parts)


def detect_heading_level(p: ET.Element) -> Optional[int]:
    pPr = p.find(_qn("pPr"))
    if pPr is None:
        return None
    pStyle = pPr.find(_qn("pStyle"))
    if pStyle is None:
        return None
    style_val = pStyle.get(_qn("val")) or pStyle.get("w:val")
    if not style_val:
        return None
    # Common Word heading styles: Heading1..Heading9, Title
    if style_val.lower() == "title":
        return 1
    if style_val.lower().startswith("heading"):
        try:
            level = int(style_val[len("heading"):])
            return max(1, min(level, 6))
        except ValueError:
            return None
    return None


def detect_list_info(p: ET.Element) -> Optional[Tuple[int, bool]]:
    # Returns (indent_level, is_ordered)
    pPr = p.find(_qn("pPr"))
    if pPr is None:
        return None
    numPr = pPr.find(_qn("numPr"))
    if numPr is None:
        return None
    ilvl_el = numPr.find(_qn("ilvl"))
    ilvl = 0
    if ilvl_el is not None:
        ilvl_str = ilvl_el.get(_qn("val")) or ilvl_el.get("w:val")
        if ilvl_str and ilvl_str.isdigit():
            ilvl = int(ilvl_str)
    # We don't fully parse numbering.xml formats; default to unordered
    # Heuristic: if a numFmt could be detected as decimal then ordered. Skipped for simplicity here.
    is_ordered = False
    return (ilvl, is_ordered)


def paragraph_to_md(p: ET.Element) -> str:
    heading_level = detect_heading_level(p)
    runs = extract_text_runs(p)
    text = runs_to_markdown(runs).strip()
    if not text:
        return ""
    if heading_level:
        return f"{'#' * heading_level} {text}"

    list_info = detect_list_info(p)
    if list_info is not None:
        ilvl, is_ordered = list_info
        indent = "  " * ilvl
        bullet = "1." if is_ordered else "-"
        return f"{indent}{bullet} {text}"

    return text


def table_to_md(tbl: ET.Element) -> str:
    # Convert a table: first row as header, others as rows
    rows = tbl.findall(_qn("tr"))
    if not rows:
        return ""
    def row_cells(tr: ET.Element) -> List[str]:
        texts: List[str] = []
        for tc in tr.findall(_qn("tc")):
            cell_text_parts: List[str] = []
            # A cell may contain multiple paragraphs
            for p in tc.findall(_qn("p")):
                runs = extract_text_runs(p)
                cell_text_parts.append(runs_to_markdown(runs).strip())
            cell_text = "<br/>".join([t for t in cell_text_parts if t])
            # Escape pipes
            texts.append(cell_text.replace("|", "\\|"))
        return texts

    header = row_cells(rows[0])
    if not header:
        return ""
    md_lines = []
    md_lines.append("| " + " | ".join(header) + " |")
    md_lines.append("| " + " | ".join(["---" for _ in header]) + " |")
    for tr in rows[1:]:
        cells = row_cells(tr)
        # Normalize row length
        if len(cells) < len(header):
            cells += [""] * (len(header) - len(cells))
        md_lines.append("| " + " | ".join(cells[:len(header)]) + " |")
    return "\n".join(md_lines)


def convert_docx_to_markdown(input_path: str) -> str:
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    with zipfile.ZipFile(input_path) as zz:
        doc = read_zip_xml(zz, "word/document.xml")
        if doc is None:
            raise RuntimeError("Invalid DOCX: missing word/document.xml")

        root = doc.getroot()

        md_lines: List[str] = []
        # Word document body
        body = root.find(_qn("body"))
        if body is None:
            return ""

        for child in body:
            tag = child.tag
            if tag == _qn("p"):
                line = paragraph_to_md(child)
                md_lines.append(line)
                md_lines.append("")  # blank line between paragraphs
            elif tag == _qn("tbl"):
                md_lines.append(table_to_md(child))
                md_lines.append("")
            else:
                # Unhandled element type; skip
                pass

        # Cleanup consecutive blank lines
        cleaned: List[str] = []
        prev_blank = False
        for line in md_lines:
            blank = (line.strip() == "")
            if blank and prev_blank:
                continue
            cleaned.append(line)
            prev_blank = blank
        return "\n".join(cleaned).strip() + "\n"


def main(argv: List[str]) -> int:
    if len(argv) < 2:
        print("Usage: python convert_docx_to_md.py <input.docx> [output.md]", file=sys.stderr)
        return 2
    input_path = argv[1]
    if len(argv) >= 3:
        output_path = argv[2]
    else:
        base, _ = os.path.splitext(input_path)
        output_path = base + ".md"

    try:
        markdown = convert_docx_to_markdown(input_path)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    # Ensure output directory exists
    out_dir = os.path.dirname(output_path)
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown)

    # Print to screen as well
    print(markdown)
    print(f"\n[Saved] {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))


