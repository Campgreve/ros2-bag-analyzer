# ros2-bag-analyzer

Lightweight telemetry and timing diagnostics tool for ROS 2 bag files (`.mcap` / `.db3`), built for fast post-run validation of sensor rates, jitter, and packet drops without payload deserialization.

## Features (v0.3)
- **Zero-Deserialization Parsing:** Reads `.mcap` and `.db3` recordings via `rosbags`, extracting message timestamps directly from bag metadata/headers.
- **Automatic Rate Estimation:** Infers nominal topic intervals ($\\Delta t$) using the median inter-arrival time, staying immune to isolated latency spikes.
- **Robust Aperiodic Detection:** Uses Median Absolute Deviation (MAD) to distinguish event-driven/bursty topics from periodic streams, preventing false packet-drop counts during single-node freezes.
- **CLI Diagnostics & Filtering:** Tabular terminal output with customizable sorting (`--sort-by topic|drops|jitter|gap|hz`) and event-topic filtering (`--hide-aperiodic`).
- **Synthetic Workload Generator:** Built-in mock timestamp generator with configurable frequency, Gaussian jitter, and packet drops for unit testing.

## Installation

```bash
git clone https://github.com/Campgreve/ros2-bag-analyzer.git
cd ros2-bag-analyzer
python3 -m venv .venv
source .venv/bin/activate
pip install rosbags
```

## Usage

Analyze a ROS 2 bag directory sorted by packet drops (default):

```bash
python src/analyzer.py /path/to/ros2_bag_folder
```

Sort by jitter and hide event-driven topics:

```bash
python src/analyzer.py /path/to/ros2_bag_folder --sort-by jitter --hide-aperiodic
```

### Example Output

```text
TOPIC                               |   MSGS |      FREQ | JITTER (ms) | MAX GAP (ms) | DROPS
--------------------------------------------------------------------------------------------------
/imu/data                           |  14200 msg |  198.4 Hz | jitter:   0.85 | max_gap:    15.2 | drops: 12
/camera/image_raw                   |   2150 msg |   30.0 Hz | jitter:   1.42 | max_gap:    66.8 | drops: 1
/lidar/points                       |    715 msg |   10.0 Hz | jitter:   1.10 | max_gap:   102.4 | drops: 0
/system/state_transition            |      4 msg |    0.1 Hz | jitter: 8420.50 | max_gap: 19400.0 | drops: N/A (event)
```

## Roadmap
- [x] Core timing, jitter, and packet-drop metrics engine (Python)
- [x] Real `.mcap` / `.db3` bag parsing via `rosbags`
- [x] MAD-based aperiodic filtering & CLI sorting flags
- [ ] Report export (`--json` / `--csv`) & automated `pytest` suite
- [ ] High-performance streaming parser in C++ (`mcap` library) + benchmark comparison
