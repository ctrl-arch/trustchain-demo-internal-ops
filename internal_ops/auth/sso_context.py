def current_internal_user(headers):
    return {
        "subject": headers.get("X-Employee-Id", "emp-demo"),
        "department": headers.get("X-Department", "people-ops"),
        "roles": ["hr-support"]
    }
