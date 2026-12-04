def normalize_tag(text):
    result = text.strip().lower()
    if not result:
        raise ValueError("Tag must not be empty")
    return result
