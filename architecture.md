# System Architecture: Sentinels of the Network

## High-Level Data Flow

```mermaid
graph TD
    subgraph Data Sources
        DS1[Zeek/Suricata Logs]
        DS2[NetFlow/IPFIX]
        DS3[WinEvent/Syslog]
        DS4[SWIFT Logs]
    end

    subgraph Ingestion Layer
        Kafka[(Apache Kafka)]
        DS1 -->|JSON| Kafka
        DS2 -->|Protobuf| Kafka
        DS3 -->|Beats/Logstash| Kafka
    end

    subgraph Analysis Pipeline [Apache Flink]
        A1[Packet Agent: DPI]
        A2[Flow Agent: ML Anomaly]
        A3[Behavior Agent: UEBA]
        
        A1 -->|Signal| CA[Correlation Agent]
        A2 -->|Signal| CA
        A3 -->|Signal| CA
    end

    Kafka --> A1
    Kafka --> A2
    Kafka --> A3

    subgraph Output & Action
        CA -->|Attack Narrative| SIEM[Elastic SIEM]
        CA -->|Trigger| RA[Response Agent]
        RA -->|ACL Block| FW[Firewall/Switch]
        RA -->|Ticket| Jira[Forensic Ticket]
    end
```

## Kafka Topic Schema

| Topic Name | Producer | Payload Type | Key Field |
|------------|----------|--------------|-----------|
| `network.packet.dpi` | Zeek | JSON (DPI) | `src_ip` |
| `network.flow.raw` | NetFlow Exporter | Avro (Flow) | `src_ip` |
| `endpoint.events.win` | Winlogbeat | JSON (Events) | `user.name` |
| `sentinel.alerts.internal` | Agents 1-3 | JSON (Alert) | `asset_id` |
| `sentinel.actions.response` | Correlation Agent | JSON (Action) | `incident_id` |

## ML Implementation: Isolation Forest
The Flow Agent uses an **Isolation Forest** (unsupervised) to detect outliers.
- **Contamination**: 0.01 (1% anomalous traffic).
- **Features**: 
    - `f1`: Ratio of outbound to inbound bytes.
    - `f2`: Count of unique destination ports in T-60s.
    - `f3`: Entropy of packet sizes (detects beaconing/exfiltration).
