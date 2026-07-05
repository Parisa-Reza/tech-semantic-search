from typing import List

from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

model = None


def get_model() -> SentenceTransformer:
    global model
    if model is None:
        model = SentenceTransformer(MODEL_NAME)
    return model


def generate_embedding(text: str) -> List[float]:
    embedding = get_model().encode(text)
    return embedding.tolist()
