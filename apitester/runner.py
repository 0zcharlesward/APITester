import yaml
import requests
from .util import load_yaml
from .schema import validate_suite

def run_suite(path: str) -> bool:
    suite = load_yaml(path)
    validate_suite(suite)
    all_ok = True
    for case in suite.get('cases', []):
        method = case.get('method', 'GET').upper()
        url = case['url']
        headers = case.get('headers') or {}
        body = case.get('body')
        timeout = float(case.get('timeout', 10))
        resp = requests.request(method, url, headers=headers, json=body, timeout=timeout)
        expected = case.get('expect', {})
        status = expected.get('status')
        if status is not None and resp.status_code != status:
            all_ok = False
            continue
        contains = expected.get('contains')
        if contains:
            text = resp.text
            if not all(s in text for s in (contains if isinstance(contains, list) else [contains])):
                all_ok = False
        # optional JSON path equality (shallow keys)
        expected_json = expected.get('json_eq')
        if expected_json:
            try:
                data = resp.json()
                for k, v in expected_json.items():
                    if data.get(k) != v:
                        all_ok = False
                        break
            except ValueError:
                all_ok = False
    return all_ok
