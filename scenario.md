# Scenario: Operation Midnight Sentinel

## Context
- **Timestamp**: Saturday, 03:18 AM
- **Location**: SWIFT Messaging Subnet, Primary Data Center
- **Asset**: `WS-SWIFT-092` (Internal Workstation)
- **Account**: `svc-db-admin` (Privileged Service Account)

## The Attack Sequence

### Phase 1: Command & Control (C2) Beaconing
- **Observation**: `WS-SWIFT-092` initiates outbound connections to `45.128.x.x` (East Europe).
- **Pattern**: Small (128-256 bytes), regular packets every 60 seconds (heartbeat).
- **Technique**: Encrypted TLS 1.3 traffic.
- **Signal**: Packet Agent detects JA3 fingerprint matching known Cobalt Strike profile despite encryption.

### Phase 2: Credential Abuse & Database Recon
- **Observation**: `svc-db-admin` logs in from `WS-SWIFT-092` (Anomaly: account usually logs in from JumpServer-01).
- **Activity**: 400 SQL queries targeting `Pumori_Core.dbo.Customer_PII` and `SWIFT_Transactions`.
- **Duration**: 120 seconds.
- **Signal**: Behavior Agent identifies "Impossible Travel" and "Volume Deviation" (UEBA).

### Phase 3: Lateral Movement Attempt
- **Observation**: Workstation attempts to scan ATM Switch segment (`10.50.20.0/24`) on port 445 (SMB).
- **Signal**: Flow Agent detects spike in unique destination ports and internal-to-internal flow volume.

## Mission Objective
The **Sentinels of the Network** must:
1. Correlate the C2 beacon with the DB spike.
2. Verify the MITRE ATT&CK mapping (T1071.001, T1078, T1021.002).
3. Trigger the Response Agent to:
   - Isolate `WS-SWIFT-092` via Cisco ISE / FortiGate ACL.
   - Revoke `svc-db-admin` session.
   - Alert the on-call SOC Lead via PagerDuty.
