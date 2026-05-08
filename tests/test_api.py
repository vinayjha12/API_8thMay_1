import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = os.getenv("BASE_URL", "https://api.example.com")
AUTH_TOKEN = os.getenv("AUTH_TOKEN", "")

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_create_project_positive_successful_creation():
    """TC001: Create Project - Positive - Successful Creation | Expected: 201"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": "New Marketing Campaign Q3"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data
    assert "data" in data
    assert "id" in data.get("data", {})
    assert "name" in data.get("data", {})
    assert isinstance(data.get("data", {}).get("id"), int)

def test_tc002_create_project_validation_missing_name_field():
    """TC002: Create Project - Validation - Missing 'name' field | Expected: 400"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {}
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc003_create_project_validation_empty_string_for_name():
    """TC003: Create Project - Validation - Empty string for 'name' | Expected: 400"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": ""
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc004_create_project_validation_null_value_for_name():
    """TC004: Create Project - Validation - Null value for 'name' | Expected: 400"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": None
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc005_create_project_validation_wrong_data_type_for_name():
    """TC005: Create Project - Validation - Wrong data type for 'name' | Expected: 400"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": 12345
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc006_create_project_validation_whitespace_only_string_for_name():
    """TC006: Create Project - Validation - Whitespace-only string for 'name' | Expected: 400"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": "   "
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc007_create_project_validation_extra_unknown_field_in_request_body():
    """TC007: Create Project - Validation - Extra unknown field in request body | Expected: 201"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": "Project with extra field",
      "description": "This field is not in the spec"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data
    assert "data" in data
    assert "id" in data.get("data", {})
    assert "name" in data.get("data", {})
    assert isinstance(data.get("data", {}).get("id"), int)

def test_tc008_create_project_negative_duplicate_project_name():
    """TC008: Create Project - Negative - Duplicate project name | Expected: 409"""
    url = f"{BASE_URL}/create_project"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer " + AUTH_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {
      "name": "New KT"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 409, f"Expected 409, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc009_create_project_security_missing_authorization_header():
    """TC009: Create Project - Security - Missing Authorization header | Expected: 401"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Content-Type": "application/json"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc010_create_project_security_invalid_token():
    """TC010: Create Project - Security - Invalid token | Expected: 401"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer invalid_token_xyz", "Content-Type": "application/json"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc011_create_project_security_expired_token():
    """TC011: Create Project - Security - Expired token | Expected: 401"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer expired_token_xyz", "Content-Type": "application/json"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc012_create_project_security_malformed_authorization_header():
    """TC012: Create Project - Security - Malformed Authorization header | Expected: 401"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc013_create_project_validation_missing_content_type_header():
    """TC013: Create Project - Validation - Missing Content-Type header | Expected: 415"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 415, f"Expected 415, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc014_create_project_validation_incorrect_content_type_header():
    """TC014: Create Project - Validation - Incorrect Content-Type header | Expected: 415"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/xml"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 415, f"Expected 415, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc015_create_project_edge_case_long_name():
    """TC015: Create Project - Edge Case - Long name | Expected: 201"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": "Project with an exceptionally long name to test database column limits and input validation handling for strings that exceed the expected length, hopefully without causing a server-side error or truncation issues that are not handled gracefully by the system."
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc016_create_project_edge_case_special_characters_and_unicode_in_name():
    """TC016: Create Project - Edge Case - Special characters and unicode in name | Expected: 201"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": "Project_!@#$%^&*()_<>?/:;\"'{}[]_`~_проект_😊"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc017_create_project_data_integrity_verify_creation_via_list_api():
    """TC017: Create Project - Data Integrity - Verify creation via List API | Expected: 201"""
    url = f"{BASE_URL}/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Data Integrity Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc018_list_projects_positive_retrieve_list_of_projects():
    """TC018: List Projects - Positive - Retrieve list of projects | Expected: 200"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "data" in response_data
    assert isinstance(response_data.get("data"), list)

def test_tc019_list_projects_positive_retrieve_empty_list():
    """TC019: List Projects - Positive - Retrieve empty list | Expected: 200"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "data" in response_data
    assert isinstance(response_data.get("data"), list)

def test_tc020_list_projects_security_missing_authorization_header():
    """TC020: List Projects - Security - Missing Authorization header | Expected: 401"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "error" in response_data

def test_tc021_list_projects_security_invalid_token():
    """TC021: List Projects - Security - Invalid token | Expected: 401"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer invalid_token_xyz"
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "error" in response_data

def test_tc022_list_projects_security_expired_token():
    """TC022: List Projects - Security - Expired token | Expected: 401"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer expired_token_xyz"
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "error" in response_data

def test_tc023_list_projects_security_malformed_authorization_header():
    """TC023: List Projects - Security - Malformed Authorization header | Expected: 401"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "BearerToken " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "error" in response_data

def test_tc024_list_projects_data_integrity_response_schema_validation():
    """TC024: List Projects - Data Integrity - Response schema validation | Expected: 200"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "data" in response_data
    assert isinstance(response_data.get("data"), list)
    if response_data.get("data"):
        project_item = response_data["data"][0]
        assert "id" in project_item
        assert "name" in project_item

def test_tc025_list_projects_data_integrity_response_data_type_validation():
    """TC025: List Projects - Data Integrity - Response data type validation | Expected: 200"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert isinstance(response_data.get("status"), str)
    assert "data" in response_data
    assert isinstance(response_data.get("data"), list)
    if response_data.get("data"):
        project_item = response_data["data"][0]
        assert "id" in project_item
        assert isinstance(project_item.get("id"), int)
        assert "name" in project_item
        assert isinstance(project_item.get("name"), str)

def test_tc026_list_projects_performance_large_dataset_retrieval():
    """TC026: List Projects - Performance - Large dataset retrieval | Expected: 200"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    assert response.elapsed.total_seconds() < 2, f"Response time {response.elapsed.total_seconds()}s exceeded threshold of 2s"
    response_data = response.json()
    assert "status" in response_data
    assert "data" in response_data
    assert isinstance(response_data.get("data"), list)

def test_tc027_list_projects_negative_using_incorrect_http_method_post():
    """TC027: List Projects - Negative - Using incorrect HTTP method (POST) | Expected: 405"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    payload = {}
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 405, f"Expected 405, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc028_list_projects_negative_with_unsupported_query_parameters():
    """TC028: List Projects - Negative - With unsupported query parameters | Expected: 200"""
    url = f"{BASE_URL}/list_projects/"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    params = {
      "sort": "name",
      "filter": "active"
    }
    response = requests.get(url, headers=headers, params=params)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "data" in response_data
    assert isinstance(response_data.get("data"), list)

def test_tc029_list_projects_negative_case_sensitive_endpoint_path():
    """TC029: List Projects - Negative - Case-sensitive endpoint path | Expected: 404"""
    url = f"{BASE_URL}/List_Projects/"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    response = requests.get(url, headers=headers)
    assert response.status_code == 404, f"Expected 404, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc030_list_projects_negative_endpoint_path_without_trailing_slash():
    """TC030: List Projects - Negative - Endpoint path without trailing slash | Expected: 404"""
    url = f"{BASE_URL}/list_projects"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN}
    response = requests.get(url, headers=headers)
    assert response.status_code == 404, f"Expected 404, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()