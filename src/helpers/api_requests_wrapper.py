# api_requests_wrapper.py 
# Thin wrappers around requests for GET, POST, PATCH, PUT, DELETE. 
# Every wrapper accepts optional headers/auth so tests stay declarative. 

import json
import requests


def get_request(url, headers, params=None):
    # Send a GET request and return the raw Response object.
    response = requests.get(url=url, headers=headers, params=params)
    return response

def post_request(url, headers, payload, in_json=False):
    # Send a POST request. 
    # in_json=True  -> return parsed JSON dict 
    # in_json=False -> return raw Response object 
    # """ 
    response = requests.post(url=url, headers=headers, data=json.dumps(payload))
    if in_json is True:
        return response.json()
    return response

def patch_request(url, headers, payload, in_json=False):
    # Send a PATCH request (partial update). 
    # in_json=True  -> return parsed JSON dict 
    # in_json=False -> return raw Response object 
    response = requests.patch(url=url, headers=headers, data=json.dumps(payload))
    if in_json is True:
        return response.json()
    return response

def put_request(url, headers, payload, in_json=False):
    # Send a PUT request (full replacement). 
    # in_json=True  -> return parsed JSON dict 
    # in_json=False -> return raw Response object 
    response = requests.put(url=url, headers=headers, json=payload)
    if in_json:
        return response.json()
    return response

def delete_request(url, headers, in_json=False):
    # Send a DELETE request. 
    # GitHub DELETE endpoints return 204 No Content on success. 
    # in_json=True  -> attempt to parse body (use carefully) 
    # in_json=False -> return raw Response object
    response = requests.delete(url=url, headers=headers)
    if in_json == True:
        return response.json()
    return response


