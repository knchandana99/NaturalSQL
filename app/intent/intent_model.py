from dataclasses import dataclass
from typing import List, Optional
from app.filters.filter_model import ExtractedFilter

@dataclass
class QueryIntent:
    table: str = "users"
    columns: List[str] = None
    filters: List[ExtractedFilter] = None
    order_by: Optional[str] = None
    order_direction: str = "DESC"
    limit: int = 50

    # advanced intent
    group_by: Optional[str] = None
    top_per_group: bool = False

    def __post_init__(self):
        self.columns = self.columns or ["*"]
        self.filters = self.filters or []
