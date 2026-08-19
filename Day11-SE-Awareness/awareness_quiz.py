import json


QUESTIONS = [
    {
        "q": "You receive a message claiming your account will be deleted unless you act immediately. What should you do?",
        "opts": {
            "A": "Click the provided link immediately",
            "B": "Verify the message through the official website or support channel",
            "C": "Send your account details to the sender"
        },
        "ans": "B",
        "exp": "Urgency and threats are common phishing tactics. Verify account-related messages through official channels."
    },

    {
        "q": "A coworker asks you to share your login password so they can access a system. What should you do?",
        "opts": {
            "A": "Share it because they are a coworker",
            "B": "Send it through a private message",
            "C": "Do not share your password and direct them to the proper access process"
        },
        "ans": "C",
        "exp": "Passwords should never be shared. Access should be granted through approved account and permission procedures."
    },

    {
        "q": "You receive an unexpected email attachment from someone you do not know. What should you do?",
        "opts": {
            "A": "Open it to see what it contains",
            "B": "Download it and scan it later",
            "C": "Do not open it and report the suspicious email"
        },
        "ans": "C",
        "exp": "Unexpected attachments can contain malware. Suspicious files should not be opened and should be reported."
    },

    {
        "q": "A website asks you to enter your company credentials after you clicked a suspicious link. What should you do?",
        "opts": {
            "A": "Enter the credentials if the website looks professional",
            "B": "Close the page and access the service through its official website",
            "C": "Use a different password to test the website"
        },
        "ans": "B",
        "exp": "Attackers can create convincing fake login pages. Access important services directly through trusted official websites."
    },

    {
        "q": "You are working in a public place and need to access sensitive company information. What is the safest choice?",
        "opts": {
            "A": "Use an unsecured public Wi-Fi network",
            "B": "Use an approved secure connection such as a company VPN",
            "C": "Disable security features to improve connection speed"
        },
        "ans": "B",
        "exp": "Public networks can expose sensitive traffic. Use approved secure connections when accessing company resources."
    },

    {
        "q": "Someone calls claiming to be from IT and asks for your password to fix your account. What should you do?",
        "opts": {
            "A": "Give them the password if they know your name",
            "B": "Ask them to send a link to verify their identity",
            "C": "Refuse to provide the password and contact IT through an official channel"
        },
        "ans": "C",
        "exp": "Attackers can impersonate IT staff in social engineering attacks. Legitimate support should not require your password."
    },

    {
        "q": "You notice an unfamiliar login notification for your account. What should you do?",
        "opts": {
            "A": "Ignore it if your account still works",
            "B": "Report it and secure the account immediately",
            "C": "Reply to the notification asking who logged in"
        },
        "ans": "B",
        "exp": "An unfamiliar login may indicate compromised credentials. Report it and follow the organization's account-security procedures."
    },

    {
        "q": "You need to create a password for an important company account. Which is the best approach?",
        "opts": {
            "A": "Use your birthday because it is easy to remember",
            "B": "Use the same password as your other accounts",
            "C": "Use a long, unique password or an approved password manager"
        },
        "ans": "C",
        "exp": "Long and unique passwords reduce the impact of password guessing and credential reuse attacks."
    },

    {
        "q": "A colleague asks you to disable antivirus software because it is blocking a file they need. What should you do?",
        "opts": {
            "A": "Disable it temporarily",
            "B": "Download the file from another website",
            "C": "Keep the security software enabled and contact IT/security"
        },
        "ans": "C",
        "exp": "Security software should not be disabled to bypass warnings. IT/security should investigate blocked files."
    },

    {
        "q": "You accidentally clicked a suspicious link in an email. What should you do next?",
        "opts": {
            "A": "Ignore it as long as nothing happened",
            "B": "Report the incident immediately and follow the organization's security procedure",
            "C": "Delete the email and continue working"
        },
        "ans": "B",
        "exp": "Reporting suspicious activity quickly allows security teams to investigate and reduce potential damage."
    }
]

def run_quiz():

    score = 0

    for i, question in enumerate(QUESTIONS, start=1):

        print(f"\nQuestion {i}/{len(QUESTIONS)}")
        print(question["q"])

        # Display the answer choices
        for option, text in question["opts"].items():
            print(f"{option}. {text}")

        # Get the user's answer
        answer = input("Your answer (A/B/C): ").strip().upper()

        # Check the answer
        if answer == question["ans"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer: {question['ans']}")

        # Show the explanation
        print(f"Explanation: {question['exp']}")

    percentage = (score / len(QUESTIONS)) * 100

    # Display the final score
    print("\n=== QUIZ COMPLETE ===")
    print(f"Score: {score}/{len(QUESTIONS)}")

    print(f"Percentage: {(score / len(QUESTIONS)) * 100:.1f}%")

# Create the score report   
    report = {
        "total_questions": len(QUESTIONS),
        "correct_answers": score,
        "percentage": round(percentage, 1)
    }

    # Save the score report to a JSON file
    with open("quiz_score.json", "w") as f:
        json.dump(report, f, indent=4)
        print("Score report saved to quiz_score.json")
run_quiz()