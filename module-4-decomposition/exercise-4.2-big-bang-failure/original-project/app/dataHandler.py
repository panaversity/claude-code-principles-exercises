def getRecords(db, filters=None):
    """Fetch records from database."""
    query = buildQuery(filters)
    return db.execute(query)


def buildQuery(filters):
    base = "SELECT * FROM records"
    if not filters:
        return base
    conditions = [f"{k} = '{v}'" for k, v in filters.items()]
    return f"{base} WHERE {' AND '.join(conditions)}"


def saveRecord(db, record):
    return db.insert("records", record)
