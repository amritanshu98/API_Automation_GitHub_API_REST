# payload_manager.py 
# Centralised factory for all request payloads used across the test suite. 
# Import individual functions in tests to keep them data-agnostic.
import time

# ── Repository Payloads ──────────────────────────────────────────────────────
def payload_create_repo():
    ts= int(time.time())
    payload = { 
        "name": f"GitHub-Automated-Test-Repo-{ts}",
        "description": "Automated test repository created by GitHub API Framework", 
        "private": False, 
        "auto_init": True, 
        "has_issues": True, 
        "has_projects": False, 
        "has_wiki": False
    }
    return payload

def payload_update_repo_put():
    payload = { 
        "name": "GitHub Automated Test Repo - Updated PUT", 
        "description": "Updated description by automation framework using PUT", 
        "private": False, 
        "auto_init": True, 
        "has_issues": True, 
        "has_projects": False, 
        "has_wiki": False
    }
    return payload

def payload_update_repo_patch():
    payload = { 
        "description": "Updated description by automation framework using - PATCH", 
        "private": False, 
        "has_issues": True, 
        "has_wiki": True
    }
    return payload


# ── Issue Payloads ───────────────────────────────────────────────────────────
def payload_create_issue():
    payload = { 
        "title": "Automated Test Issue", 
        "body": "This issue was created by the API automation framework.",
        "labels": []
    }
    return payload

def payload_update_issue_close():
    payload = {
        "state": "closed",
        "body": "Closing this issue via automation."
    }
    return payload

def payload_update_issue_reopen():
    payload = { 
        "state": "open",
    }
    return payload


# ── Gist Payloads ──────────────────────────────────────────────────────────── 
def payload_create_gist():
    payload = { 
        "description": "Gist created by GitHub API automation framework", 
        "public": True, 
        "files": { 
            "test_file.py": { 
                "content": "# This file was created by the automation framework\nprint('Hello, Gist!')\n" 
            } 
        } 
    }
    return payload

def payload_update_gist():
    payload = { 
        "description": "Updated gist description by automation", 
        "files": { 
            "test_file.py": { 
                "content": "# Updated content\nprint('Updated by automation!')\n" 
            } 
        } 
    }
    return payload


# ── User Payloads ────────────────────────────────────────────────────────────
def payload_update_user_profile():
    payload = { 
        "bio": "Updated via API automation framework", 
        "location": "Automation Land" 
    } 
    return payload