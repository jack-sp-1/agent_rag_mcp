from pathlib import Path
from pypdf import PdfReader


def load_documents(folder_path):

    documents = []

    folder = Path(folder_path)

    for file_path in folder.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() == ".txt":
            text = file_path.read_text(encoding="utf-8")

        elif file_path.suffix.lower() == ".pdf":
            reader = PdfReader(str(file_path))

            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif file_path.suffix.lower() == ".md":
            text = file_path.read_text(encoding="utf-8")

        else:
            continue

        if text.strip():
            documents.append({
                "content": text,
                "metadata": {
                    "source": str(file_path),
                    "domain": folder.name,
                    "file_name": file_path.name
                }
            })

    return documents
