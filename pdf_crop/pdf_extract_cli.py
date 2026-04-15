import argparse
import os
import re
from pypdf import PdfReader, PdfWriter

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
                # Convert 1-based user input to 0-based index
                for p in range(start - 1, end):
                    if 0 <= p < total_pages:
                        pages.add(p)
            except ValueError:
                print(f"Warning: Invalid range format '{part}'. Skipping.")
        else:
            try:
                p = int(part) - 1
                if 0 <= p < total_pages:
                    pages.add(p)
                else:
                    print(f"Warning: Page {part} is out of range. Skipping.")
            except ValueError:
                print(f"Warning: Invalid page number '{part}'. Skipping.")
    
    return sorted(list(pages))

def extract_pdf_pages(input_path, output_path, page_range):
    if not os.path.exists(input_path):
        print(f"Error: File '{input_path}' not found.")
        return False
    
    try:
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        
        target_indices = parse_page_ranges(page_range, total_pages)
        
        if not target_indices:
            print("Error: No valid pages selected for extraction.")
            return False
        
        writer = PdfWriter()
        for idx in target_indices:
            writer.add_page(reader.pages[idx])
            
        with open(output_path, "wb") as f:
            writer.write(f)
            
        print(f"Successfully saved {len(target_indices)} pages to '{output_path}'.")
        return True
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Extract specific pages from a PDF file.")
    parser.add_argument("input", help="Path to the input PDF file")
    parser.add_argument("output", help="Path to the output PDF file")
    parser.add_argument("pages", help="Pages to extract (e.g., '1, 3, 5-10')")
    
    args = parser.parse_args()
    extract_pdf_pages(args.input, args.output, args.pages)

if __name__ == "__main__":
    main()
