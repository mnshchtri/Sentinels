import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

class FlowAnomalyDetector:
    """
    Flow Agent - Uses Isolation Forest to detect statistical deviations in 
    banking network traffic (NetFlow/IPFIX).
    """
    def __init__(self, contamination=0.01):
        self.model = IsolationForest(
            n_estimators=100,
            max_samples='auto',
            contamination=contamination,
            random_state=42
        )
        self.features = ['bytes_per_sec', 'packets_per_sec', 'unique_dst_ports', 'payload_entropy']

    def engineer_features(self, raw_flow_df):
        """
        Banking-specific feature engineering.
        High entropy in small packets often indicates C2/Encrypted beaconing.
        """
        df = raw_flow_df.copy()
        df['bytes_per_sec'] = df['total_bytes'] / df['duration'].replace(0, 1)
        df['packets_per_sec'] = df['total_packets'] / df['duration'].replace(0, 1)
        # Assuming unique_dst_ports and payload_entropy are pre-calculated by Zeek/NetFlow analyzer
        return df[self.features]

    def train(self, historical_data):
        """
        Train on 'Normal' baseline (e.g., 2 weeks of banking hours + weekend batch windows).
        """
        X = self.engineer_features(historical_data)
        self.model.fit(X)
        print("Model trained on baseline data.")

    def predict(self, live_flow_data):
        """
        Returns -1 for anomaly, 1 for normal.
        """
        X = self.engineer_features(live_flow_data)
        return self.model.predict(X)

    def save_model(self, path='flow_agent_model.pkl'):
        joblib.dump(self.model, path)

# Example Usage for the 3:18 AM Saturday baseline
if __name__ == "__main__":
    # Simulate normal weekend baseline data
    normal_data = pd.DataFrame({
        'total_bytes': np.random.normal(500, 50, 1000),
        'total_packets': np.random.normal(10, 2, 1000),
        'duration': [5] * 1000,
        'unique_dst_ports': [1] * 1000,
        'payload_entropy': np.random.normal(3.2, 0.1, 1000)
    })
    
    detector = FlowAnomalyDetector()
    detector.train(normal_data)
    
    # Simulate the Attack: Small regular packets, high entropy, multi-port scanning
    attack_data = pd.DataFrame({
        'total_bytes': [128], # Small C2 packets
        'total_packets': [1],
        'duration': [0.1],
        'unique_dst_ports': [20], # Lateral movement scan
        'payload_entropy': [7.8]   # Encrypted/Randomized payload
    })
    
    result = detector.predict(attack_data)
    if result[0] == -1:
        print("ALERT: Flow Anomaly Detected! Potential C2/Scanning behavior.")
    else:
        print("Traffic within normal parameters.")
