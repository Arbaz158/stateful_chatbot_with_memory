from typing import List, Dict, Optional
import uuid
from ..utils import fake_embedding, cosine_similarity

class QdrantWrapper:
    def __init__(self, simulated: bool = True):
        self.simulated = simulated
        if simulated:
            self.store = []  # list of dicts with id, vector, text, metadata
        else:
            # init real qdrant client
            raise NotImplementedError("Real Qdrant not yet implemented")

    def upsert(self, text: str, metadata: Optional[Dict] = None):
        vec = fake_embedding(text)
        item_id = str(uuid.uuid4())
        self.store.append({"id": item_id, "vector": vec, "text": text, "meta": metadata or {}})
        return item_id

    def query(self, text: str, top_k: int = 3):
        qv = fake_embedding(text)
        scored = []
        for item in self.store:
            score = cosine_similarity(qv, item["vector"])
            scored.append((score, item))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [itm for _, itm in scored[:top_k]]
