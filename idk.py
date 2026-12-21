import requests
import os


# Steam information

Api_key = os.getenv("")

Steam_id = "https://steamcommunity.com/id/NumberSword/"

Url = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"


# sending info

params = {
    "key": Api_key,
    "steamid": Steam_id,
    "include_appinfo": True,
    "include_played_free_games": True
}


#send request

response = requests.get(Url, params=params, timeout=15)

# Check for errors
response.raise_for_status()

# Convert Steam's response into Python data
data = response.json()

# Display the games
games = data.get("response", {}).get("games", [])

for game in games:
    print("Game:", game["name"])
    print("Hours:", round(game["playtime_forever"] / 60, 1))
    print("-------------------")
