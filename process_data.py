import os
import requests
import json
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("VALAPI_KEY")


def get_rr(user):
    region = "na"
    userPart = user.split("#")
    name = userPart[0]
    tag = userPart[1]    
    response = requests.get(
        f"https://api.henrikdev.xyz/valorant/v1/mmr-history/{region}/{name}/{tag}",
        headers={"Authorization": API_KEY, "Accept": "*/*"},
    )
    data = response.json()
    # Save to data.json
    with open("data2.json", "w") as f:
        json.dump(data, f, indent=4)

    return data

def get_rank(user):

    data = get_rr(user)
    
    latest_game = data["data"][0]
    number = str(latest_game["ranking_in_tier"])  
    rank = latest_game["currenttierpatched"]
    return rank, number

def get_match_history(user, limit=10):
    region = "na"
    userPart = user.split("#")
    name = userPart[0]
    tag = userPart[1]

    response = requests.get(
    url = f"https://api.henrikdev.xyz/valorant/v3/matches/{region}/{name}/{tag}?mode=competitive&size=20"
,
    headers={
        "Authorization": API_KEY,
        "Accept": "*/*"
    }
        )
    data = response.json()

    player_stats=[]
    data = response.json()
    for game in data["data"]:  
        for player in game["players"]["all_players"]:
            if player["name"] == name:
                player_stats.append(player["stats"])
    process_stats(player_stats)
    processed_data=[]
    return processed_data

def process_stats(player_stats):
    kds = []
    kdas = []
    HSpercs = []

    for stats in player_stats:
        kills = stats["kills"]
        deaths = stats["deaths"]
        assists = stats["assists"]

        hs = stats["headshots"]
        bs = stats["bodyshots"]
        ls = stats["legshots"]

        kd = kills / deaths if deaths else kills
        kds.append(kd)

        kda = (kills + assists) / deaths if deaths else (kills + assists)
        kdas.append(kda)

        total_shots = bs + ls + hs
        hs_perc = hs / total_shots if total_shots else hs
        HSpercs.append(hs_perc)

    overall_kd = sum(kds) / len(kds) if kds else 0
    overall_kda = sum(kdas) / len(kdas) if kdas else 0
    overall_hs = sum(HSpercs) / len(HSpercs) if HSpercs else 0

    print("KD per match:", kds)
    print("KDA per match:", kdas)
    print("Headshot % per match:", HSpercs)
    print("Overall KD:", overall_kd)
    print("Overall KDA:", overall_kda)
    print("Overall Headshot %:", overall_hs)

    






get_match_history("angel#lolz")
