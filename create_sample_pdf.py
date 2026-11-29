from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

os.makedirs("data/uploads", exist_ok=True)

pdf_path = "data/uploads/sample.pdf"

doc = SimpleDocTemplate(pdf_path, pagesize=A4)
styles = getSampleStyleSheet()
content = []

content.append(Paragraph("Introduction to Artificial Intelligence", styles["Title"]))
content.append(Spacer(1, 20))

paragraphs = [
    "Artificial Intelligence is a branch of computer science that creates systems capable of performing tasks that normally require human intelligence.",
    "Machine Learning allows computers to learn patterns from data and make predictions.",
    "Deep Learning uses artificial neural networks with multiple layers to learn complex patterns.",
    "Retrieval Augmented Generation combines document retrieval with language generation to produce grounded answers.",
    "Vector databases store numerical embeddings that help retrieve semantically similar documents.",
    "Hybrid search combines keyword search and semantic vector search to improve document retrieval.",
    "Reranking sorts retrieved documents according to their relevance to the user's question."
]

for paragraph in paragraphs:
    content.append(Paragraph(paragraph, styles["BodyText"]))
    content.append(Spacer(1, 15))

doc.build(content)

print("SUCCESS: Sample PDF created!")
print("Location:", pdf_path)
print("Size:", os.path.getsize(pdf_path), "bytes")
