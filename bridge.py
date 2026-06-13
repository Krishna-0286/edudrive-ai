import requests


# 1. Setup our security keys
# Make sure to paste your actual keys inside the quotation marks!
API_KEY = "YOUR_API_KEY_HERE".strip()
DATASET_ID = "64137a00-fcdd-471b-b21a-4feecc69abc5".strip()

# 2. Setup server address
BASE_URL = "http://localhost:5001/v1"

# 3. Define the exact door we want to knock on (Notice the UNDERSCORES!)
url = f"{BASE_URL}/datasets/{DATASET_ID}/document/create_by_text"

# 4. Create the passport/headers to prove we are allowed in
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 5. The data we want to send to our Knowledge Base
payload = {
    "name": "Automated_Test_Doc",
    "text": "This document was created automatically by the Python Bridge script running locally.",
    "indexing_technique": "high_quality",
    "process_rule": {
        "mode": "automatic"
    }
}

print(f"Connecting to Dify AI engine at: {url}")

# 6. Send the message over the local network
try:
    response = requests.post(url, headers=headers, json=payload)
    
    # 7. Check if the server accepted it
    if response.status_code == 200 or response.status_code == 201:
        print("✅ SUCCESS! The Python Bridge successfully connected to Dify.")
        print("Server Response:", response.json())
    else:
        print(f"❌ Failed to connect. Status Code: {response.status_code}")
        print("Error Details:", response.text)

except Exception as e:
    print("❌ Critical Error: Could not reach the server at all.")
    print("Reason:", str(e))