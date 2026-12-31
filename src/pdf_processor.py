
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(file_path: str) -> str:

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(path))

    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")

    extracted_text = []

    for page in reader.pages:
        text = page.extract_text() or ""

        if text.strip():
            extracted_text.append(text.strip())

    if not extracted_text:
        raise ValueError("No extractable text found in this PDF.")

    return "\n\n".join(extracted_text)
