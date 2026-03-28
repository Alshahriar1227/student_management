def empty_check(value,field_name):
    if not value or not value.strip():
        raise ValueError(f"{field_name} must be given")
    return value.strip()

def roll_validate(value):
    if not value or not value.strip():
        raise ValueError("Roll number must be given")
    if not value.isdigit():
        raise ValueError("Roll number must be a valid integer")
    return int(value.strip())

def name_validate(value):
    if value.isdigit():
        raise ValueError("Name must be a valid string")
    return value.strip()