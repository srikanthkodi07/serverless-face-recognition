"""Run the Lambda handler locally against the synthetic fixture image.

Usage: python local_test_harness.py
Requires: pip install -r src/requirements.txt
"""
import json
import sys

sys.path.insert(0, "src")

from lambda_function import handler

if __name__ == "__main__":
    event = {"s3_key": "uploads/test-image.png", "local_path": "tests/fixtures/test-image.png"}
    response = handler(event)
    print(json.dumps(json.loads(response["body"]), indent=2))
