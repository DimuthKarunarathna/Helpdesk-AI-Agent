from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str):
    return _model.encode([text])[0].tolist()  # convert ndarray -> list

def embed_texts(texts: list[str]):
    return _model.encode(texts).tolist()      # convert ndarray -> list
