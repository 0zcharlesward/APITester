import yaml
import requests
from .util import load_yaml
from .schema import validate_suite
from .report import CaseResult, summarize

def run_suite(path: str) -> bool:
    suite = load_yaml(path)
    validate_suite(suite)
    results: list[CaseResult] = []
    for case in suite.get('cases', []):
        method = case.get('method', 'GET').upper()
        url = case['url']
        headers = case.get('headers') or {}
        body = case.get('body')
        timeout = float(case.get('timeout', 10))
        error = None
        status_code = None
        try:
            resp = requests.request(method, url, headers=headers, json=body, timeout=timeout)
            status_code = resp.status_code
        except Exception as e:
            error = str(e)
            results.append(CaseResult(case.get('name', url), False, status=None, error=error))
            continue
        expected = case.get('expect', {})
        status = expected.get('status')
        if status is not None and resp.status_code != status:
            results.append(CaseResult(case.get('name', url), False, status=resp.status_code))
            continue
        contains = expected.get('contains')
        if contains:
            text = resp.text
            if not all(s in text for s in (contains if isinstance(contains, list) else [contains])):
                results.append(CaseResult(case.get('name', url), False, status=resp.status_code))
                continue
        # optional JSON path equality (shallow keys)
        expected_json = expected.get('json_eq')
        if expected_json:
            try:
                data = resp.json()
                for k, v in expected_json.items():
                    if data.get(k) != v:
                        results.append(CaseResult(case.get('name', url), False, status=resp.status_code))
                        break
            except ValueError:
                results.append(CaseResult(case.get('name', url), False, status=resp.status_code))
                continue
        results.append(CaseResult(case.get('name', url), True, status=resp.status_code))
    return summarize(results)
