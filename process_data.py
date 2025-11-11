import os
import requests
import json
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("VALAPI_KEY")


def get_data(user):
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
    data = get_data(user)
    
    latest_game = data["data"][0]
    number = str(latest_game["currenttier"])  # ensure it's a string for concatenation
    rank = latest_game["currenttierpatched"]
    return rank, number

