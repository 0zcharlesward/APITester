SCHEMA = {
    'type': 'object',
    'properties': {
        'cases': {'type': 'array'},
    },
}

def validate_suite(suite: dict) -> None:
    if not isinstance(suite, dict) or 'cases' not in suite:
        raise ValueError('suite must have cases')
    if not isinstance(suite['cases'], list):
        raise ValueError('cases must be a list')
