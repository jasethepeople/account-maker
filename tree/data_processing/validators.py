def validate_data(data):
    if not isinstance(data, dict):
        return False
    value = data.get("required_field")
    return isinstance(value, int) and not isinstance(value, bool)
