from pathlib import Path

import pymupdf

class DocumentLoader:

    def load_document(self, file_path):
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Document not found: {path}")

        extension = path.suffix.lower()

        if extension == ".txt":
            return self._load_text_file(path)

        if extension == ".pdf":
            return self._load_pdf_file(path)

        raise ValueError("Only TXT and PDF files are supported.")

    def _load_text_file(self, path):
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()

        return text.strip()

    def _load_pdf_file(self, path):
        extracted_text = []

        with pymupdf.open(path) as document:
            for page in document:
                page_text = page.get_text()
                if page_text.strip():
                    extracted_text.append(page_text)

        return "\n".join(extracted_text).strip()


if __name__ == "__main__":
    loader = DocumentLoader()

    file_path = "data/raw/documents/company_hr_policy.txt"
    document_text = loader.load_document(file_path)

    print("Document loaded successfully.")
    print("Extracted characters:", len(document_text))
    print("\nDocument Preview:\n")
    print(document_text[:500])