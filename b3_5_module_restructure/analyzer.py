def analyze(items):
    from core import process_data
    result = process_data(items)
    return sum(result)
