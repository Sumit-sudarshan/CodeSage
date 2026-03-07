from typing import List
from sentence_transformers import SentenceTransformer

class EmbeddingClient:
    """
    Local embedding client using nomic-embed-text-v1.5 via sentence-transformers.
    Handles the prefixing requirements for queries and documents.
    """
    def __init__(self, model_name: str = "nomic-ai/nomic-embed-text-v1.5"):
        # We need trust_remote_code=True for Nomic models
        self.model = SentenceTransformer(model_name, trust_remote_code=True)

    def embed_query(self, query: str) -> list[float]:
        """Embeds a single query for similarity search."""
        prefixed_query = f"search_query: {query}"
        # .tolist() to convert from numpy array to python float list
        return self.model.encode([prefixed_query])[0].tolist()

    def embed_documents(self, documents: List[str]) -> list[list[float]]:
        """Embeds a list of documents for storing in the vector database."""
        prefixed_docs = [f"search_document: {doc}" for doc in documents]
        return self.model.encode(prefixed_docs).tolist()

    def embed_document(self, document: str) -> list[float]:
        """Embeds a single document."""
        return self.embed_documents([document])[0]
