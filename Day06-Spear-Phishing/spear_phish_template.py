
#function that generate phishing templates
def phishing_email_generator(target):
    return f"""

from : <itsupport@{target["company"].lower().replace(" ","")}.com>

to : {target["email"]}

subject: Action Required , your {target["company"]} account will be disabled

Dear {target["name"]},

We are contacting you regarding a recent security event
affecting some of our internal systems.

As part of a security review, we detected unusual activity
associated with your {target["company"]} account. To prevent
potential disruption to your access, we recommend that you
complete the required security verification as soon as possible.

Please complete the security verification within 24 hours:

[LINK]

If the verification is not completed within the specified
period, your account may be temporarily restricted while
the security review is completed.

regards,
IT security team

{target["company"]}
"""



#test target 1
Riya = {
    "name": "Riya Sharma", "email": "riya@company.com",
    "company": "Sqrock", "location": "Bangalore, India"
}

#test target 2
Omar = {
    "name": "Omar Ashraf", "email": "omarashrafabdelhamid@gmail.com",
    "company": "Cyber RST", "location": "Cairo, Egypt"
}

#test target 3
Linus = {
    "name": "Linus Torvalds", "email": "linustorvalds@linuxfoundation.com",
    "company": "Linux Foundation", "location": "Portland, OR"
}

if __name__ == "__main__":
    print(phishing_email_generator(Omar))
    print(phishing_email_generator(Linus))
    print(phishing_email_generator(Riya))