import hashlib, math
from typing import List

def fake_embedding(text: str, dim: int = 128) -> List[float]:
    """Generate a fake embedding vector from text using hash-based approach"""
    h = hashlib.sha256(text.encode()).digest()
    # Repeat the hash bytes to get enough data for the desired dimension
    extended_h = (h * ((dim // len(h)) + 1))[:dim]
    vec = [(b - 128)/128 for b in extended_h]
    norm = math.sqrt(sum(v*v for v in vec)) or 1.0
    return [v / norm for v in vec]

def cosine_similarity(a: List[float], b: List[float]) -> float:
    """Calculate cosine similarity between two vectors"""
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a)) or 1.0
    nb = math.sqrt(sum(y*y for y in b)) or 1.0
    return dot/(na * nb)
