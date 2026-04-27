from pyflink.common import WatermarkStrategy, Time
from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.window import SlidingEventTimeWindows

def correlation_logic(signals):
    """
    Fuse alerts from all three agents into a coherent attack narrative.
    Mapped to MITRE ATT&CK.
    """
    has_packet_alert = any(s['type'] == 'PACKET_JA3' for s in signals)
    has_behavior_alert = any(s['type'] == 'UEBA_DB_SPIKE' for s in signals)
    has_flow_alert = any(s['type'] == 'FLOW_ANOMALY' for s in signals)

    if has_packet_alert and has_behavior_alert:
        return {
            "severity": "CRITICAL",
            "narrative": "Correlation: C2 Beaconing (T1071.001) + Credential Abuse (T1078).",
            "mitre_mapping": ["T1071.001", "T1078", "T1021.002"],
            "action_required": True
        }
    return None

def main():
    env = StreamExecutionEnvironment.get_execution_environment()
    
    # Define source (Kafka Topic: sentinel.alerts.internal)
    # This is a conceptual representation of the Flink pipeline
    alert_stream = env.from_collection([
        {"type": "PACKET_JA3", "src_ip": "10.0.92.1", "timestamp": "2026-04-27 03:18:01"},
        {"type": "UEBA_DB_SPIKE", "src_ip": "10.0.92.1", "timestamp": "2026-04-27 03:18:45"},
        {"type": "FLOW_ANOMALY", "src_ip": "10.0.92.1", "timestamp": "2026-04-27 03:19:10"}
    ])

    # Sliding Window: 5 minutes, slide every 1 minute
    correlated_incidents = alert_stream \
        .key_by(lambda x: x['src_ip']) \
        .window(SlidingEventTimeWindows.of(Time.minutes(5), Time.minutes(1))) \
        .apply(lambda key, window, inputs: correlation_logic(list(inputs)))

    correlated_incidents.print()
    # env.execute("Sentinel-Correlation-Engine")

if __name__ == "__main__":
    main()
