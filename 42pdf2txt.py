#"/home/dorian/.local/share/uv/tools/pymupdf/lib/python3.13/site-packages/pymupdf/mupdf.py"
import pymupdf
import sys
import argparse
    
#copilot hallucinations or 42 pdfs do not have these features:
    #print(f"[INFO] PDF Version: {pdfile.pdf_version}")
    #print(f"[INFO] Is Linearized: {pdfile.is_linearized}")
    #print(f"[INFO] Document Info: {pdfile.info}")
    #print(f"[INFO] Document Outline: {pdfile.get_outline()}")
    #print(f"[INFO] Document Links: {pdfile.get_links()}")
    #print(f"[INFO] Document Fonts: {pdfile.get_fonts()}")
    #print(f"[INFO] Document Images: {pdfile.get_images()}")
    #print(f"[INFO] Document Attachments: {pdfile.get_attachments()}")
    #print(f"[INFO] Document Annotations: {pdfile.get_annotations()}")
    #print(f"[INFO] Document Forms: {pdfile.get_forms()}")

def extract_text_from_pdf(pdf_path, debug=None, printpages=None):
    buffer = ""
    pdfile = pymupdf.open(pdf_path)
    if pdfile is None:
        print(f"[ERROR] Could not open PDF file: {pdf_path}")
        return buffer
    toc = pdfile.get_toc() #Table of Contents
    if debug:
        print(f"[INFO] Number of pages: {len(pdfile)}")
        print(f"[INFO] Metadata: {pdfile.metadata}")
        print(f"[INFO] Is Encrypted: {pdfile.is_encrypted}")
        print(f"[INFO] Page Labels: {pdfile.get_page_labels()}")
        print(f"[INFO] Table of Contents: {pdfile.get_toc()}")
        print(f"[INFO] Document Permissions: {pdfile.permissions}")

    if toc:
        page_num = 0
        for toc_num in range(len(toc)):
            buffer += f"{toc[toc_num][1]}: [\n"
            while page_num < toc[toc_num][2]:
                page = pdfile.load_page(page_num)
                page_text = page.get_text()
                if printpages:
                    buffer += f"\tPage {page_num}: [\n"
                indent = 0
                for line in page_text.splitlines():
                    if line == str(page_num):
                        continue
                    if printpages:
                        buffer += "\t"
                    if line.startswith("•") or (not line.startswith("◦") and not line[0].isupper() and indent == 1):
                        indent = 1
                        buffer += "\t\t" + line + "\n"
                    elif line.startswith("◦") or (not line.startswith("•") and not line[0].isupper() and indent == 2):
                        indent = 2
                        buffer += "\t\t\t" + line + "\n"
                    else:
                        indent = 0
                        buffer += "\t" + line + "\n"
                if printpages:
                    buffer += "\t]\n"
                page_num += 1
            buffer += "]\n"
    else: #fallback to ugly text extraction if no TOC
        for page_num in range(len(pdfile)):
            page = pdfile.load_page(page_num)
            buffer += page.get_text()
    return buffer


if __name__ == "__main__":
    if len(sys.argv) < 2:
        filepath = input("Enter the path to the PDF file: ")
        text = extract_text_from_pdf(filepath, None, None)
        print(text)
    else:
        parser = argparse.ArgumentParser(
                    description="Extract text from a 42 PDF file using PyMuPDF.")
        parser.add_argument("pdf_path", type=str,
                            help="Path to the PDF file.")
        parser.add_argument("--printpages", action="store_true", 
                            help="Print page numbers along with the text.")
        parser.add_argument("-d", "--debug", action="store_true",
                            help="Enable debug mode to print additional information.")
        parser.add_argument("-v", "--version", action="version",
                            version="42 PDF Text Extractor 1.0",
                            help="Show program's version number and exit.")
        args = parser.parse_args()
        if args.pdf_path is None:
            print("Error: PDF file path is required.")
            sys.exit(1)
        text = extract_text_from_pdf(args.pdf_path, args.debug, args.printpages)
        print(text)
        if args.debug:
            print("[INFO] Exiting program.")
