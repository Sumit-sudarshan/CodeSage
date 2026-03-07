import uuid
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from codesage.db.models import EpisodicMemory, SemanticMemory, FailureMemory
from codesage.memory.embeddings import EmbeddingClient

class MemoryStore:
    """
    Service for writing and searching the vector memory tables using cosine similarity.
    """
    def __init__(self, embedding_client: EmbeddingClient):
        self.embedding_client = embedding_client

    async def add_episodic_memory(
        self, session: AsyncSession, title: str, body: str, resolution: str
    ) -> uuid.UUID:
        combined_text = f"Issue: {title}\n{body}\nResolution: {resolution}"
        embedding = self.embedding_client.embed_document(combined_text)
        
        memory = EpisodicMemory(
            issue_title=title,
            issue_body=body,
            resolution_steps=resolution,
            embedding=embedding
        )
        session.add(memory)
        await session.commit()
        return memory.id

    async def search_episodic_memory(
        self, session: AsyncSession, query: str, limit: int = 3
    ) -> List[EpisodicMemory]:
        query_embedding = self.embedding_client.embed_query(query)
        
        stmt = select(EpisodicMemory).order_by(
            EpisodicMemory.embedding.cosine_distance(query_embedding)
        ).limit(limit)
        
        result = await session.execute(stmt)
        return list(result.scalars().all())

    async def add_semantic_memory(
        self, session: AsyncSession, content: str, file_path: Optional[str] = None
    ) -> uuid.UUID:
        embedding = self.embedding_client.embed_document(content)
        
        memory = SemanticMemory(
            file_path=file_path,
            content=content,
            embedding=embedding
        )
        session.add(memory)
        await session.commit()
        return memory.id

    async def search_semantic_memory(
        self, session: AsyncSession, query: str, limit: int = 5
    ) -> List[SemanticMemory]:
        query_embedding = self.embedding_client.embed_query(query)
        
        stmt = select(SemanticMemory).order_by(
            SemanticMemory.embedding.cosine_distance(query_embedding)
        ).limit(limit)
        
        result = await session.execute(stmt)
        return list(result.scalars().all())

    async def add_failure_memory(
        self, session: AsyncSession, issue_id: str, attempt: int, 
        failed_patch: str, error_output: str, reflection: str
    ) -> uuid.UUID:
        combined_text = (
            f"Issue ID: {issue_id}\nAttempt: {attempt}\n"
            f"Patch: {failed_patch}\nError: {error_output}\nReflection: {reflection}"
        )
        embedding = self.embedding_client.embed_document(combined_text)
        
        memory = FailureMemory(
            issue_id=issue_id,
            attempt_number=attempt,
            failed_patch=failed_patch,
            error_output=error_output,
            reflection=reflection,
            embedding=embedding
        )
        session.add(memory)
        await session.commit()
        return memory.id

    async def search_failure_memory(
        self, session: AsyncSession, query: str, limit: int = 3
    ) -> List[FailureMemory]:
        query_embedding = self.embedding_client.embed_query(query)
        
        stmt = select(FailureMemory).order_by(
            FailureMemory.embedding.cosine_distance(query_embedding)
        ).limit(limit)
        
        result = await session.execute(stmt)
        return list(result.scalars().all())
