import json
import urllib.request

url = "https://api.github.com/users/BuhariAliyuAI"
bayani = json.loads(urllib.request.urlopen(url).read())

print("Suna:", bayani["login"])
print("Repos:", bayani["public_repos"])
print("Masu bi:", bayani["followers"])
print("Bio:", bayani["bio"])
