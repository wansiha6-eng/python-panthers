import json

team = {
    "name": "Lahore Lions",
    "owner": "Wanisha",
    "player_ids": [101, 102, 103]
}

text = json.dumps(team, indent=2)
print(text)

team_back = json.loads(text)
print(len(team_back["player_ids"]))



