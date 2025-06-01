from apitester.runner import run_suite


def test_sample_suite_passes():
    assert run_suite('tests/sample_suite.yaml') is True
