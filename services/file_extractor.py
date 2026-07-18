"""Extract plain text from uploaded files (txt, pdf, csv, xlsx)."""

import io

import pandas as pd
from pypdf import PdfReader

MAX_CHARS = 20000  # soft cap so extracted text stays within a reasonable prompt size

SUPPORTED_EXTENSIONS = ("txt", "pdf", "csv", "xlsx", "xls")


class FileExtractionError(Exception):
    """Raised when a file's text can't be read or extracted."""


def _extract_txt(file_bytes: bytes) -> str:
    try:
        return file_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return file_bytes.decode("utf-8", errors="ignore")


def _extract_pdf(file_bytes: bytes) -> str:
    reader = PdfReader(io.BytesIO(file_bytes))
    pages_text = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages_text)


def _extract_csv(file_bytes: bytes) -> str:
    df = pd.read_csv(io.BytesIO(file_bytes))
    return _dataframe_to_text(df)


def _extract_excel(file_bytes: bytes) -> str:
    sheets = pd.read_excel(io.BytesIO(file_bytes), sheet_name=None)
    sheet_texts = []
    for sheet_name, df in sheets.items():
        sheet_text = _dataframe_to_text(df)
        if sheet_text:
            sheet_texts.append(f"--- Sheet: {sheet_name} ---\n{sheet_text}")
    return "\n\n".join(sheet_texts)


def _dataframe_to_text(df: pd.DataFrame) -> str:
    df = df.fillna("")
    rows = df.apply(
        lambda row: " ".join(str(v) for v in row.values if str(v).strip()),
        axis=1,
    )
    return "\n".join(r for r in rows.tolist() if r.strip())


_EXTRACTORS = {
    "txt": _extract_txt,
    "pdf": _extract_pdf,
    "csv": _extract_csv,
    "xlsx": _extract_excel,
    "xls": _extract_excel,
}


def extract_text_from_file(uploaded_file) -> tuple[str, bool]:
    """Extract text from a Streamlit UploadedFile.

    Supports .txt, .pdf, .csv, .xlsx, .xls. Raises FileExtractionError on
    unsupported types, empty results, or parsing failures.

    Returns (text, truncated) where `truncated` is True if the extracted
    text exceeded MAX_CHARS and was cut off.
    """
    filename = uploaded_file.name
    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if extension not in _EXTRACTORS:
        raise FileExtractionError(
            f"Unsupported file type '.{extension}'. "
            f"Supported types: {', '.join(SUPPORTED_EXTENSIONS)}."
        )

    file_bytes = uploaded_file.getvalue()
    if not file_bytes:
        raise FileExtractionError("The uploaded file is empty.")

    try:
        text = _EXTRACTORS[extension](file_bytes)
    except FileExtractionError:
        raise
    except Exception as exc:
        raise FileExtractionError(f"Could not read '{filename}': {exc}") from exc

    text = text.strip()
    if not text:
        raise FileExtractionError(f"No extractable text found in '{filename}'.")

    truncated = False
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS]
        truncated = True

    return text, truncated
