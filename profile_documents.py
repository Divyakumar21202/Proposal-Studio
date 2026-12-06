from io import BytesIO
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from pypdf import PdfReader


PROFILE_DOCUMENTS_DIR = Path(__file__).resolve().parent / "user_data"
SUPPORTED_SUFFIXES = {".pdf", ".txt"}


def list_profile_documents(directory: Path = PROFILE_DOCUMENTS_DIR) -> list[Path]:
    if not directory.is_dir():
        return []

    return sorted(
        (
            path
            for path in directory.iterdir()
            if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES
        ),
        key=lambda path: path.name.lower(),
    )


def load_profile_document(document: Path) -> str:
    suffix = document.suffix.lower()
    if suffix == ".pdf":
        content = "\n".join(
            page.page_content for page in PyPDFLoader(str(document)).load()
        )
    elif suffix == ".txt":
        content = document.read_text(encoding="utf-8")
    else:
        raise ValueError(f"Unsupported profile document type: {suffix or 'unknown'}")

    if not content.strip():
        raise ValueError("The document contains no extractable text.")

    return content


def load_uploaded_profile(name: str, content: bytes) -> str:
    suffix = Path(name).suffix.lower()
    if suffix == ".pdf":
        profile = "\n".join(
            page.extract_text() or "" for page in PdfReader(BytesIO(content)).pages
        )
    elif suffix == ".txt":
        profile = content.decode("utf-8")
    else:
        raise ValueError(f"Unsupported profile document type: {suffix or 'unknown'}")

    if not profile.strip():
        raise ValueError("The document contains no extractable text.")

    return profile
