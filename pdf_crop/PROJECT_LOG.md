# PDF Crop Project Log

## 1. 개요 (Overview)
- **목적 (Purpose)**: PDF 파일에서 특정 페이지만 추출하여 새로운 PDF로 저장하는 도구 개발.
- **Goal**: Developing a tool to extract specific pages from a PDF file and save them as a new PDF.

## 2. 주요 기능 (Main Features)
- **GUI 버전 (`pdf_crop_gui.py`)**:
    - 파일 탐색기를 통한 PDF 선택. (Select PDF via file explorer.)
    - 실시간 총 페이지 수 표시. (Real-time total page count display.)
    - 범위 지정 추출 지원 (예: 1, 3, 5-10). (Support for range-based extraction.)
- **Web 버전 (`streamlit_app.py`)**:
    - 브라우저 기반의 현대적인 인터페이스. (Modern browser-based interface.)
    - 설치 및 실행이 간편함. (Easy to install and run.)
- **CLI 버전 (`pdf_extract_cli.py`)**:
    - 터미널 명령어를 통한 빠른 작업. (Fast operation via terminal commands.)
    - 자동화 스크립트 활용 가능. (Can be used in automation scripts.)

## 3. 설치 및 실행 (Installation & Execution)
### 필수 라이브러리 (Dependencies)
```bash
pip install pypdf streamlit
```

### 실행 방법 (How to Run)
- **Web (Streamlit)**: `streamlit run streamlit_app.py`
- **GUI**: `python pdf_crop_gui.py`
- **CLI**: `python pdf_extract_cli.py [input.pdf] [output.pdf] [pages]`
    - 예시 (Example): `python pdf_extract_cli.py sample.pdf result.pdf 1-3,5`

## 4. 업데이트 내역 (Update History)
- **2026-04-11**: 
    - `pypdf` 라이브러리 설치 및 연동. (Installed and integrated `pypdf`.)
    - CLI 도구(`pdf_extract_cli.py`) 신규 생성. (Created new CLI tool.)
    - GUI(`pdf_crop_gui.py`) 페이지 정보 표시 기능 추가. (Added page info display to GUI.)
    - 파싱 로직 테스트 완료. (Completed parsing logic testing.)
    - Streamlit 기반 웹 애플리케이션(`streamlit_app.py`) 제작. (Created Streamlit-based web app.)
