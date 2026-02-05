import requests
import random
import time
import sys

# Configuration
API_URL = "http://127.0.0.1:5000/api/logs"
DELAY_SECONDS = 3  # Time between logs

# Mock Nodes
NODES = [
    "Router-Main-HQ", "Router-Backup", "Switch-Core", "Switch-Access-A", 
    "Sensor-Moisture-01", "Sensor-Temp-01", "Server-DB-Primary", 
    "Firewall-Edge", "Wireless-AP-North", "Wireless-AP-South"
]

# Event Definitions
EVENTS = [
    {"msg": "Connection established", "level": "INFO", "weight": 50},
    {"msg": "Keep-alive signal received", "level": "INFO", "weight": 30},
    {"msg": "High latency detected (>150ms)", "level": "WARNING", "weight": 10},
    {"msg": "Packet loss detected (5%)", "level": "WARNING", "weight": 5},
    {"msg": "Port link down", "level": "ERROR", "weight": 3},
    {"msg": "Unauthorized access attempt blocked", "level": "ERROR", "weight": 1},
    {"msg": "Power failure detected", "level": "CRITICAL", "weight": 1}
]

def get_random_event():
    """Selects an event based on weights."""
    event = random.choices(EVENTS, weights=[e['weight'] for e in EVENTS], k=1)[0]
    return event

def simulate():
    print(f"Starting Network Simulator...")
    print(f"Targeting: {API_URL}")
    print("Press CTRL+C to stop.\n")

    try:
        while True:
            # Pick a random node and event
            node = random.choice(NODES)
            event = get_random_event()
            
            # Construct payload
            payload = {
                "source": node,
                "message": event['msg'],
                "level": event['level']
            }
            
            # Send to API
            try:
                response = requests.post(API_URL, json=payload)
                if response.status_code == 201:
                    print(f"[{event['level']}] Sent log from {node}: {event['msg']}")
                else:
                    print(f"Error sending log: {response.status_code}")
            except requests.exceptions.ConnectionError:
                print("Error: Could not connect to server. Is app.py running?")
            
            time.sleep(DELAY_SECONDS)

    except KeyboardInterrupt:
        print("\nSimulation stopped.")
        sys.exit(0)

if __name__ == "__main__":
    simulate()
