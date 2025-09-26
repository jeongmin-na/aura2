# Aura2 - DLD 문서 처리 및 AI 프롬프트 생성 도구

## 프로젝트 개요

Aura2는 워드 문서로 작성된 상세 설계서(DLD)를 AI 코딩 에디터인 Cursor AI에서 사용할 수 있는 최적화된 프롬프트로 변환하는 도구입니다. 5G OAM 시스템 개발을 위한 전문적인 코딩 지시문을 자동 생성합니다.

## 주요 기능

### 1. DOCX to Markdown 변환기
- 워드 문서를 마크다운 형식으로 변환
- 순수 Python 구현 (외부 의존성 없음)
- 테이블, 헤딩, 리스트, 텍스트 서식 지원

### 2. AI 프롬프트 생성기
- DLD 요구사항 자동 추출 및 구조화
- 시스템 프롬프트와 Few-Shot 예제 통합
- Cursor AI 최적화된 코딩 지시문 생성

### 3. 계산기 구현 예제
- DLD 설계서 기반 계산기 프로그램
- 사칙연산, 예외 처리, 연속 계산 지원
- 테스트 케이스 포함

## 파일 구조
aura2/
├── data/ # DLD 문서 저장소
│ ├── 5G_OAM_DLD_Template.docx
│ ├── 5G_OAM_DLD_Template.md
│ └── cal_dld.md
├── prompt/ # 프롬프트 파일들
│ ├── system_prompt.md # 시스템 프롬프트
│ ├── few_shot_prompt.md # Few-Shot 예제
│ └── gen_prompt.md # 생성된 최종 프롬프트
├── convert_docx_to_md.py # DOCX → Markdown 변환기
├── prompt_generator.py # 프롬프트 생성기
├── cal.py # 계산기 구현체
├── sequence_diagram.html # 시퀀스 다이어그램 (HTML)
├── sequence_diagram.md # 시퀀스 다이어그램 (Markdown)
└── README.md # 프로젝트 문서

## 사용 방법

### 1. DOCX to Markdown 변환

```bash
# 기본 사용법
python convert_docx_to_md.py <입력파일.docx> [출력파일.md]

# 예시
python convert_docx_to_md.py "data/5G_OAM_DLD_Template.docx" "data/5G_OAM_DLD_Template.md"
```

**매개변수:**
- `입력파일.docx`: 변환할 워드 문서 경로
- `출력파일.md`: 생성할 마크다운 파일 경로 (선택사항, 미지정시 자동 생성)

**출력:**
- 변환된 마크다운 파일이 지정된 경로에 저장됩니다
- 콘솔에 변환된 내용이 출력됩니다

### 2. AI 프롬프트 생성

```bash
# 기본 사용법
python prompt_generator.py <DLD파일.md> [출력파일.md]

# 예시
python prompt_generator.py 5G_OAM_DLD_Template.md gen_prompt.md
```

**매개변수:**
- `DLD파일.md`: 변환된 DLD 마크다운 파일명
- `출력파일.md`: 생성할 프롬프트 파일명 (선택사항, 기본값: gen_prompt.md)

**출력:**
- `prompt/gen_prompt.md` 파일이 생성됩니다
- Cursor AI에서 사용할 수 있는 최적화된 프롬프트가 포함됩니다

### 3. 계산기 프로그램 실행

```bash
# 대화형 모드
python cal.py

# 테스트 모드 (DLD 설계서의 테스트 케이스 실행)
python cal.py --test
```

**대화형 모드 명령어:**
- 수식 입력: `2 + 3`
- 이력 보기: `history`
- 종료: `quit`

## 전체 워크플로우

### 1단계: DLD 문서 변환
```bash
# 워드 문서를 마크다운으로 변환
python convert_docx_to_md.py "data/your_dld.docx" "data/your_dld.md"
```

### 2단계: AI 프롬프트 생성
```bash
# 변환된 DLD로 최적화된 프롬프트 생성
python prompt_generator.py your_dld.md gen_prompt.md
```

### 3단계: Cursor AI에서 사용
- `prompt/gen_prompt.md` 파일을 Cursor AI 채팅에 복사하여 사용
- 5G OAM 시스템 개발을 위한 전문적인 코딩 지시문 활용

## 주요 특징

### DOCX 변환기 특징
- **순수 Python**: 외부 라이브러리 의존성 없음
- **완전한 파싱**: 테이블, 헤딩, 리스트, 텍스트 서식 지원
- **에러 처리**: 잘못된 파일 형식에 대한 안전한 처리

### 프롬프트 생성기 특징
- **요구사항 자동 추출**: DLD에서 구조화된 요구사항 추출
- **도메인 특화**: 5G 통신 및 OAM 전문 지식 통합
- **Cursor AI 최적화**: Cursor AI의 특성을 고려한 프롬프트 생성
- **제약 조건**: DLD에 명시되지 않은 기능은 생성하지 않음

### 계산기 구현 특징
- **DLD 기반 설계**: 설계서의 모든 요구사항 구현
- **모듈화 구조**: 입력/연산/출력 모듈 분리
- **예외 처리**: 0으로 나누기, 잘못된 입력 등 처리
- **테스트 케이스**: 설계서의 모든 테스트 케이스 통과

## 요구사항

- Python 3.6 이상
- 표준 라이브러리만 사용 (외부 의존성 없음)

## 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 연락처

프로젝트 관련 문의사항이 있으시면 GitHub Issues를 통해 연락해주세요.

---

**Aura2** - DLD 문서를 AI 프롬프트로 변환하는 스마트한 도구 ��