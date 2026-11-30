
"""Simple and semantic chunking for RETRIX AI."""

import re
import numpy as np
from sentence_transformers import SentenceTransformer


DEFAULT_EMBEDDING_MODEL = (
    "sentence-transformers/all-MiniLM-L6-v2"
)


def simple_chunking(documents, chunk_size=500, overlap=100):
    """
    Split documents into fixed-size word chunks.

    chunk_size: Maximum words per chunk.
    overlap: Number of repeated words between chunks.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be smaller than chunk_size"
        )

    chunks = []

    step = chunk_size - overlap

    for document in documents:

        words = document["text"].split()

        for start in range(0, len(words), step):

            chunk_words = words[start:start + chunk_size]

            if not chunk_words:
                continue

            chunk = {
                "text": " ".join(chunk_words),
                "source": document.get("source", "unknown"),
                "page": document.get("page"),
                "chunk_id": len(chunks),
                "chunking_method": "simple"
            }
            if document.get("document_summary"):
                chunk["document_summary"] = document["document_summary"]
            chunks.append(chunk)

    return chunks


def split_sentences(text):
    """Split text into individual sentences."""

    sentences = re.split(
        r"(?<=[.!?])\s+",
        text.strip()
    )

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def semantic_chunking(
    documents,
    similarity_threshold=0.70,
    max_chunk_size=800,
    min_chunk_size=100,
    embedding_model=None
):
    """
    Group semantically similar sentences together.

    Sentence embeddings are compared using cosine similarity.
    Chunk sizes are measured in words.
    """

    if not 0 <= similarity_threshold <= 1:
        raise ValueError(
            "Similarity threshold must be between 0 and 1"
        )

    if max_chunk_size <= 0 or min_chunk_size < 0:
        raise ValueError("Invalid chunk size")

    if min_chunk_size > max_chunk_size:
        raise ValueError(
            "Minimum chunk size cannot exceed maximum"
        )

    model = embedding_model or SentenceTransformer(
        DEFAULT_EMBEDDING_MODEL
    )

    chunks = []

    for document in documents:

        sentences = split_sentences(document["text"])

        if not sentences:
            continue

        embeddings = model.encode(
            sentences,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        )

        current_sentences = []

        for index, sentence in enumerate(sentences):

            if not current_sentences:
                current_sentences.append(sentence)
                continue

            similarity = float(
                np.dot(
                    embeddings[index - 1],
                    embeddings[index]
                )
            )

            current_word_count = len(
                " ".join(current_sentences).split()
            )

            sentence_word_count = len(sentence.split())

            should_split = (
                similarity < similarity_threshold
                and current_word_count >= min_chunk_size
            ) or (
                current_word_count + sentence_word_count
                > max_chunk_size
            )

            if should_split:

                chunks.append({
                    "text": " ".join(current_sentences),
                    "source": document.get("source", "unknown"),
                    "page": document.get("page"),
                    "chunk_id": len(chunks),
                    "chunking_method": "semantic"
                })

                current_sentences = [sentence]

            else:
                current_sentences.append(sentence)

        if current_sentences:

            chunks.append({
                "text": " ".join(current_sentences),
                "source": document.get("source", "unknown"),
                "page": document.get("page"),
                "chunk_id": len(chunks),
                "chunking_method": "semantic"
            })

    return chunks