import hashlib
import time
import requests

# CONFIGURATION
LOG_FILE_PATH = "system_logs.txt"  # The file we are watching
API_URL = "http://127.0.0.1:8000/submit-log" # Your FastAPI address
SERVER_ID = "Dhana-Forensics-Node-01"

def generate_hash(file_path):
    """Creates a SHA-256 fingerprint of the file."""
    try:
        with open(file_path, "rb") as f:
            bytes = f.read()
            return hashlib.sha256(bytes).hexdigest()
    except FileNotFoundError:
        return None

def monitor_logs():
    print(f"Agent started. Monitoring {LOG_FILE_PATH}...")
    last_hash = None

    while True:
        current_hash = generate_hash(LOG_FILE_PATH)
        
        # If the file exists and the content has changed
        if current_hash and current_hash != last_hash:
            print(f"Change detected! Sending new hash to blockchain: {current_hash}")
            
            # ADDED "metadata" BELOW TO FIX THE 422 ERROR
            data = {
                "server_id": SERVER_ID, 
                "log_hash": current_hash,
                "metadata": "Manual log update" 
            }
            
            try:
                response = requests.post(API_URL, json=data)
                if response.status_code == 200:
                    print(f"Blockchain Update Successful: {response.json()['transaction_id']}")
                else:
                    # This will help you see details if it fails again
                    print(f"Failed with status {response.status_code}: {response.text}")
                
                last_hash = current_hash
            except Exception as e:
                print(f"Error connecting to backend: {e}")
        
        time.sleep(5)  # Check for changes every 5 seconds

if __name__ == "__main__":
    monitor_logs()