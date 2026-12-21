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

print("\nTotal games found:", len(games))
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

        print("Pathogenic:")
        achievement_data = achievement_response.json()
        achievements = achievement_data.get("playerstats", {}).get("achievements", [])

        Pathogenic_unlocked = sum(a.get("achieved") == 1 for a in achievements)
        Pathogenic_total = len(achievements)
        Pathogenic_hours = (game.get("playtime_forever")) / 60
        print("Achievments = ",Pathogenic_unlocked,"out of", Pathogenic_total)

        Pathogenic_completion = round(Pathogenic_unlocked / Pathogenic_total * 100)
        print(Pathogenic_completion,"% Completion")
        
        print("Hours played:", round(Pathogenic_hours, 1), "hours" )
        print("")

    elif game.get("name") == "Booster Pack Heroes":
        appid = game.get("appid")

        achievement_url = "https://api.steampowered.com/ISteamUserStats/GetPlayerAchievements/v1/"

        achievement_params = {
            "key": Actual_api_key,
            "steamid": Steam_id,
            "appid": game.get("appid"),
            "l": "english"
        }

        BPH_achievement_response = requests.get(achievement_url, params=achievement_params)

        print("Booster Pack Heroes:")
        BPH_achievement_data = BPH_achievement_response.json()
        BPH_achievements = BPH_achievement_data.get("playerstats", {}).get("achievements", [])

        BPH_unlocked = sum(a.get("achieved") == 1 for a in BPH_achievements)
        BPH_total = len(BPH_achievements)
        BPH_hours = (game.get("playtime_forever")) / 60
        print("Achievments = ",BPH_unlocked,"out of", BPH_total)

        BPH_completion = round(BPH_unlocked / BPH_total * 100)
        print(BPH_completion,"% Completion")
        
        print("Hours Played:", round(BPH_hours, 1), "hours" )
        print("")
    elif game.get("name") == "CRACK":
        appid = game.get("appid")

        achievement_url = "https://api.steampowered.com/ISteamUserStats/GetPlayerAchievements/v1/"

        achievement_params = {
            "key": Actual_api_key,
            "steamid": Steam_id,
            "appid": game.get("appid"),
            "l": "english"
        }

        achievement_response = requests.get(achievement_url, params=achievement_params)

        print("CRACK:")
        Crack_achievement_data = achievement_response.json()
        Crack_achievements = Crack_achievement_data.get("playerstats", {}).get("achievements", [])

        Crack_unlocked = sum(a.get("achieved") == 1 for a in Crack_achievements)
        Crack_total = len(Crack_achievements)
        Crack_hours = (game.get("playtime_forever")) / 60
        print("Achievments = ",Crack_unlocked,"out of", Crack_total)

        Crack_completion = round(Crack_unlocked / Crack_total * 100)
        print(Crack_completion,"% Completion")
        
        print("Hours Played:", round(Crack_hours, 1), "hours" )
        print("")

    elif game.get("name") == "Schedule I":  
        appid = game.get("appid")

        achievement_url = "https://api.steampowered.com/ISteamUserStats/GetPlayerAchievements/v1/"

        achievement_params = {
            "key": Actual_api_key,
            "steamid": Steam_id,
            "appid": game.get("appid"),
            "l": "english"
        }

        SI_achievement_response = requests.get(achievement_url, params=achievement_params)

        print("Schedule I:")
        SI_achievement_data = SI_achievement_response.json()
        SI_achievements = SI_achievement_data.get("playerstats", {}).get("achievements", [])

        SI_unlocked = sum(a.get("achieved") == 1 for a in SI_achievements)
        SI_total = len(SI_achievements)
        SI_hours = (game.get("playtime_forever")) / 60
        print("Achievments = ",SI_unlocked,"out of", SI_total)

        SI_completion = round(SI_unlocked / SI_total * 100)
        print(SI_completion,"% Completion")
        
        print("Hours Played:", round(SI_hours, 1), "hours" )
        print("")