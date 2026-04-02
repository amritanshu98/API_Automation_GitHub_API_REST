# api_constants.py 
# APIConstants - Class which contains all GitHub API endpoints. 
# Keep all URLs here. Never hard-code URLs in test files. 

class APIConstants(object):

    BASE_URL = "https://api.github.com"

    # ── Authenticated User ────────────────────────────────────────────────
    def url_get_auth_user(self):
        return f"{self.BASE_URL}/user"

    # ── Public Users ──────────────────────────────────────────────────────
    def url_get_user(self, username):
        return f"{self.BASE_URL}/users/{username}"
    
    # User Repositories
    def url_get_user_repo(self, username):
        return f"{self.BASE_URL}/users/{username}/repos"
    
    # ── Repositories ────────────────────────────────────────────────────── 
    def url_create_user_repo(self): #POST
        return f"{self.BASE_URL}/user/repos"
    
    def url_get_repo(self, owner, repo):
        return f"{self.BASE_URL}/repos/{owner}/{repo}"
    
    def url_update_repo(self, owner, repo): #PATCH
        return f"{self.BASE_URL}/repos/{owner}/{repo}"
    
    def url_delete_repo(self, owner, repo): #DELETE
        return f"{self.BASE_URL}/repos/{owner}/{repo}"
    

     # ── Issues ──────────────────────────────────────────────────────────── 
    def url_create_issue(self, owner, repo):
        return f"{self.BASE_URL}/repos/{owner}/{repo}/issues"
    
    def url_list_issues(self, owner, repo):
        return f"{self.BASE_URL}/repos/{owner}/{repo}/issues"
    
    def url_get_issue(self, owner, repo, issue_number):
        return f"{self.BASE_URL}/repos/{owner}/{repo}/issues/{issue_number}"
    
    def url_update_issue(self, owner, repo, issue_number):
        return f"{self.BASE_URL}/repos/{owner}/{repo}/issues/{issue_number}"
    
    
    # ── Gists ─────────────────────────────────────────────────────────────
    def url_create_gist(self):
        return f"{self.BASE_URL}/gists"
    
    def url_get_gist(self, gist_id):
        return f"{self.BASE_URL}/gists/{gist_id}"
    
    def url_update_gist(self, gist_id):
        return f"{self.BASE_URL}/gists/{gist_id}"
    
    def url_delete_gist(self, gist_id):
        return f"{self.BASE_URL}/gists/{gist_id}"
    
    def url_list_gist(self):
        return f"{self.BASE_URL}/gists"



    
