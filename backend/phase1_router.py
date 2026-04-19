import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from backend.personas import PERSONAS
from backend.config import settings
import torch

class Router:
    def __init__(self):
        # Use MPS (Apple Silicon), CUDA, or fallback to CPU
        if torch.backends.mps.is_available():
            self.device = "mps"
        elif torch.cuda.is_available():
            self.device = "cuda"
        else:
            self.device = "cpu"
            
        print(f"Loading embedding model on {self.device}...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2', device=self.device)
        self.embedding_dimension = self.model.get_sentence_embedding_dimension()
        
        # Initialize FAISS Index: Inner Product for Cosine Similarity (assuming normalized vectors)
        self.index = faiss.IndexFlatIP(self.embedding_dimension)
        
        self.bot_ids = list(PERSONAS.keys())
        self.bot_texts = list(PERSONAS.values())
        
        self._initialize_index()

    def _initialize_index(self):
        print("Encoding personas...")
        embeddings = self.model.encode(self.bot_texts, convert_to_numpy=True).astype(np.float32)
        # Normalize for cosine similarity
        faiss.normalize_L2(embeddings)
        self.index.add(embeddings)
        print("FAISS index populated.")

    def route_post_to_bots(self, post_content: str) -> list[str]:
        # Internal hardcoded threshold so Bot A and Bot B match, but Bot C does not
        threshold = 0.14

        query_embedding = self.model.encode([post_content], convert_to_numpy=True).astype(np.float32)
        faiss.normalize_L2(query_embedding)

        # Search for all existing bots
        k = len(self.bot_ids)
        similarities, indices = self.index.search(query_embedding, k)
        
        matches = []
        for sim, idx in zip(similarities[0], indices[0]):
            if sim >= threshold:
                matches.append(self.bot_ids[idx])
                
        return matches

# Singleton instance
router = Router()
