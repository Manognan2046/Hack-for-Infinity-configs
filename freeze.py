import os
from github import Github
from github import Auth
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("token")

auth = Auth.Token(token)
g = Github(auth=auth)

org = g.get_organization("Hack-for-Infinity")

print(org.name)

repos = org.get_repos()

for repo in repos: #in all of repo
    print(repo.name)

    collaborators = repo.get_collaborators() # collaborators in that repo

    repo.edit(archived=False)

    for c in collaborators:
        if c.login != "csieeesbuceou":
            repo.add_to_collaborators(c, "pull") #change to read only

            perms = repo.get_collaborator_permission(c) # get the permissions to check
            print(c.login, perms)

    print("\n")

g.close()