import re
from app.filters.filter_model import ExtractedFilter, FilterType

def extract_numeric_filter(text: str, column: str):
    if column not in text:
        return None

    numbers = list(map(int, re.findall(r'\d+', text)))
    if not numbers:
        return None

    value = max(numbers)

    if any(k in text for k in ["above", "over", "greater"]):
        return ExtractedFilter(column, FilterType.GT, value)

    if any(k in text for k in ["below", "under", "less"]):
        return ExtractedFilter(column, FilterType.LT, value)

    if "between" in text and len(numbers) >= 2:
        return ExtractedFilter(column, FilterType.BETWEEN, numbers[0], numbers[1])

    return None
