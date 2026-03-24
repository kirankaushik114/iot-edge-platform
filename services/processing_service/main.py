def filter_data(data):
    return [x for x in data if x is not None and x >= 0]


def aggregate_data(data):
    if not data:
        return {"avg": 0, "min": 0, "max": 0}

    return {
        "avg": sum(data) / len(data),
        "min": min(data),
        "max": max(data)
    }