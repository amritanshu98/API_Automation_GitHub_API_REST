# debug_token.py
import os
import requests

print("=" * 60)

# Check 1: Is env var set?
token = os.environ.get("GITHUB_TOKEN", None)
username = os.environ.get("GITHUB_USERNAME", None)

print(f"GITHUB_TOKEN set    : {token is not None}")
print(f"GITHUB_TOKEN value  : {repr(token)}")
print(f"GITHUB_USERNAME set : {username is not None}")
print(f"GITHUB_USERNAME     : {repr(username)}")

print("=" * 60)

if not token:
    print("STOP: GITHUB_TOKEN is not set. Export it first.")
    exit(1)

# Check 2: Does GitHub accept it?
response = requests.get(
    "https://api.github.com/user",
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }
)

print(f"GitHub API status   : {response.status_code}")
print(f"GitHub response     : {response.json()}")
print("=" * 60)