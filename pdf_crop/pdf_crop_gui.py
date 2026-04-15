import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfReader, PdfWriter
import os
import re

def parse_page_ranges(range_str, total_pages):
    """
    "1, 3, 5-10" 형태의 문자열을 0부터 시작하는 페이지 인덱스 목록으로 변환합니다.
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
                else:
                    print(f"경고: 페이지 {part}이(가) 범위를 벗어났습니다.")
            except ValueError:
                raise ValueError(f"잘못된 페이지 번호: {part}")
    
    return sorted(list(pages))

class PDFCropApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF 페이지 추출 도구")
        self.root.geometry("500x300")
        
        # 파일 경로 변수
        self.input_path = tk.StringVar()
        
        # UI 구성
        tk.Label(root, text="입력 PDF 파일:", font=("Malgun Gothic", 10)).pack(pady=(20, 0))
        
        file_frame = tk.Frame(root)
        file_frame.pack(pady=5, padx=20, fill="x")
        
        tk.Entry(file_frame, textvariable=self.input_path, state="readonly").pack(side="left", expand=True, fill="x")
        tk.Button(file_frame, text="열기", command=self.browse_file).pack(side="right", padx=5)
        
        self.info_label = tk.Label(root, text="", font=("Malgun Gothic", 9), fg="blue")
        self.info_label.pack()
        
        tk.Label(root, text="추출할 페이지 (예: 1, 3, 5-10):", font=("Malgun Gothic", 10)).pack(pady=(10, 0))
        self.pages_entry = tk.Entry(root, width=40)
        self.pages_entry.pack(pady=5)
        
        self.extract_btn = tk.Button(root, text="추출 및 저장하기", command=self.extract_pdf, 
                                     bg="#4CAF50", fg="white", font=("Malgun Gothic", 11, "bold"),
                                     padx=20, pady=10)
        self.extract_btn.pack(pady=20)
        
    def browse_file(self):
        filename = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if filename:
            self.input_path.set(filename)
            try:
                reader = PdfReader(filename)
                total = len(reader.pages)
                self.info_label.config(text=f"선택됨: {os.path.basename(filename)} (총 {total}페이지)", fg="blue")
            except Exception as e:
                self.info_label.config(text=f"파일을 읽을 수 없습니다: {str(e)}", fg="red")
            
    def extract_pdf(self):
        input_file = self.input_path.get()
        page_str = self.pages_entry.get()
        
        if not input_file:
            messagebox.showwarning("주의", "입력 PDF 파일을 먼저 선택해 주세요.")
            return
        
        if not page_str:
            messagebox.showwarning("주의", "추출할 페이지 번호를 입력해 주세요.")
            return
            
        try:
            reader = PdfReader(input_file)
            total_pages = len(reader.pages)
            
            target_pages = parse_page_ranges(page_str, total_pages)
            
            if not target_pages:
                messagebox.showerror("오류", "유효한 페이지 번호가 없거나 범위가 잘못되었습니다.")
                return
                
            output_file = filedialog.asksaveasfilename(defaultextension=".pdf", 
                                                       filetypes=[("PDF Files", "*.pdf")])
            if not output_file:
                return
                
            writer = PdfWriter()
            for p_idx in target_pages:
                writer.add_page(reader.pages[p_idx])
                
            with open(output_file, "wb") as f:
                writer.write(f)
                
            messagebox.showinfo("완료", f"성공적으로 {len(target_pages)}개의 페이지를 저장했습니다.")
            
        except Exception as e:
            messagebox.showerror("오류", f"작업 중 오류가 발생했습니다: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFCropApp(root)
    root.mainloop()
