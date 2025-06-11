# API Tester

A small CLI to run HTTP API test cases from YAML.

## Usage

- Put your cases in a YAML file:

```
cases:
  - name: get_example
    method: GET
    url: https://httpbin.org/get
    expect:
      status: 200
      contains: url
```

- Run: `python -m apitester.cli path/to/suite.yaml`

Return code is 0 on success; 1 otherwise.
