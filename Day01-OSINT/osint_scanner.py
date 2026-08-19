import whois                #retrieve domain information
import socket               #perform DNS lookups
import requests             #create HTTP requests

#function to perform OSINT scan on a domain
def osint_scan(domain):

    #perform whois lookup
    try:
        whois_info = whois.whois(domain)
        print("WHOIS Information:")
        print(f"Domain: {whois_info.domain_name}")
        print(f"Registrar: {whois_info.registrar}")
    except Exception as e:
        print(f"Error retrieving WHOIS information: {e}")

    #perform DNS lookup
    try:
        ip = socket.gethostbyname(domain)
        print(f"IP Address: {ip}")
    except Exception as e:
        print(f"Error retrieving DNS information: {e}")

    # Perform IP geolocation lookup
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        response.raise_for_status()
        geo_info = response.json()
        print("\nIP Geolocation:")
        print(f"City: {geo_info.get('city')}")
        print(f"Country: {geo_info.get('country')}")
    except Exception as e:
        print(f"Error retrieving geolocation information: {e}")



#testing the function
if __name__ == "__main__" :
    osint_scan("google.com")

