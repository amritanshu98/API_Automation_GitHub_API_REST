# test_crud_repos.py 
# Full CRUD cycle for GitHub Repositories. 

  
import allure 
import pytest 
import logging

  
from src.constants.api_constants import APIConstants
from src.helpers.api_requests_wrapper import ( 
    get_request, post_request,put_request, patch_request, delete_request) 
from src.helpers.common_verification import ( 
    verify_http_status_code, verify_response_key, 
    verify_response_key_not_none, verify_response_key_is_positive_int, 
    verify_delete_status, verify_content_type_json, verify_field_contains, 
) 
from src.helpers.payload_manager import (payload_create_repo, payload_update_repo_patch, payload_update_repo_put)
from src.utils.utils import Utils 

LOGGER = logging.getLogger(__name__)

@allure.feature("GitHub Repositories") 
@allure.story("Create Repository") 
class TestCreateRepository(object):

    @pytest.mark.positive 
    @allure.title("POST /user/repos - Create a new repository (positive)") 
    @allure.description("Create a new repository with valid payload. Verify 201 status, non-null id, and correct name prefix.")
    def test_create_repo_positive(self, github_token):
        response = post_request(
            url=APIConstants().url_create_user_repo(),
            headers=Utils().common_headers_with_token(github_token),
            payload=payload_create_repo(),
            in_json=False
        )
        verify_http_status_code(response, expected_code=201)
        verify_content_type_json(response)
        verify_response_key_is_positive_int(response.json()["id"])
        verify_response_key_not_none(response.json()["html_url"])
        verify_field_contains(response.json()["name"], "GitHub-Automated-Test-")

        # Cleanup this independently-created repo 
        # owner = response.json()["owner"]["login"] 
        # delete_request( 
        #     url=APIConstants.url_delete_repo(owner, response.json()["name"]), 
        #     headers=Utils().common_headers_with_token(github_token)
        # )


    @pytest.mark.negative 
    @allure.title("POST /user/repos - Reject empty payload") 
    def test_create_repo_empty_payload(self, github_token):
        response = post_request(
            url=APIConstants().url_create_user_repo(),
            headers=Utils().common_headers_with_token(github_token),
            payload={},
            in_json=False
        )
        verify_http_status_code(response, expected_code=422)
        

@allure.feature("GitHub Repositories") 
@allure.story("Read Repository") 
class TestReadRepository(object): 
  
    @pytest.mark.positive 
    @allure.title("GET /repos/{owner}/{repo} - Fetch repository by name")
    def test_get_repo_positive(self, github_username, github_token, created_repo):
        response = get_request(
            url=APIConstants().url_get_repo(owner=github_username, repo=created_repo["name"]),
            headers=Utils().common_headers_with_token(github_token)
        )
        verify_http_status_code(response, expected_code=200)
        verify_response_key_is_positive_int(response.json()["id"])
        verify_response_key(response.json()["name"], created_repo["name"])
        verify_response_key(response.json()["owner"]["login"], github_username)

    @pytest.mark.negative 
    @allure.title("GET /repos/{owner}/{repo} - 404 for non-existent repo")
    def test_get_nonexistent_repo(self, github_token, github_username):
        response = get_request(
            url=APIConstants().url_get_repo(owner=github_username, repo="repo-that-does-not-exist-xyz"),
            headers=Utils().common_headers_with_token(github_token)
        )
        verify_http_status_code(response, expected_code=404)



@allure.feature("GitHub Repositories") 
@allure.story("Update Repository") 
class TestUpdateRepository: 
  
    @pytest.mark.positive 
    @allure.title("PUT /repos - Update repo description and wiki flag") 
    def test_update_repo_positive(self, github_token, github_username, created_repo):
        response = put_request(url=APIConstants().url_update_repo(
            owner=github_username, 
            repo=created_repo["name"]),
            headers=Utils().common_headers_with_token(github_token),
            payload=payload_update_repo_put(),
            in_json=False
            )
        verify_http_status_code(response, expected_code=200)
        verify_response_key(response.json()["description"], payload_update_repo_put()["description"])

    
    @pytest.mark.positive 
    @allure.title("PATCH /repos - Update repo description and wiki flag") 
    def test_update_repo_positive(self, github_token, github_username, created_repo):
        response = patch_request(url=APIConstants().url_update_repo(
            owner=github_username, 
            repo=created_repo["name"]),
            headers=Utils().common_headers_with_token(github_token),
            payload=payload_update_repo_patch(),
            in_json=False
            )
        verify_http_status_code(response, expected_code=200)
        verify_response_key(response.json()["description"], payload_update_repo_patch()["description"])
        verify_response_key(response.json()["has_wiki"], True)

    @pytest.mark.negative 
    @allure.title("PATCH /repos - Reject update with invalid token") 
    def test_update_repo_invalid_token(self, github_username, created_repo): 
        response = patch_request( 
            url=APIConstants().url_update_repo(github_username, created_repo["name"]), 
            headers=Utils().common_headers_with_token("bad_token_xyz"), 
            payload=payload_update_repo_patch(), 
            in_json=False 
        ) 
        verify_http_status_code(response, expected_code=401) 





@allure.feature("GitHub Repositories")
@allure.story("Delete Repository")
class TestDeleteRepository(object):

    @pytest.mark.positive 
    @allure.title("DELETE /repos - Delete a repository and confirm 404") 
    def test_delete_repo_positive(self, github_username, created_repo):
        response = delete_request(
            url=APIConstants().url_delete_repo(github_username, created_repo["name"]),
            headers=Utils().common_headers_for_delete(),
            )
        
        verify_delete_status(response)
