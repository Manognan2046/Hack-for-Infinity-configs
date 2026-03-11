import os
from github import Github
from github import Auth
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("token")
auth = Auth.Token(token)
g = Github(auth=auth)

try:
    org = g.get_organization("Hack-for-Infinity")
    print(f"--- Organization: {org.name} ---")

    # Fetching all repos in the org
    repos = org.get_repos()

    for repo in repos:
        print(f"\nRepo Name: {repo.name}")
        print(f"URL:       {repo.html_url}")
        
        # Pretty printing collaborators
        try:
            collaborators = repo.get_collaborators()
            collab_names = [c.login for c in collaborators]
            
            if collab_names:
                print(f"Collabs:   {', '.join(collab_names)}")
            else:
                print("Collabs:   None found.")
        except Exception as e:
            print(f"Collabs:   Access Denied (Check token permissions)")

        print("-" * 30)

finally:
    g.close()