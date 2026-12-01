def find_matches(items, allowed):
    allowed_set = set(allowed)
    return [x for x in items if x in allowed_set]
