import re
from collections import Counter

#samples of logs
LOG_SAMPLE = """
2024-01-15 02:34:12 FAILED_LOGIN user=admin ip=45.33.32.156
2024-01-15 02:34:14 FAILED_LOGIN user=admin ip=45.33.32.156
2024-01-15 02:34:16 SUCCESS_LOGIN user=admin ip=45.33.32.156
2024-01-15 08:00:01 SUCCESS_LOGIN user=riya ip=192.168.1.10
2024-01-15 02:35:00 EMAIL_RULE_CREATED user=admin rule=forward_all
2024-01-15 01:12:43 SUCCESS_LOGIN user=john ip=192.168.1.42
2024-01-15 02:27:08 SERVICE_STARTED service=WindowsUpdate user=SYSTEM
2024-01-15 02:41:55 FIREWALL_BLOCK ip=203.0.113.45 port=3389 protocol=TCP
2024-01-15 02:56:17 SOFTWARE_INSTALLED user=john software=ExampleApp version=2.4.1
2024-01-15 01:42:19 PASSWORD_CHANGED user=john target=john
2024-01-15 02:03:44 FAILED_LOGIN user=admin ip=45.33.32.156

"""

#function that analyse the logs
def analyze_logs(logs):
    
    #find fails in login that happend
    fails = re.findall(r'FAILED_LOGIN user=(\w+) ip=([\d.]+)',logs)

    #find the email rules created
    rules = re.findall(r'EMAIL_RULE_CREATED user=(\w+)', logs)

    # Count failed login attempts for each user
    fail_counts = Counter(user for user, _ in fails)

# Check for repeated failed logins
    for user, count in fail_counts.items():
        if count >= 3:

            # Get the IP address associated with the failed attempts
            ips = [ip for failed_user, ip in fails if failed_user == user]

            print(
                f"[ALERT] Brute force detected: "
                f"{user} ({count} failures) from IP {ips[0]}"
            )
    for user in rules:
        print(f"[ALERT] Suspicious email rule created by: {user}")

analyze_logs(LOG_SAMPLE)



