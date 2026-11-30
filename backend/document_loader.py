
"""Document loading utilities for RETRIX AI."""

from pathlib import Path
import csv
import pymupdf
from docx import Document


def load_pdf(file_path):
    """Extract text from every page of a PDF."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if file_path.stat().st_size == 0:
        raise ValueError(
            f"PDF file is empty: {file_path}"
        )

    documents = []

    try:
        with pymupdf.open(file_path) as pdf:

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text("text")

                if text.strip():
                    documents.append({
                        "text": text,
                        "source": file_path.name,
                        "page": page_number
                    })

    except pymupdf.EmptyFileError:
        raise ValueError(
            f"The PDF file is empty or invalid: {file_path}"
        )

    except pymupdf.FileDataError as error:
        raise ValueError(
            f"Cannot read PDF file: {error}"
        )

    return documents


def load_docx(file_path):
    """Extract text from a Word document."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    doc = Document(file_path)

    text = "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    if not text.strip():
        return []

    return [{
        "text": text,
        "source": file_path.name,
        "page": None
    }]


def load_txt(file_path):
    """Extract text from a TXT file."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    with open(
        file_path,
        "r",
        encoding="utf-8",
        errors="ignore"
    ) as file:
        text = file.read()

    if not text.strip():
        return []

    return [{
        "text": text,
        "source": file_path.name,
        "page": None
    }]


def load_csv(file_path):
    """Extract text from a CSV file."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    rows = []
    row_count = 0

    with open(
        file_path,
        "r",
        encoding="utf-8-sig",
        errors="ignore",
        newline=""
    ) as file:

        reader = csv.reader(file)
        headers = next(reader, [])
        headers = [header.strip() for header in headers]

        for row in reader:
            if not any(cell.strip() for cell in row):
                continue
            row_count += 1
            labeled_values = []
            for index, value in enumerate(row):
                if not value.strip():
                    continue
                column_name = (
                    headers[index]
                    if index < len(headers) and headers[index]
                    else f"Column {index + 1}"
                )
                labeled_values.append(f"{column_name}: {value.strip()}")
            rows.append(" | ".join(labeled_values))

    if not headers or not rows:
        return []

    document_summary = (
        f"CSV dataset {file_path.name} contains {row_count:,} non-empty data "
        f"rows and {len(headers)} columns. Column names: "
        f"{', '.join(headers)}."
    )
    text = f"Dataset overview: {document_summary}\n\n" + "\n".join(rows)

    if not text.strip():
        return []

    return [{
        "text": text,
        "source": file_path.name,
        "page": None,
        "document_summary": document_summary,
    }]


def load_document(file_path):
    """Load PDF, DOCX, TXT or CSV documents."""

    file_path = Path(file_path)

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    elif extension == ".csv":
        return load_csv(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )