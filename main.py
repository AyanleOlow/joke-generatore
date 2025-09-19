import requests
joke = requests.get("https://official-joke-api.appspot.com/random_joke").json()
print(joke["setup"])
print(joke["punchline"])
