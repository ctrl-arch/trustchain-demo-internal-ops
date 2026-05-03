from datetime import datetime


def create_ticket(payload, employee, user):
    return {
        "id": f"ops-{int(datetime.utcnow().timestamp())}",
        "type": payload.get("type", "access-review"),
        "employee": employee,
        "createdBy": user["subject"],
        "status": "open",
        "createdAt": datetime.utcnow().isoformat() + "Z"
    }
