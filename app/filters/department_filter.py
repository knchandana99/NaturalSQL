from app.filters.filter_model import ExtractedFilter, FilterType

DEPARTMENTS = {
    "engineering": "Engineering",
    "marketing": "Marketing",
    "sales": "Sales",
    "hr": "HR"
}

def extract_department_filter(text: str):
    found = [v for k, v in DEPARTMENTS.items() if k in text]

    if len(found) == 1:
        return ExtractedFilter("department", FilterType.EQUAL, found[0])

    if len(found) > 1:
        return ExtractedFilter("department", FilterType.IN, found)

    return None
