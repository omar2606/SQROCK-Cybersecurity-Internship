import json


# Load the honeypot log
with open("honeypot_log.json", "r") as f:
    logs = json.load(f)


print("=== HONEYPOT LOG ANALYSIS ===")

# Total number of captured visits
print(f"Total visits: {len(logs)}")


# Analyze each captured visit
for i, entry in enumerate(logs, start=1):

    print(f"\nVisit {i}")
    print(f"Time: {entry['Time']}")
    print(f"IP: {entry['IP']}")
    print(f"Path: {entry['path']}")
    print(f"User-Agent: {entry['agent']}")