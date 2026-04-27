# Project Updates: Sentinels of the Network

## Status: Initializing Architecture & Pipeline

### [2026-04-27] - Project Kickoff
- [x] Defined **Scenario: Operation Midnight Sentinel**.
- [x] Initialized project with **uv** (Python 3.11).
- [x] Implemented core ML & Response scripts.
- [ ] Finalize Flink Streaming Integration.
- [ ] Develop Flink Correlator.
- [ ] Integrate Isolation Forest for NetFlow Anomaly Detection.

### Key Milestones
1. **Data Ingestion**: Integrating Zeek/Suricata logs and NetFlow v9.
2. **ML Inference**: Real-time scoring using `scikit-learn` models serialized for Flink.
3. **Correlation Engine**: Complex Event Processing (CEP) for multi-signal logic.
4. **Auto-Response**: ACL integration for network isolation.

### Technology Stack Decisions
- **Broker**: Apache Kafka (Event Backbone).
- **Stream Processing**: Apache Flink (Stateful correlation).
- **ML Engine**: Python/Scikit-learn (Isolation Forest) for baseline deviations.
- **Forensics**: Elastic SIEM for long-term storage and visualization.
