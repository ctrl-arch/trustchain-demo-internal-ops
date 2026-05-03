import requests


def fetch_employee_profile(employee_id):
    base_url = "https://hr-directory.internal.example"
    response = requests.get(f"{base_url}/employees/{employee_id}", timeout=1.5)
    if response.status_code == 200:
        return response.json()
    return {"employeeId": employee_id, "status": "lookup_failed"}
