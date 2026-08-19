# Day 15 - Social Engineering Attack Chain Simulator
import sys

sys.path.append("../Day03-Phishing-Detection")
sys.path.append("../Day05-Target-Profile")
sys.path.append("../Day06-Spear-Phishing")
sys.path.append("../Day14-SE-Incident-Response")
sys.path.append("../Day01-OSINT")

from osint_scanner import osint_scan
from phishing_detector import phish_score
from github_profile import get_github_profile
from spear_phish_template import phishing_email_generator
from ir_automation import ir_response





#Modules we can do
MODULES = {
    "osint": "Run passive OSINT on a domain",
    "profile": "Build target profile from public data",
    "phish": "Score a URL for phishing indicators",
    "template": "Generate a security-awareness email template",
    "ir": "Trigger the incident response workflow" ,
    "all" : "Will perform all previous tasks "    # for demo purposes
}


def run_phish():

    url = input("\nEnter URL to analyze: ").strip()

    # Use the actual Day 3 phishing scoring function
    score = phish_score(url)

    print(f"\nURL: {url}")
    print(f"Phishing Score: {score}%")

def run_profile():

    username = input("\nEnter GitHub username: ").strip()

    profile = get_github_profile(username)

    if profile:
        print("\n=== TARGET PROFILE ===")
        print(f"Name: {profile['name']}")
        print(f"Company: {profile['company']}")
        print(f"Location: {profile['location']}")
        print(f"Followers: {profile['followers']}")
        print(f"Public repositories: {profile['public_repositories']}")
        print(f"Languages: {profile['languages']}")

def run_template():

    name = input("\nTarget name: ").strip()
    email = input("Target email: ").strip()
    company = input("Target company: ").strip()
    location = input("Target location: ").strip()

    target = {
        "name": name,
        "email": email,
        "company": company,
        "location": location
    }

    template = phishing_email_generator(target)

    print("\n=== SECURITY AWARENESS EMAIL TEMPLATE ===")
    print(template)

def run_ir():

    incident_type = input("\nIncident type: ").strip().lower()
    severity = input("Severity (HIGH/CRITICAL): ").strip().upper()

    incident = {
        "type": incident_type,
        "severity": severity
    }

    ir_response(incident)

def run_osint():
    domain = input("\nEnter practice domain: ").strip()

    print("\n=== OSINT SCAN ===")

    osint_scan(domain)

def menu():

    print("\n========== SE CHAIN SIMULATOR ==========")
    print("     SQROCK Cybersecurity Internship")
    print("========================================")

    for key, description in MODULES.items():
        print(f"{key:10} - {description}")

    choice = input("\nSelect module: ").strip().lower()

    if choice == "phish":
        run_phish()

    elif choice == "profile":
        run_profile()

    elif choice == "template":
        run_template()

    elif choice == "ir" :
        run_ir()

    elif choice == "osint" :
        run_osint()

    elif choice == "all" :
        run_osint()
        run_phish()
        run_profile()
        run_template()
        run_ir()

    elif choice in MODULES:
        print(f"\n[+] Launching: {choice}")
        print(f"[+] {MODULES[choice]}")

    else:
        print("[!] Invalid choice.")


if __name__ == "__main__":
    menu()