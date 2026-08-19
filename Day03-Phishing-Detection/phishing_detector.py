import re
from urllib.parse import urlparse    #let us use urlparse to parse the URL and extract its components

#Some keywords that are often found in phishing emails or messages.
#These keywords can be used to identify potential phishing attempts.
#I added some other keywords based on a review of common phishing indicators.

KEYWORDS = [
    "account", "acount", "alert", "authenticate", "bank", "click", "confirm",
    "credit", "debit", "expire", "login", "password", "pay", "urgent", "scam",
    "purchase", "secure", "update", "verify", "wallet",
    "warning", "unusual", "activity", "suspended",
    "locked", "compromised", "identity", "paypal", "checkout"
]

#Some top-level domains (TLDs) that are often associated with phishing websites.
suspicious_tlds = [".tk", ".ml", ".ga", ".cf", ".gq"]

#function to calculate the phishing score of a given URL.
def phish_score(url):
    parsed = urlparse(url)
    score = 0

    # Check if the URL uses HTTPS.
    if not url.startswith("https"):
        score += 30

    # Check for the presence of keywords in the URL.
    for kw in KEYWORDS:
        if kw in url.lower():
            score += 10

    # Check if the URL contains an IP address instead of a domain name.
    if re.match(r"https?://\d+\.\d+\.\d+\.\d+", url):
        score += 25

    # Check if the URL has an excessive number of subdomains (more than 3).
    if parsed.netloc.count('.') >= 3:
        score += 40

    # Check if the URL ends with a suspicious top-level domain (TLD).
    if any(parsed.netloc.endswith(tld) for tld in suspicious_tlds):
        score += 40

    # Check if any word in the URL is longer than 7 characters.
    words = re.findall(r"[A-Za-z]+", url)
    sus_count = sum(len(word) >= 7 for word in words)

    if sus_count > 0:
        score += 20

    if sus_count > 1:
        score += 30

    # Check if the URL contains an "@" symbol.
    if "@" in url:
        score += 50

    return min(score, 100)


# Example usage of the phish_score function with a list of URLs.
# All urls are from the internet and are used for testing purposes only.
urls = [
    "https://ok11static.discord.onboardpasskey.com/",
    "https://www.paypal.com.secure-login.com/",
    "http://www.example.com",
    "https://secure-login.com/verify-account",
    "http://phishing-site.com",
    "https://company-staging-limits.s3.us-east-005.backblazeb2.com/aumento.html",
    "https://seller-staging.luizalabs.workers.dev/",
    "https://www.bankofamerica.com.secure-login.com/",
    "https://www.amazon.com.account-update.com/",
    "https://www.google.com.secure-login.com/",
]

if __name__ == "__main__":
    for url in urls:
        score = phish_score(url)
        print(f"URL: {url} | Phishing Score: {score}")


#| Factor               |  Points | Why it matters                                                                                                                |
#| -------------------- | ------: | ----------------------------------------------------------------------------------------------------------------------------- |
#| No HTTPS             |     +30 | Unencrypted HTTP can be a suspicious characteristic, although legitimate HTTP sites also exist.                               |
#| Suspicious keyword   |     +15 | Terms such as `login`, `verify`, `secure`, and `account` can appear in phishing URLs designed to imitate legitimate services. |
#| IP address           |     +25 | Using an IP address instead of a recognizable domain can be a suspicious URL characteristic.                                  |
#| Excessive subdomains |     +40 | Multiple subdomains can make a URL visually confusing and may be used to disguise the actual registered domain.               |
#| Suspicious TLD       |     +40 | Some TLDs have historically appeared frequently in malicious or abusive registrations; this is only an indicator, not proof.  |
#| Long URL word        | +20/+30 | Unusually long URL components can make links harder to recognize and may contribute to suspicion.                             |
#| `@` symbol           |     +50 | The `@` character can be abused in URLs to make the displayed portion misleading about the actual hostname.                   |


