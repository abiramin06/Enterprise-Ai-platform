from pathlib import Path
import csv
import pymupdf
from docx import Document


class DocumentLoader:

    def __init__(self, chunk_size=500, overlap=100):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def load_file(self, file_path):
        file_path = Path(file_path)
        extension = file_path.suffix.lower()

        if extension == ".txt":
            text = file_path.read_text(encoding="utf-8")

        elif extension == ".pdf":
            with pymupdf.open(file_path) as pdf:
                text = "\n".join(page.get_text() for page in pdf)

        elif extension == ".docx":
            document = Document(file_path)
            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
                if paragraph.text.strip()
            )

        elif extension == ".csv":
            with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
                reader = csv.reader(file)
                text = "\n".join(
                    ", ".join(row) for row in reader
                )

        else:
            raise ValueError(f"Unsupported file type: {extension}")

        return text.strip()

    def split_text(self, text):
        words = text.split()
        chunks = []

        start = 0

        while start < len(words):
            end = start + self.chunk_size
            chunk = " ".join(words[start:end])

            if chunk.strip():
                chunks.append(chunk)

            start += self.chunk_size - self.overlap

        return chunks

    def load_documents(self, folder_path):
        folder_path = Path(folder_path)
        documents = []

        supported_extensions = {".txt", ".pdf", ".docx", ".csv"}

        for file_path in folder_path.rglob("*"):
            if not file_path.is_file():
                continue

            extension = file_path.suffix.lower()

            if extension not in supported_extensions:
                continue

            if extension == ".pdf":
                with pymupdf.open(file_path) as pdf:
                    for page_number, page in enumerate(pdf, start=1):
                        text = page.get_text().strip()

                        for index, chunk in enumerate(
                            self.split_text(text)
                        ):
                            documents.append({
                                "text": chunk,
                                "metadata": {
                                    "source": file_path.name,
                                    "file_type": extension,
                                    "page": page_number,
                                    "chunk_index": index
                                }
                            })

            else:
                text = self.load_file(file_path)

                if not text:
                    continue

                for index, chunk in enumerate(
                    self.split_text(text)
                ):
                    documents.append({
                        "text": chunk,
                        "metadata": {
                            "source": file_path.name,
                            "file_type": extension,
                            "chunk_index": index
                        }
                    })

        return documents