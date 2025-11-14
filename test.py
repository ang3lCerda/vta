import requests
import json


API_KEY = "HDEV-940068e2-40fd-4bdb-b130-8f8c16b6b304"
region = "na"
name = "angel"
tag = "lolz"

response = requests.get(
    f"https://api.henrikdev.xyz/valorant/v3/matches/{region}/{name}/{tag}?size=10",
    headers={
        "Authorization": API_KEY,
        "Accept": "*/*"
    }
)

data = response.json()

# Save to data.json
with open("data2.json", "w") as f:
    json.dump(data, f, indent=4)

print("Saved response to data.json")
