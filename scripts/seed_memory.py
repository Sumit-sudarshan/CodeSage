import asyncio
from codesage.db.connection import async_session
from codesage.memory.embeddings import EmbeddingClient
from codesage.memory.store import MemoryStore

async def seed():
    print("Loading Embedding Client...")
    client = EmbeddingClient()
    store = MemoryStore(client)
    
    print("Seeding episodic memory...")
    async with async_session() as session:
        # Sample Episodic Memory
        await store.add_episodic_memory(
            session,
            title="KeyError in user profile rendering",
            body="When navigating to /profile/123, the app crashes with KeyError 'avatar_url'.",
            resolution="Added a default value for 'avatar_url' using `.get('avatar_url', default_url)` in `profile_view`."
        )
        
        await store.add_episodic_memory(
            session,
            title="Database timeout during batch insert",
            body="Inserting 10,000 records takes longer than the 5s connection timeout.",
            resolution="Switched from individual `add()` calls to `insert().values()` for bulk inserts. Increased timeout to 15s."
        )
        
        print("Seeding failure memory...")
        # Sample Failure Memory
        await store.add_failure_memory(
            session,
            issue_id="issue-99",
            attempt=5,
            failed_patch="def get_user(id): return db.query(User).filter_by(id=id).first()",
            error_output="sqlalchemy.exc.TimeoutError: QueuePool limit of size 5 overflow",
            reflection="The function was creating a new session per request without closing it. We need to use context managers or dependency injection."
        )
        
        print("Seed completed successfully.")

if __name__ == "__main__":
    asyncio.run(seed())
