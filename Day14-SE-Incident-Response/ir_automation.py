import datetime
import json



def ir_response(incident):

    print("=== INCIDENT RESPONSE TRIGGERED ===")
    print(f"Time: {datetime.datetime.now()}")
    print(f"Type: {incident['type']}")
    print(f"Severity: {incident['severity']}")

    actions=[]

    if incident["severity"] in ("severity" , "HIGH"):
        actions+=[ "LOCK user account", "Revoke active sessions",
                    "Notify SOC team", "Preserve mail logs"]
    
    if incident['type'] == 'phishing':
        actions += ["Quarantine email", "Block sender domain",
                    "Scan attachments in sandbox"]
    
    print("\nActions Taken Regarding The incident:")
    for action in actions:
        print(f"[x] {action}")

    report = {
        "incident": incident,
        "actions": actions,
        "timestamp": str(datetime.datetime.now())
    }

    with open("ir_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\nIncident report saved to ir_report.json")

if __name__ == "__main__" :
    incident = {
        "type": "phishing",
        "severity": "HIGH"
    }
    ir_response(incident)
