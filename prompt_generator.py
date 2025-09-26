#!/usr/bin/env python3
"""
Enhanced Prompt Generator for Cursor AI
Combines DLD document content with system prompts and few-shot examples
to generate optimized coding instructions for 5G OAM development.
"""

import os
import sys
from typing import Dict, List, Optional
from datetime import datetime


class PromptGenerator:
    def __init__(self, base_dir: str = "."):
        self.base_dir = base_dir
        self.prompt_dir = os.path.join(base_dir, "prompt")
        self.data_dir = os.path.join(base_dir, "data")
        
    def read_file(self, file_path: str) -> str:
        """Read file content with UTF-8 encoding."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read().strip()
        except FileNotFoundError:
            print(f"Warning: File not found: {file_path}")
            return ""
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")
            return ""
    
    def load_system_prompt(self) -> str:
        """Load system prompt from prompt/system_prompt.md"""
        system_prompt_path = os.path.join(self.prompt_dir, "system_prompt.md")
        return self.read_file(system_prompt_path)
    
    def load_few_shot_prompt(self) -> str:
        """Load few-shot examples from prompt/few_shot_prompt.md"""
        few_shot_path = os.path.join(self.prompt_dir, "few_shot_prompt.md")
        return self.read_file(few_shot_path)
    
    def load_dld_content(self, dld_file: str) -> str:
        """Load DLD document content from data directory"""
        dld_path = os.path.join(self.data_dir, dld_file)
        return self.read_file(dld_path)
    
    def extract_requirements(self, dld_content: str) -> Dict[str, List[str]]:
        """Extract structured requirements from DLD content."""
        requirements = {
            "system_overview": [],
            "functional_requirements": [],
            "data_structures": [],
            "interfaces": [],
            "test_requirements": []
        }
        
        lines = dld_content.split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Section headers
            if line.startswith('# 1. 시스템 개요'):
                current_section = "system_overview"
            elif line.startswith('# 2. 기능 설계'):
                current_section = "functional_requirements"
            elif line.startswith('# 3. 데이터 구조 설계'):
                current_section = "data_structures"
            elif line.startswith('# 4. 인터페이스 설계'):
                current_section = "interfaces"
            elif line.startswith('# 6. 테스트 항목'):
                current_section = "test_requirements"
            elif line.startswith('#'):
                # Other headers - reset section
                current_section = None
            elif current_section and (line.startswith('-') or line.startswith('*')):
                # Bullet points under current section
                requirements[current_section].append(line[1:].strip())
            elif current_section and line and not line.startswith('#'):
                # Regular content under current section
                requirements[current_section].append(line)
        
        return requirements
    
    def generate_enhanced_prompt(self, dld_file: str) -> str:
        """Generate enhanced prompt combining all components."""
        
        # Load all components
        system_prompt = self.load_system_prompt()
        few_shot_prompt = self.load_few_shot_prompt()
        dld_content = self.load_dld_content(dld_file)
        
        if not dld_content:
            raise ValueError(f"Could not load DLD content from {dld_file}")
        
        # Extract structured requirements
        requirements = self.extract_requirements(dld_content)
        
        # Generate enhanced prompt (instruction only, no code examples)
        enhanced_prompt = f"""# Cursor AI Coding Instructions for 5G OAM Development

## Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
## Source DLD: {dld_file}

---

## ROLE AND EXPERTISE

You are an expert software engineer specializing in 5G telecommunications and OAM (Operations, Administration, and Maintenance) systems. You have deep knowledge of:

- 5G NR (New Radio) protocols and standards
- OAM functions including installation, configuration, performance monitoring, and fault management
- C++ programming for embedded systems
- Real-time system design patterns
- Network management protocols (NETCONF, gRPC, SNMP)

---

## CODING STANDARDS AND GUIDELINES

### C++ Style Guide
- Use modern C++17/20 features where appropriate
- Follow RAII principles for resource management
- Prefer smart pointers over raw pointers
- Use const-correctness throughout
- Implement proper exception handling
- Follow Google C++ Style Guide for naming conventions

### Architecture Patterns
- Implement Observer pattern for event handling
- Use Factory pattern for object creation
- Apply Singleton pattern for global managers
- Implement Command pattern for OAM operations
- Use State pattern for device state management

### Performance Requirements
- Real-time response: < 100ms for critical operations
- Memory efficiency: Minimize dynamic allocations
- Thread safety: Use proper synchronization primitives
- Scalability: Support up to 10,000 managed devices

---

## PROJECT REQUIREMENTS (from DLD)

### 1. System Overview
{chr(10).join(f"- {req}" for req in requirements['system_overview']) if requirements['system_overview'] else "- No specific system overview requirements found"}

### 2. Functional Requirements
{chr(10).join(f"- {req}" for req in requirements['functional_requirements']) if requirements['functional_requirements'] else "- No specific functional requirements found"}

