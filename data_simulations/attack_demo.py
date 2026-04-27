import time
import sys

def print_banner(text):
    print("\n" + "="*60)
    print(f" {text}")
    print("="*60)

def simulate_attack():
    print_banner("SENTINELS OF THE NETWORK: 3:18 AM SIMULATION")
    
    print("[03:18:00] Initializing Monitoring Agents...")
    time.sleep(1)
    print("[03:18:01] Packet Agent: Monitoring SWIFT Segment TLS Traffic...")
    
    # Phase 1
    print("\n[PHASE 1: C2 DETECTION]")
    print(">>> [03:18:05] Outbound connection detected: WS-SWIFT-092 -> 45.128.x.x")
    time.sleep(1)
    print(">>> [03:18:10] Packet Agent: JA3 Fingerprint Analysis...")
    print(">>> [03:18:12] ALERT: JA3 match found: Cobalt Strike Beacon (T1071.001)")
    
    # Phase 2
    print("\n[PHASE 2: BEHAVIORAL DEVIATION]")
    print(">>> [03:18:30] Behavior Agent: svc-db-admin login detected on WS-SWIFT-092")
    time.sleep(1)
    print(">>> [03:18:45] Behavior Agent: 400 SQL queries in <60s detected.")
    print(">>> [03:18:46] ALERT: Database Spike / Potential Data Exfiltration (T1078)")
    
    # Correlation
    print("\n[PHASE 3: MULTI-SIGNAL CORRELATION]")
    print(">>> [03:18:50] Correlation Agent: Fusing Signal[Packet] + Signal[Behavior]...")
    time.sleep(1)
    print(">>> [03:18:55] CORRELATION MATCH: HIGH_CRITICAL Incident Identified.")
    print(">>> Attack Narrative: Compromised Admin Credential used for DB theft via C2 Tunnel.")
    
    # Response
    print("\n[PHASE 4: AUTOMATED RESPONSE]")
    print(">>> [03:19:00] Response Agent: Triggering Network Isolation...")
    time.sleep(1)
    print(">>> [03:19:05] SUCCESS: WS-SWIFT-092 moved to Quarantine VLAN.")
    print(">>> [03:19:06] SUCCESS: PagerDuty alert sent to SOC Team.")
    print(">>> [03:19:10] SUCCESS: Forensic Ticket INC-202604270318 created.")
    
    print_banner("SIMULATION COMPLETE: INCIDENT MITIGATED IN <70 SECONDS")

if __name__ == "__main__":
    simulate_attack()
