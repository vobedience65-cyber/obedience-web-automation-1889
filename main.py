import requests
import json

# Target: Replace with the actual endpoint found in DevTools
TARGET_URL = "https://api.example.com/submit"

# Essential headers to avoid 403 Forbidden
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# The payload you captured from the Network tab
PAYLOAD = {
    "username": "automation_bot",
    "command": "sync",
    "timestamp": "123456789"
}

def run_automation():
    try:
        with requests.Session() as session:
            # Perform the POST request
            response = session.post(TARGET_URL, json=PAYLOAD, headers=HEADERS, timeout=10)
            
            # Check if the request was successful
            response.raise_for_status()
            print("Automation Successful!")
            print("Response:", response.json())
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    run_automation()