import requests
import json

# Function to get GitHub profile information for a given username
def get_github_profile(username):

    # Get user profile data from GitHub API
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    # Get data of the specified user
    if response.status_code == 200:
        data = response.json()

        # Get the list of public repositories for the user
        repos_url = f"https://api.github.com/users/{username}/repos"
        repos_response = requests.get(repos_url)

        if repos_response.status_code == 200:
            repos = repos_response.json()
        else:
            repos = []
        
        # Get the programming languages used in the repositories
        languages = []

        for repo in repos:
            if repo["language"]:
                languages.append(repo["language"])


        profile = {
            "name": data["name"],                               #show name of the user
            "company": data["company"],                         #show company of the user
            "location": data["location"],                       #show location of the user
            "twitter_username": data["twitter_username"],       #show twitter username of the user
            "followers": data["followers"],                     #show number of followers of the user
            "created_at": data["created_at"],                   #show the date when the user created their GitHub account
            "updated_at": data["updated_at"],                   #show the date when the user last updated their GitHub profile
            "public_repositories": [repo["name"] for repo in repos],#show the list of public repositories for the user
            "languages": list(set(languages))                   #show the unique programming languages used by the user
        }
        return profile

    else:
        print(f"Failed to retrieve data for user {username}. Status code: {response.status_code}")
        return None

if __name__ == "__main__":
    profile = get_github_profile("torvalds")

    if profile:
        with open("target_profile.json", "w") as file:
            json.dump(profile, file, indent=4)

        print("Profile saved to target_profile.json")