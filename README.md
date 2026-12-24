# ros2-bag-analyzer

Lightweight telemetry and timing diagnostics tool for ROS 2 bag files (`.mcap` / `.db3`).

## Features (v0.1 - WIP)
- Synthetic timestamp generator with configurable frequency, noise, and packet drop injection.
- Pure-Python timing analysis: mean frequency (Hz), jitter (standard deviation in ms), max gap, and packet drop detection.

## Roadmap
- [x] Core timing & jitter metrics engine (Python)
- [ ] Real `.mcap` / `.db3` bag parsing via `rosbags`
- [ ] High-performance streaming parser in C++ (`mcap` library) + benchmark comparison
