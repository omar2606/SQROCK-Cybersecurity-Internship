import requests         #download webpage html
import re               #search the html for email addresses

#function to harvest emails from a webpage
def harvest_emails(url):
    try:
        response = requests.get(url) 
        response.raise_for_status()  # Raise an error for bad responses
        html_content = response.text

        # Regular expression pattern to match email addresses
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        found_emails = re.findall(email_pattern, html_content)

        # Remove duplicates by converting to a set and back to a list
        unique_emails = list(set(found_emails))
        return unique_emails

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return []


# https://www.site-example.com/links.html -->test website to harvest emails from

url = input("Enter the URL to scan: ").strip()
found = harvest_emails(url)

print(f"\nTarget URL: {url}")
print(f"Emails found: {len(found)}")

print("\nEmail Addresses:")
for email in found:
    print(f"- {email}")