# common_verification.py 
# Reusable assertion helpers used across all test modules. 
# Covers: HTTP status codes, JSON keys, lists, headers, JSON schema. 

import jsonschema
import pytest

# ── HTTP Status Code ───────────────────────────────────────────────────────── 
def verify_http_status_code(response, expected_code): 
    actual = response.status_code 
    assert actual == expected_code, ( 
        f"Status code mismatch - Expected: {expected_code}, Actual: {actual}\n" 
        f"Response body: {response.text}" 
    )


# ── Key / Value checks ───────────────────────────────────────────────────────
def verify_response_key(actual_value, expected_value):
    assert actual_value == expected_value, (f"Value mismatch - Expected: '{expected_value}', Got: '{actual_value}'")

def verify_response_key_not_none(value):
    assert value is not None, "Field is None - expected a non-null value"

def verify_response_key_not_empty(value):
    assert value, f"Field is empty - expected a non-empty string, got: '{value}'"

def verify_response_key_is_positive_int(value):
    assert isinstance(value, int) and value > 0, ( f"Expected a positive integer, got: {value!r}")

def verify_field_contains(actual_value, substring):
    assert substring in actual_value, (f"Expected '{substring}' to appear in '{actual_value}'")


# ── List / Collection checks ─────────────────────────────────────────────────
def verify_response_is_list(value):
    assert isinstance(value, list), f"Expected List, got: {type(value).__name__}"

def verify_not_empty(value):
    assert len(value) > 0, "Expected a non-empty list, got an empty list"


# ── Boolean field checks ─────────────────────────────────────────────────────
def verify_field_is_true(value):
    assert value is True, f"Expected: True, got: {value!r}"

def verify_field_is_false(value):
    assert value is False, f"Expected: False, got: {value!r}"


# ── Delete verification ─────────────────────────────────────────────────────── 
  
def verify_delete_status(response): 
    assert response.status_code == 204, ( 
        f"Delete failed - Expected: 204, Actual: {response.status_code}\n" 
        f"Response body: {response.text}" 
    )


# ── JSON Schema validation ───────────────────────────────────────────────────
def verify_json_schema(response_json, schema):
    try:
        jsonschema.validate(instance=response_json, schema=schema)
    except jsonschema.ValidationError as e:
        print(e.message)
        pytest.fail("Schema Validation Error")


# ── Header checks ────────────────────────────────────────────────────────────
def verify_response_header(response, header_name, expected_value):
    actual = response.headers.get(header_name, "")
    assert expected_value in actual, (
        f"Header '{header_name}' mismatch - Expected to contain '{expected_value}'," 
        f"Got: '{actual}'"
        )
    
def verify_content_type_json(response):
    verify_response_header(response, "Content-Type", "application/json")
        


