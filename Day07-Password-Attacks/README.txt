DAY 7 - PASSWORD ATTACKS LAB DEMO

Objective:
Demonstrate a brute-force login simulation against a local
Flask test server and demonstrate the effectiveness of a
rate limiter.

FILES:
- server.py
  Local Flask login server with rate limiting.

- brute_force_simulator.py
  Sends password attempts to the local training server.

DEMO STEPS:

1. Open Terminal 1 and run:
   python server.py

2. Keep the Flask server running.

3. Open Terminal 2 and run:
   python brute_force_simulator.py

4. First demonstration:
   Use a test password list containing the correct training
   password before the rate limit is reached.

   Expected result:
   Password found: training123

5. Restart the Flask server to reset the attempt counter.

6. Second demonstration:
   Use a password list containing more than three incorrect
   passwords.

   Expected result:
   Rate limit triggered. Further attempts are blocked.

DEFENSIVE MECHANISM:

The Flask server tracks failed login attempts and blocks
further attempts after three failures by returning HTTP 429
(Too Many Requests).

NOTE:
This demonstration runs exclusively against the local Flask
lab server at 127.0.0.1 and is intended for cybersecurity
training purposes.