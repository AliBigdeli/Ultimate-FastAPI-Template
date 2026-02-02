from typing import Generic, List, Optional, TypeVar
from pydantic import BaseModel, ConfigDict

T = TypeVar("T")


class PaginationLinks(BaseModel):
    next: Optional[str]
    previous: Optional[str]
    current: int


class PaginatedResponse(BaseModel, Generic[T]):
    model_config = ConfigDict(from_attributes=True)

    links: PaginationLinks
    total_items: int
    total_pages: int
    results: List[T]
