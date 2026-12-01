def find_matches(items, allowed):
    return [x for x in items if x in set(allowed)]
