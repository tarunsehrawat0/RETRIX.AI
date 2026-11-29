
"""Text cleaning utilities for RETRIX AI."""

import re


def clean_text(text):
    """
    Clean extracted text by removing unnecessary
    spaces, blank lines and unwanted characters.
    """

    if not isinstance(text, str):
        return ""

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove null characters
    text = text.replace("\x00", "")

    # Replace multiple spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces around new lines
    text = re.sub(r" *\n *", "\n", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def clean_documents(documents):
    """
    Clean all extracted documents.

    Keeps source and page metadata unchanged.
    """

    cleaned_documents = []

    for document in documents:

        cleaned_text = clean_text(
            document.get("text", "")
        )

        if cleaned_text:

            cleaned_documents.append({
                **document,
                "text": cleaned_text
            })

    return cleaned_documents