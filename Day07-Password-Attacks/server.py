#create local server to test bruteforce attacks
from flask import Flask, request

app = Flask(__name__)

attempts = {}

# Local training login endpoint
@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username")
    password = request.form.get("password")

    # Initialize the counter for the user if not already present
    if username not in attempts:
        attempts[username] = 0
    
    # Check if the user has exceeded the maximum number of login attempts
    if attempts[username] >= 3:
        return "You have exceeded the maximum number of login attempts.", 429

    # Check if the provided credentials are correct
    if username == "admin" and password == "training123":
        return "Login successful"
    
    #increment the attempts
    attempts[username] += 1

    return "Invalid credentials.", 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)