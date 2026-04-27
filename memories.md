# Project Memories & Technical Context

## Banking Environment Segments
- **SWIFT Network**: Highly restricted. Traffic should only flow between SWIFT gateways and specific local terminals. No direct internet access allowed.
- **ATM Switch**: Dedicated VLAN. Uses ISO 8583 protocol. High volume during morning/evening reconciliation.
- **Core Banking (Pumori/Pumori+)**: Central DB (SQL Server/Oracle). Privileged access is strictly controlled via Jump Servers.
- **NRB Regulatory Segment**: Reporting subnet. Periodic batch uploads are "Normal".

## Agent Specifications

### 1. Packet Agent (Zeek/Suricata)
- Focus: JA3/JA3S Fingerprinting.
- Alert: If JA3 `771,4866-4865-4867,43-10-51-13-11-23-45-51-43,29-23-24,0` (Cobalt Strike) is seen on non-standard ports.

### 2. Flow Agent (NetFlow ML)
- Algorithm: Isolation Forest.
- Features: `byte_count`, `packet_count`, `duration`, `src_port_count_1m`, `unique_dst_ips_5m`.
- Baseline: Weekday vs. Weekend patterns.

### 3. Behavior Agent (UEBA)
- Signals: Windows Event IDs (4624, 4672), Sysmon (Event ID 1, 3).
- Logic: Detect `svc-*` account usage from non-standard source IPs.

### 4. Correlation Agent (Flink)
- Window: 5-minute sliding window.
- Logic: `Alert_Packet(C2) + Alert_Behavior(DB_Abuse) -> HIGH_CRITICAL_INCIDENT`.

### 5. Response Agent (Automation)
- Integration: FortiOS API / Cisco ISE REST API.
- Action: "Quarantine" VLAN assignment.
