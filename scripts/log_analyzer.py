import json

with open("logs/sample-cowrie.json") as f:
    data = json.load(f)

print("Event Type:", data["eventid"])
print("Username Attempted:", data["username"])
print("Time:", data["timestamp"])


