import pytest
from codesage.memory.embeddings import EmbeddingClient
from codesage.memory.store import MemoryStore

def test_embedding_client_initialization():
    client = EmbeddingClient()
    assert client.model is not None

def test_embed_query():
    client = EmbeddingClient()
    query_vector = client.embed_query("find the function that calculates total cost")
    assert isinstance(query_vector, list)
    assert len(query_vector) == 768
    assert all(isinstance(x, float) for x in query_vector)

def test_embed_document():
    client = EmbeddingClient()
    doc_vector = client.embed_document("def calculate_total_cost(): return 42")
    assert isinstance(doc_vector, list)
    assert len(doc_vector) == 768
    assert all(isinstance(x, float) for x in doc_vector)

@pytest.mark.asyncio
async def test_memory_store_initialization():
    client = EmbeddingClient()
    store = MemoryStore(client)
    assert store.embedding_client == client
