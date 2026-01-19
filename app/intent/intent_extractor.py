import re
from app.intent.intent_model import QueryIntent
from app.filters.department_filter import extract_department_filter
from app.filters.numeric_filter import extract_numeric_filter

class IntentExtractor:

    def extract(self, text: str) -> QueryIntent:
        text = text.lower()

        intent = QueryIntent()

        # limit
        limit_match = re.search(r'top\s+(\d+)', text)
        if limit_match:
            intent.limit = int(limit_match.group(1))

        # order
        if "salary" in text:
            intent.order_by = "salary"
            intent.order_direction = "DESC"

        # department filter
        dept_filter = extract_department_filter(text)
        if dept_filter:
            intent.filters.append(dept_filter)

        # numeric filters
        for col in ["age", "salary"]:
            nf = extract_numeric_filter(text, col)
            if nf:
                intent.filters.append(nf)

        # group-wise top detection
        if "top" in text and dept_filter and dept_filter.filter_type.name == "IN":
            intent.group_by = "department"
            intent.top_per_group = True

        return intent
