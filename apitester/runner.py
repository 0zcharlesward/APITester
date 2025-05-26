import yaml
import requests

def run_suite(path: str) -> bool:
    with open(path, 'r', encoding='utf-8') as f:
        suite = yaml.safe_load(f) or {}
    all_ok = True
    for case in suite.get('cases', []):
        method = case.get('method', 'GET').upper()
        url = case['url']
        headers = case.get('headers') or {}
        body = case.get('body')
        resp = requests.request(method, url, headers=headers, json=body)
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
    return all_ok
