import streamlit as st
from pypdf import PdfReader, PdfWriter
import io
import re

def parse_page_ranges(range_str, total_pages):
    """
    Parses a string like "1, 3, 5-10" into a list of 0-based page indices.
    """
    pages = set()
    parts = re.split(r'[,\s]+', range_str.strip())
    
    for part in parts:
        if not part:
            continue
        if '-' in part:
            try:
                start, end = map(int, part.split('-'))
                # 1-based to 0-based
                for p in range(start - 1, end):
                    if 0 <= p < total_pages:
                        pages.add(p)
            except ValueError:
                raise ValueError(f"잘못된 범위 형식: {part}")
        else:
            try:
                p = int(part) - 1
                if 0 <= p < total_pages:
                    pages.add(p)
            except ValueError:
                raise ValueError(f"잘못된 페이지 번호: {part}")
    
    return sorted(list(pages))

def main():
    st.set_page_config(page_title="PDF 페이지 추출기", page_icon="📄")
    
    st.title("📄 PDF 페이지 추출 도구")
    st.write("PDF 파일에서 원하는 페지만 골라 새로운 파일을 만듭니다.")
    
    uploaded_file = st.file_uploader("PDF 파일을 업로드하세요", type="pdf")
    
    if uploaded_file is not None:
        try:
            reader = PdfReader(uploaded_file)
            total_pages = len(reader.pages)
            
            st.info(f"선택된 파일: {uploaded_file.name} (총 {total_pages}페이지)")
            
            page_range = st.text_input("추출할 페이지를 입력하세요 (예: 1, 3, 5-10)", "")
            
            if st.button("PDF 추출하기"):
                if not page_range:
                    st.warning("페이지 범위를 입력해 주세요.")
                else:
                    try:
                        target_indices = parse_page_ranges(page_range, total_pages)
                        
                        if not target_indices:
                            st.error("유효한 페이지 번호가 없거나 범위가 잘못되었습니다.")
                        else:
                            writer = PdfWriter()
                            for idx in target_indices:
                                writer.add_page(reader.pages[idx])
                            
                            # 메모리 버퍼에 저장
                            output_buffer = io.BytesIO()
                            writer.write(output_buffer)
                            output_buffer.seek(0)
                            
                            st.success(f"성공! {len(target_indices)}개의 페이지가 준비되었습니다.")
                            
                            st.download_button(
                                label="추출된 PDF 다운로드",
                                data=output_buffer,
                                file_name=f"extracted_{uploaded_file.name}",
                                mime="application/pdf"
                            )
                            
                    except ValueError as ve:
                        st.error(str(ve))
                    except Exception as e:
                        st.error(f"처리 중 오류 발생: {e}")
                        
        except Exception as e:
            st.error(f"PDF 파일을 읽을 수 없습니다: {e}")

if __name__ == "__main__":
    main()
