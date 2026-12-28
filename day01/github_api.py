import json
from urllib.request import urlopen

username = "octocat"
url = f"https://api.github.com/users/{username}"

with urlopen(url, timeout=10) as response:
    data = json.load(response)

print("Name:", data["name"])
print("Public repos:", data["public_repos"])
