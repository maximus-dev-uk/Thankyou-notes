import requests
import os

from Api_key import Actual_api_key





# Steam information

print("API key loaded:", bool(Actual_api_key))

Steam_id = "76561199095329299"

Url = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/"


# sending info

params = {
    "key": Actual_api_key,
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

achievements = data.get("playerstats", {}).get("achievements", [])

print("\nGames found:", len(games))
print("")

for game in games:
    if game.get("name") == "Pathogenic":
        appid = game.get("appid")

        achievement_url = "https://api.steampowered.com/ISteamUserStats/GetPlayerAchievements/v1/"

        achievement_params = {
            "key": Actual_api_key,
            "steamid": Steam_id,
            "appid": game.get("appid"),
            "l": "english"
        }

        achievement_response = requests.get(achievement_url, params=achievement_params)

        achievement_data = achievement_response.json()
        achievements = achievement_data.get("playerstats", {}).get("achievements", [])

        Pathogenic_unlocked = sum(a.get("achieved") == 1 for a in achievements)
        Pathogenic_total = len(achievements)
        Pathogenic_hours = (game.get("playtime_forever")) / 60

        
        print("Achievments = ",Pathogenic_unlocked,"out of", Pathogenic_total)
        print("Pathogenic", round(Pathogenic_hours, 1), "hours" )
        
        
        print("")

#     elif game.get("name") == "Booster Pack Heroes":
#         BPH_hours = (game.get("playtime_forever")) / 60
#         print("Booster Pack Heroes", round(BPH_hours, 1), "hours" ) 

#     elif game.get("name") == "CRACK":
#         Crack_hours = (game.get("playtime_forever")) / 60
#         print("CRACK", round(Crack_hours, 1), "hours" )

#     elif game.get("name") == "Schedule I":
#         SI_hours = (game.get("playtime_forever")) / 60
#         print("Schedule I", round(SI_hours, 1), "hours" )
        
# #Pathogenic