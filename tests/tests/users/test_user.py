# test_user.py 
# Tests covering GET /user (authenticated) and GET /users/{username}

import allure
import pytest
import logging

from src.constants.api_constants import APIConstants
from src.helpers.api_requests_wrapper import get_request
from src.helpers.common_verification import (
    verify_http_status_code, 
    verify_response_key, 
    verify_response_key_not_none, 
    verify_response_key_is_positive_int, 
    verify_content_type_json, 
    verify_response_is_list)
from src.utils.utils import Utils

LOGGER = logging.getLogger(__name__)

 
@allure.feature("GitHub Users") 
@allure.story("Authenticated User") 
class TestAuthenticatedUser(object):
  
    @pytest.mark.positive 
    @allure.title("GET /user - Verify authenticated user details") 
    @allure.description("Call GET /user with a valid PAT and verify that the response contains a non-null login, id, and correct type.") 
    def test_get_authenticated_user_positive(self, github_token):
        response = get_request(
            url=APIConstants().url_get_auth_user(),
            headers=Utils().common_headers_with_token(github_token)
        )
        LOGGER.info("Authenticated User: %s", response.json()["login"])

        verify_http_status_code(response, expected_code=200)
        verify_content_type_json(response)
        data = response.json()
        verify_response_key_not_none(data["login"])
        verify_response_key_is_positive_int(data["id"])
        verify_response_key(data["type"], "User")
        print(data)


    @pytest.mark.negative 
    @allure.title("GET /user - Reject request with invalid token") 
    @allure.description("Call GET /user with a deliberately invalid token and expect 401 Unauthorized") 
    def test_get_authenticated_user_invalid_token(self):
        response = get_request(
            url=APIConstants().url_get_auth_user(),
            headers=Utils().common_headers_with_token("invalid_token_12345")
        )
        verify_http_status_code(response, expected_code=401)

    
     
@allure.feature("GitHub Users") 
@allure.story("Public User Profile") 
class TestPublicUser(object):
    
    @pytest.mark.positive 
    @allure.title("GET /users/{username} - Retrieve public user profile") 
    @allure.description("Fetch the public profile of the authenticated user via GET /users/{username} and confirm key fields are present.") 
    def test_get_public_user_positive(self, github_username):
        response = get_request(
            url=APIConstants().url_get_user(github_username),
            headers=Utils().common_headers_json()
        )
        LOGGER.info("Public profile for: %s", github_username)

        verify_http_status_code(response, expected_code=200)
        data = response.json()
        verify_response_key(data["login"], github_username)
        verify_response_key_is_positive_int(data["id"])
        verify_response_key_not_none(data["html_url"])

    @pytest.mark.negative 
    @allure.title("GET /users/{username} - 404 for non-existent user") 
    @allure.description( 
        "Request the profile of a user that does not exist and expect 404 Not Found." 
    ) 
    def test_get_nonexistent_user(self):
        response = get_request(
                url=APIConstants().url_get_user("invalid_user_abc_999"),
                headers=Utils().common_headers_json(),
            )
        
        verify_http_status_code(response, expected_code=404)

    
    @pytest.mark.positive 
    @allure.title("GET /users/{username}/repos - List public repos of a user") 
    @allure.description( 
        "Retrieve the public repositories list for a known user and confirm the response is a list.") 
    def test_list_user_repos(self, github_username):
        response = get_request(
            url=APIConstants().url_get_user_repo(github_username),
            headers=Utils().common_headers_json()
        )
        verify_http_status_code(response, expected_code=200)
        verify_response_is_list(response.json())




