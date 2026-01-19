from app.query.window_queries import build_groupwise_top_n

class QueryBuilder:

    def build(self, intent):
        if intent.top_per_group:
            return build_groupwise_top_n(intent)

        params = []
        where = []

        for f in intent.filters:
            if f.filter_type.name == "IN":
                placeholders = ",".join("?" * len(f.value))
                where.append(f"{f.column} IN ({placeholders})")
                params.extend(f.value)
            else:
                where.append(f"{f.column} {f.filter_type.value} ?")
                params.append(f.value)

        where_sql = " AND ".join(where)
        if where_sql:
            where_sql = "WHERE " + where_sql

        sql = f"""
        SELECT *
        FROM {intent.table}
        {where_sql}
        ORDER BY {intent.order_by or 'id'} {intent.order_direction}
        LIMIT ?
        """

        params.append(intent.limit)
        return sql.strip(), params
