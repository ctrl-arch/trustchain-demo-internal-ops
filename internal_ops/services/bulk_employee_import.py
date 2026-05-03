import yaml


def parse_employee_import(raw_yaml):
    data = yaml.safe_load(raw_yaml or "[]")
    if data is None:
        return []
    return data
