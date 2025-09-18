# app/ingest.py
import uuid
from app.embeddings import embed_texts
from app.db import add_chunks
from bs4 import BeautifulSoup
import PyPDF2

def chunk_text(text: str, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks

async def ingest_text(text: str, source_name: str = ""):
    doc_id = str(uuid.uuid4())
    chunks = chunk_text(text)
    embeddings = embed_texts(chunks)
    metadatas = [{"doc_id": doc_id, "source": source_name, "chunk": i} for i in range(len(chunks))]
    add_chunks(chunks, embeddings, metadatas)
    return doc_id

async def ingest_file(file, source_name=""):
    filename = file.filename.lower()
    content = ""

    if filename.endswith(".txt"):
        content = (await file.read()).decode("utf-8", errors="ignore")
    elif filename.endswith(".pdf"):
        data = await file.read()
        from io import BytesIO
        reader = PyPDF2.PdfReader(BytesIO(data))
        for page in reader.pages:
            text = page.extract_text() or ""
            content += text + "\n"
    elif filename.endswith(".html") or filename.endswith(".htm"):
        html = (await file.read()).decode("utf-8", errors="ignore")
        soup = BeautifulSoup(html, "html.parser")
        content = soup.get_text(separator="\n")
    else:
        raise ValueError("Unsupported file type")

    return await ingest_text(content, source_name)
