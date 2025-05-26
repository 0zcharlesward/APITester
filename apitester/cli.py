import argparse
import sys
from .runner import run_suite

def main(argv=None):
    parser = argparse.ArgumentParser(prog="apitester", description="Run HTTP API tests from YAML")
    parser.add_argument("suite", help="Path to YAML suite file")
    args = parser.parse_args(argv)
    return 0 if run_suite(args.suite) else 1

if __name__ == "__main__":
    sys.exit(main())
