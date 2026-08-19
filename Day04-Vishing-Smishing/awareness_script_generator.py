# Day 4 - Vishing & Smishing Simulation Scripts

# Function to generate an awareness-training social engineering script
def generate_vishing_script(target_company, attacker_role, pretext):

    script = f"""
============================================================
        SOCIAL ENGINEERING AWARENESS TRAINING
============================================================

Target Organization : {target_company}
Simulated Caller    : {attacker_role}
Pretext             : {pretext}

[OPENING]

This is a simulated social-engineering scenario created
for cybersecurity awareness training.

[SCENARIO]

The simulated caller claims to be the {attacker_role}
from {target_company}.

The caller uses the following pretext:

"{pretext}"

[PSYCHOLOGICAL TRIGGERS]

1. Authority
   The caller presents themselves as someone with an
   official role in the organization.

2. Fear
   The scenario suggests that the recipient may face a
   security or account-related problem.

3. Scarcity / Urgency
   The scenario creates pressure to respond quickly
   instead of giving the recipient time to verify
   the request independently.

[RED FLAGS]

- Unexpected contact from someone claiming to represent
  an organization.
- Pressure to act immediately.
- Requests for passwords, OTPs, authentication codes,
  or other sensitive information.
- Claims of authority that cannot be independently verified.
- Suspicious or unusual requests.

[SAFE RESPONSE]

- Do not provide passwords, OTPs, or authentication codes.
- Do not follow unexpected instructions from the caller.
- End the interaction if the request appears suspicious.
- Verify the request using an official communication channel.
- Report suspicious social-engineering attempts according
  to the organization's security procedures.

============================================================
"""

    return script


# Generate the three scenarios required for the task
training_scenarios = [
    {
        "target_company": "Example IT Department",
        "attacker_role": "IT Support",
        "pretext": "Simulated password-reset request"
    },
    {
        "target_company": "Example Bank",
        "attacker_role": "Bank Security Team",
        "pretext": "Simulated suspicious-account alert"
    },
    {
        "target_company": "Example Government Department",
        "attacker_role": "Government Service Representative",
        "pretext": "Simulated account-verification request"
    }
]


# Display the three awareness-training scenarios
for scenario in training_scenarios:
    print(
        generate_vishing_script(
            scenario["target_company"],
            scenario["attacker_role"],
            scenario["pretext"]
        )
    )


# Interactive generator
print("\n")
print("============================================================")
print("       CUSTOM AWARENESS SCRIPT GENERATOR")
print("============================================================")

target_company = input("Enter target organization: ").strip()
attacker_role = input("Enter simulated caller role: ").strip()
pretext = input("Enter training pretext: ").strip()

print(
    generate_vishing_script(
        target_company,
        attacker_role,
        pretext
    )
)