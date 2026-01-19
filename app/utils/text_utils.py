import re


def is_safe(sql: str) -> bool:
    sql = sql.lower()
    if not sql.startswith("select"):
        return False
    return not re.search(r"(drop|delete|update|insert|alter|;|--)", sql)