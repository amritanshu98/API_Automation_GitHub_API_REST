# test_crud_issues.py 
# Full CRUD cycle for GitHub Issues.

  
import allure 
import pytest 
import logging 
  
from src.constants.api_constants import APIConstants
from src.helpers.api_requests_wrapper import get_request, post_request, patch_request
from src.helpers.common_verification import (
    verify_http_status_code, verify_response_key,
    verify_response_key_not_none, verify_response_key_is_positive_int,
    verify_content_type_json, verify_response_is_list,
) 
from src.helpers.payload_manager import ( 
    payload_create_issue, payload_update_issue_close, 
    payload_update_issue_reopen, 
) 
from src.utils.utils import Utils

LOGGER = logging.getLogger(__name__)


@allure.feature("GitHub Issues") 
@allure.story("Create Issue") 
class TestCreateIssue: 
  
    @pytest.mark.positive 
    @allure.title("POST /repos/{owner}/{repo}/issues - Create issue (positive)")
    def create_issue_positive(self, github_token, github_username, created_repo):
        response = post_request(
            url=APIConstants().url_create_issue(owner=github_username, repo=created_repo["name"]),
            headers=Utils().common_headers_with_token(github_token),
            payload=payload_create_issue(),
            in_json=False
        )

        LOGGER.info("Created issue #%s", response.json().get("number"))

        verify_http_status_code(response, expected_code=201)
        verify_content_type_json(response)
        verify_response_key_is_positive_int(response.json()["number"])
        verify_response_key(response.json()["title"], "Automated Test Issue")
        verify_response_key(response.json()["state"], "open")
        verify_response_key_not_none(response.json()["html_url"])

    
    @pytest.mark.negative
    @allure.title("POST /issues - Reject issue with no title (422)")
    def test_create_issue_no_title(self, github_token, github_username, created_repo):
        response = post_request(
            url= APIConstants().url_create_issue(owner=github_username, repo=created_repo["name"]),
            headers=Utils().common_headers_with_token(github_token),
            payload={"body": "Missing title"},
            in_json=False
        )
        verify_http_status_code(response, expected_code=422)


@allure.feature("GitHub Issues") 
@allure.story("Read Issue") 
class TestReadIssue(): 
  
    @pytest.mark.positive 
    @allure.title("GET /issues/{number} - Fetch issue by number")
    def get_issue_positive(self, github_token, github_username, created_repo, created_issue):
        response = get_request(
            url=APIConstants().url_get_issue(
                owner=github_username,
                repo=created_repo["name"],
                issue_number=created_issue["number"]
            ),
            headers=Utils().common_headers_with_token(github_token)
        )
        verify_http_status_code(response, expected_code=200)
        verify_response_key(response.json()["number"], created_issue["number"])
        verify_response_key(response.json()["title"], "Automated Test Issue")
        verify_response_key(response.json()["state"], "open")


    @pytest.mark.positive 
    @allure.title("GET /issues - List all open issues in repo")
    def test_list_issues(self, github_token, github_username, created_repo):
        response = get_request(
            url=APIConstants().url_list_issues(
                owner=github_username,
                repo=created_repo["name"]
            ),
            headers=Utils().common_headers_with_token(github_token)
        )
        verify_http_status_code(response, 200)
        verify_response_is_list(response.json())

    @pytest.mark.negative 
    @allure.title("GET /issues/{number} - 404 for non-existent issue") 
    def test_get_nonexistent_issue(self, github_token, github_username, created_repo):
        response = get_request(
            url=APIConstants().url_get_issue(
                owner=github_username,
                repo=created_repo["name"],
                issue_number=99999999
            ),
            headers=Utils().common_headers_with_token(github_token)
        )
        verify_http_status_code(response, expected_code=404)

  
@allure.feature("GitHub Issues") 
@allure.story("Update Issue") 
class TestUpdateIssue(): 
  
    @pytest.mark.positive 
    @allure.title("PATCH /issues - Close an issue")
    def test_close_issue(self, github_token, github_username, created_repo, created_issue):
        response = patch_request(
            url=APIConstants().url_update_issue(
                owner=github_username,
                repo=created_repo["name"],
                issue_number=created_issue["number"]
            ),
            headers=Utils().common_headers_with_token(github_token),
            payload=payload_update_issue_close()
        )
        verify_http_status_code(response, expected_code=200)
        verify_response_key(response.json()["state"], "closed")

    
    @pytest.mark.positive 
    @allure.title("PATCH /issues - Re-Open an issue")
    def test_close_issue(self, github_token, github_username, created_repo, created_issue):
        response = patch_request(
            url=APIConstants().url_update_issue(
                owner=github_username,
                repo=created_repo["name"],
                issue_number=created_issue["number"]
            ),
            headers=Utils().common_headers_with_token(github_token),
            payload=payload_update_issue_reopen()
        )
        verify_http_status_code(response, expected_code=200)
        verify_response_key(response.json()["state"], "open")


    @pytest.mark.negative 
    @allure.title("PATCH /issues - 401 with invalid token")
    def test_update_issue_invalid_token(self, github_username, created_repo, created_issue):
        response = patch_request(
            url=APIConstants().url_update_issue(
                owner=github_username,
                repo=created_repo["name"],
                issue_number=created_issue["number"]
            ),
            headers=Utils().common_headers_with_token("bad+token"),
            payload=payload_update_issue_close()
        )
        verify_http_status_code(response, expected_code=401)