### 3. Data Structure Requirements
{chr(10).join(f"- {req}" for req in requirements['data_structures']) if requirements['data_structures'] else "- No specific data structure requirements found"}

### 4. Interface Requirements
{chr(10).join(f"- {req}" for req in requirements['interfaces']) if requirements['interfaces'] else "- No specific interface requirements found"}

### 5. Test Requirements
{chr(10).join(f"- {req}" for req in requirements['test_requirements']) if requirements['test_requirements'] else "- No specific test requirements found"}

---

## CODING INSTRUCTIONS

Based on the above requirements, generate complete, production-ready C++ code that:

### Implementation Guidelines:
1. **ONLY implement functions explicitly specified in the DLD requirements above**
2. **DO NOT add features or functions not mentioned in the DLD document**
3. **Follow the coding standards** outlined above
4. **Implement proper error handling** for all OAM operations
5. **Meet performance requirements** for real-time 5G systems
6. **Include comprehensive testing** as specified in the requirements
7. **Provide detailed documentation** for all public interfaces

### Key Implementation Areas (based on DLD):
{self._get_implementation_areas(requirements)}

### Output Format Requirements:
- Complete header files with proper includes and guards
- Implementation files with full functionality
- Unit test files with comprehensive test cases
- Documentation with usage examples
- Performance considerations and optimization notes

### Code Quality Requirements:
- Code must be production-ready and immediately compilable
- Follow modern C++ best practices for embedded systems development
- Implement proper resource management and exception handling
- Use appropriate design patterns for OAM operations
- Ensure thread safety for concurrent operations

### Important Constraints:
- **DO NOT generate code for features not specified in the DLD requirements**
- **ONLY implement what is explicitly mentioned in the project requirements above**
- **Focus on the specific OAM functions listed in the functional requirements**
- **Ensure all generated code aligns with the data structure and interface requirements**

Generate code that strictly adheres to the DLD specifications and follows the established coding standards.
"""
        
        return enhanced_prompt
    
    def _get_implementation_areas(self, requirements: Dict[str, List[str]]) -> str:
        """Extract implementation areas from requirements."""
        areas = []
        
        # Extract from functional requirements
        for req in requirements['functional_requirements']:
            if '설치 관리' in req or 'SW 다운로드' in req or '업그레이드' in req or '롤백' in req:
                areas.append("- **Installation Management**: Software download, upgrade, rollback")
            elif '구성 관리' in req or '파라미터 설정' in req or '동기화' in req:
                areas.append("- **Configuration Management**: Parameter setting, validation, synchronization")
            elif '성능 관리' in req or '통계 수집' in req or 'KPI' in req:
                areas.append("- **Performance Monitoring**: KPI collection, threshold monitoring, reporting")
            elif '장애 관리' in req or '알람' in req or '로그 수집' in req:
                areas.append("- **Fault Management**: Alarm detection, log collection, fault isolation")
        
        # Remove duplicates and return
        unique_areas = list(dict.fromkeys(areas))
        return '\n'.join(unique_areas) if unique_areas else "- **General OAM Functions**: As specified in the requirements above"
    
    def save_enhanced_prompt(self, enhanced_prompt: str, output_file: str = "gen_prompt.md") -> str:
        """Save enhanced prompt to file."""
        output_path = os.path.join(self.prompt_dir, output_file)
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(enhanced_prompt)
            return output_path
        except Exception as e:
            print(f"Error saving enhanced prompt: {e}")
            return ""
    
    def generate_and_save(self, dld_file: str, output_file: str = "gen_prompt.md") -> str:
        """Generate enhanced prompt and save to file."""
        try:
            enhanced_prompt = self.generate_enhanced_prompt(dld_file)
            output_path = self.save_enhanced_prompt(enhanced_prompt, output_file)
            
            if output_path:
                print(f"Enhanced prompt generated successfully: {output_path}")
                return output_path
            else:
                print("Failed to save enhanced prompt")
                return ""
                
        except Exception as e:
            print(f"Error generating enhanced prompt: {e}")
            return ""


def main():
    if len(sys.argv) < 2:
        print("Usage: python prompt_generator.py <dld_file.md> [output_file.md]")
        print("Example: python prompt_generator.py 5G_OAM_DLD_Template.md gen_prompt.md")
        sys.exit(1)
    
    dld_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "gen_prompt.md"
    
    generator = PromptGenerator()
    output_path = generator.generate_and_save(dld_file, output_file)
    
    if output_path:
        print(f"\nEnhanced prompt saved to: {output_path}")
        print("\nYou can now use this prompt with Cursor AI for 5G OAM development.")
    else:
        print("Failed to generate enhanced prompt")
        sys.exit(1)


if __name__ == "__main__":
    main()
