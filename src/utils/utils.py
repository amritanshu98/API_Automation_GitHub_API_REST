# utils.py 
# Common utilities: header builders, env/config readers, schema loaders. 

import os
import json
from pathlib import Path

class Utils(object):

     # ── Token ────────────────────────────────────────────────────────────────
     def get_github_token(self):
        # Retrieve the GitHub PAT from the GITHUB_TOKEN environment variable. 
        # Raises EnvironmentError if not set so tests fail early with a clear message.
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise EnvironmentError("Token missing!")
        # print(token)
        return token
     
     
     def get_github_username(self):
         username = os.environ.get("GITHUB_USERNAME")
         if not username:
            raise EnvironmentError("Username missing!")
        #  print(username)
         return username
     
     # ── Header Builders ────────────────────────────────────────────────────── 
     def common_headers_json(self):
         return{
             "Content-Type": "application/json",
             "Accept": "application/vnd.github+json",
             "Authorization": f"Bearer {Utils().get_github_token()}",
             "X-GitHub-Api-Version": "2022-11-28"
         }
     
     def common_headers_for_delete(self):
         return{
             "Accept": "application/vnd.github+json",
             "Authorization": f"Bearer {Utils().get_github_token()}",
             "X-GitHub-Api-Version": "2022-11-28"
         }
     
     def common_headers_with_token(self,token):
         return{
             "Content-Type": "application/json",
             "Accept": "application/vnd.github+json",
             "Authorization": f"Bearer {token}",
             "X-GitHub-Api-Version": "2022-11-28"
         }
     
     # ── Schema / Data Loaders ────────────────────────────────────────────────
     def load_json_schema(self, filename):
         with open (filename, "r") as file:
             return json.load(file)
         
     

# Utils().get_github_token()
# Utils().get_github_username()
     