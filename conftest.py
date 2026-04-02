# conftest.py 
# Session-scoped pytest fixtures shared across the entire test suite. 

import allure
import pytest

from src.constants.api_constants import APIConstants
from src.helpers.api_requests_wrapper import *
from src.helpers.common_verification import *
from src.helpers.payload_manager import *
from src.utils.utils import Utils

# ── Authentication / Token ──────────────────────────────────────────────────── 
@pytest.fixture(scope='session')
def github_token():
    # Retrieve the GitHub PAT from GITHUB_TOKEN env variable. 
    # Validates the token is working by calling GET /user. 
    # Returns the token string for use in all test headers. 
    token = Utils().get_github_token()
    response = get_request(
        url= APIConstants().url_get_auth_user(),
        headers= Utils().common_headers_with_token(token)

    )
    verify_http_status_code(response, expected_code=200)
    verify_response_key_not_none(response.json().get("login"))
    print(token)
    return token

@pytest.fixture(scope='session')
def github_username(github_token):
    response = get_request(
        url=APIConstants().url_get_auth_user(),
        headers=Utils().common_headers_with_token(github_token)
    )
    verify_http_status_code(response, expected_code=200)
    print(response)
    print(response.json()["login"])
    return response.json()["login"]

# ── Repository ──────────────────────────────────────────────────────────────── 
@pytest.fixture(scope='session')
def created_repo(github_token, github_username):

    response = post_request(
        url= APIConstants().url_create_user_repo(),
        headers=Utils().common_headers_with_token(github_token),
        payload=payload_create_repo(),
        in_json=False
    )
    verify_http_status_code(response, expected_code=201)
    repo_data = response.json()
    verify_response_key_not_none(repo_data["id"])

    yield repo_data

    delete_request(
        url=APIConstants().url_delete_repo(
            owner=github_username,
            repo=repo_data["name"]),
        headers=Utils().common_headers_for_delete()
    )



# ── Issue ─────────────────────────────────────────────────────────────────────
@pytest.fixture(scope='session')
def created_issue(github_token, github_username, created_repo):
    response = post_request(
        url=APIConstants().url_create_issue(
            owner=github_username, 
            repo=created_repo["name"]),
        headers= Utils().common_headers_with_token(github_token),
        payload=payload_create_issue(),
        in_json=False
    )
    verify_http_status_code(response, expected_code=201)
    issue_data = response.json()
    verify_response_key_not_none(issue_data["number"])
    return issue_data



# ── Gist ────────────────────────────────────────────────────────────────────── 
@pytest.fixture(scope='session')
def created_gist(github_token):
    response = post_request(
        url=APIConstants().url_create_gist(),
        headers = Utils().common_headers_with_token(github_token),
        payload=payload_create_gist(),
        in_json=False
    )
    verify_http_status_code(response, expected_code=201)
    gist_data = response.json()
    verify_response_key_not_none(gist_data["id"])

    yield gist_data

    delete_request(
        url=APIConstants().url_delete_gist(gist_id=gist_data["id"]),
        headers=Utils().common_headers_with_token(github_token)
    )






