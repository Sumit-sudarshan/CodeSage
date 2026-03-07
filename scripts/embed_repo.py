import os
import argparse
import asyncio
from pathlib import Path
from codesage.db.connection import async_session
from codesage.memory.embeddings import EmbeddingClient
from codesage.memory.store import MemoryStore

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

async def embed_repository(repo_path: str, extensions: list[str] = [".py"]):
    print("Loading Embedding Client...")
    client = EmbeddingClient()
    store = MemoryStore(client)
    
    base_dir = Path(repo_path)
    exclude_dirs = {".git", "venv", "__pycache__", "alembic", ".pytest_cache", ".ruff_cache"}
    
    total_files = 0
    total_chunks = 0
    
    print("Starting embedding process...")
    async with async_session() as session:
        for root, dirs, files in os.walk(base_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                if not any(file.endswith(ext) for ext in extensions):
                    continue
                
                file_path = Path(root) / file
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                except UnicodeDecodeError:
                    continue
                
                chunks = chunk_text(content)
                rel_path = str(file_path.relative_to(base_dir))
                
                for i, chunk in enumerate(chunks):
                    chunk_content = f"File: {rel_path}\nPart {i+1}\n\n{chunk}"
                    await store.add_semantic_memory(session, chunk_content, rel_path)
                    total_chunks += 1
                
                total_files += 1
                print(f"Processed {rel_path} ({len(chunks)} chunks)")
                
    print(f"\nEmbedded {total_files} files into {total_chunks} chunks successfully.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Embed a repository into CodeSage Semantic Memory")
    parser.add_argument("--local-path", type=str, default=".", help="Local path to the repository")
    parser.add_argument("--repo-url", type=str, default="", help="Optional repository URL for metadata")
    args = parser.parse_args()
    
    print(f"Embedding repository at {args.local_path}...")
    asyncio.run(embed_repository(args.local_path))
