from app.intent.intent_extractor import IntentExtractor
from app.query.query_builder import QueryBuilder
from app.utils.text_utils import is_safe
from app.infra.db import execute


class QueryService:
    def __init__(self):
        self.extractor = IntentExtractor()
        self.builder = QueryBuilder()


    def handle(self, text: str):
        intent = self.extractor.extract(text)
        sql, params = self.builder.build(intent)
        if not is_safe(sql):
            raise ValueError("Unsafe SQL")
        data = execute(sql, params)
        return {
        "sql": sql,
        "params": params,
        "count": len(data),
        "data": data
        }