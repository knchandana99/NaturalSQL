from dataclasses import dataclass
from enum import Enum
from typing import Any, List, Optional

class FilterType(Enum):
    EQUAL = "="
    GT = ">"
    LT = "<"
    BETWEEN = "BETWEEN"
    IN = "IN"
    LIKE = "LIKE"

@dataclass
class ExtractedFilter:
    column: str
    filter_type: FilterType
    value: Any
    value2: Optional[Any] = None
