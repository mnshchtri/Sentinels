import requests
import json
import datetime

class ResponseAgent:
    """
    Automated Response Agent: 
    Isolates endpoints, blocks IPs, and creates forensic tickets.
    """
    def __init__(self, firewall_api_url, auth_token):
        self.api_url = firewall_api_url
        self.headers = {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}

    def isolate_endpoint(self, ip_address, reason):
        """
        Simulates pushing a high-priority ACL to a FortiGate/Cisco switch.
        """
        print(f"[{datetime.datetime.now()}] ACTION: Isolating {ip_address}...")
        payload = {
            "source_ip": ip_address,
            "action": "DENY",
            "vlan": "QUARANTINE_999",
            "description": f"Sentinel Auto-Isolation: {reason}"
        }
        # In a real scenario: requests.post(f"{self.api_url}/v1/firewall/policy", json=payload, headers=self.headers)
        return True

    def notify_soc(self, incident_details):
        """
        Trigger PagerDuty or Slack notification.
        """
        print(f"[{datetime.datetime.now()}] NOTIFICATION: Alerting SOC Lead...")
        print(f"Incident Summary: {incident_details['narrative']}")

    def create_forensic_ticket(self, ip_address, signals):
        """
        Create a timestamped forensic ticket.
        """
        ticket_id = f"INC-{datetime.datetime.now().strftime('%Y%m%d%H%M')}"
        print(f"[{datetime.datetime.now()}] TICKET CREATED: {ticket_id}")
        with open(f"incident_{ticket_id}.json", "w") as f:
            json.dump({
                "ticket_id": ticket_id,
                "target": ip_address,
                "signals": signals,
                "status": "AUTO_ISOLATED"
            }, f, indent=4)

if __name__ == "__main__":
    # Demo Simulation for Response Agent
    ra = ResponseAgent("https://firewall.bank.local", "secure_token_123")
    ra.isolate_endpoint("10.0.92.1", "C2 Beaconing + Database Spike detected in SWIFT subnet.")
    ra.notify_soc({"narrative": "Critical Attack Correlation: WS-SWIFT-092 compromised."})
    ra.create_forensic_ticket("10.0.92.1", ["PACKET_JA3", "UEBA_DB_SPIKE"])
