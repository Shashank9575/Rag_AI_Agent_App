# custom_types.py
from typing import Optional, List
import pydantic

class RAGChunkAndScr(pydantic.BaseModel):
    chunks: List[str]
    source_id: Optional[str] = None

class RAGUpsertResult(pydantic.BaseModel):
    ingested: int

class RAGSearchResult(pydantic.BaseModel):
    contexts: List[str]
    sources: List[str]

class RAGQueryResult(pydantic.BaseModel):
    answer: str
    contexts: List[str]
    num_contexts: int
