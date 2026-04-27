# Sentinels of the Network - IDS Project

## Setup with `uv`

This project is managed using [uv](https://github.com/astral-sh/uv), an extremely fast Python package manager.

### Prerequisites
- Install `uv`: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Python 3.11 (Required for Apache Flink compatibility)

### Quick Start
1. **Initialize & Sync**:
   ```bash
   uv sync
   ```
2. **Run Attack Simulation**:
   ```bash
   uv run data_simulations/attack_demo.py
   ```
3. **Run ML Anomaly Detector**:
   ```bash
   uv run ml_engine/flow_anomaly_detector.py
   ```

### Project Structure
- `ml_engine/`: Isolation Forest ML models.
- `flink_pipeline/`: Real-time correlation logic.
- `response_scripts/`: Automated network isolation scripts.
- `data_simulations/`: Attack scenarios and demos.

### Note on Apache Flink
The `apache-flink` package has complex build dependencies. The project environment is pre-configured with core ML and response libraries.
