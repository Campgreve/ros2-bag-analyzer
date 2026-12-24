# ros2-bag-analyzer

Lightweight telemetry and timing diagnostics tool for ROS 2 bag files (`.mcap` / `.db3`).

## Features (v0.2)
- Real ROS 2 bag parsing (`.mcap` / `.db3`) without payload deserialization via `rosbags`.
- Automatic nominal rate estimation (median $\Delta t$) per topic.
- CLI tabular diagnostics: message count, mean frequency (Hz), jitter (std dev in ms), max gap, and packet drop count.
- Synthetic timestamp generator for unit testing and edge-case validation.

## Usage
```bash
python src/analyzer.py path/to/ros2_bag_folder