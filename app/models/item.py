"""Item model."""
from typing import TypedDict

# In-memory storage
items_db: dict[int, 'Item'] = {}
_current_id = 0


class Item(TypedDict):
    """Item type definition."""
    id: int
    name: str
    description: str
    price: float


def get_next_id() -> int:
    """Get the next available ID."""
    global _current_id
    _current_id += 1
    return _current_id
