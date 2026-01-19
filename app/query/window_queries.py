def build_groupwise_top_n(intent):
    params = []
    where_clauses = []

    for f in intent.filters:
        if f.filter_type.name == "IN":
            placeholders = ",".join("?" * len(f.value))
            where_clauses.append(f"{f.column} IN ({placeholders})")
            params.extend(f.value)
        elif f.filter_type.name == "BETWEEN":
            where_clauses.append(f"{f.column} BETWEEN ? AND ?")
            params.extend([f.value, f.value2])
        else:
            where_clauses.append(f"{f.column} {f.filter_type.value} ?")
            params.append(f.value)

    where_sql = " AND ".join(where_clauses)
    if where_sql:
        where_sql = "WHERE " + where_sql

    sql = f"""
    SELECT *
    FROM (
        SELECT *,
               ROW_NUMBER() OVER (
                   PARTITION BY {intent.group_by}
                   ORDER BY {intent.order_by} {intent.order_direction}
               ) rn
        FROM {intent.table}
        {where_sql}
    ) t
    WHERE rn <= ?
    ORDER BY {intent.group_by}, {intent.order_by} {intent.order_direction}
    """

    params.append(intent.limit)
    return sql.strip(), params
