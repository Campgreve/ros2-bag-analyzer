import random
import math
from pathlib import Path
from rosbags.highlevel import AnyReader
from rosbags.typesys import Stores, get_typestore
import argparse

def generate_mock_timestamps(num_messages, freq_hz):
    current_time = 0
    timestamps = []
    steps_ns = (10**9)//freq_hz
    for i in range(num_messages):
        timestamps.append(current_time + random.randint(-200_000, 200_000))
        current_time += steps_ns
        if i==250 or i ==700:
            current_time += steps_ns
    return timestamps

def analyze_timestamps(timestamps, expected_freq_hz=None):
    if len(timestamps) < 2:
        return None

    delta_ms = []

    for i in range(1, len(timestamps)):
        delta_ms.append((timestamps[i] - timestamps[i-1])/(10**6))

    mean_dt_ms = sum(delta_ms)/len(delta_ms)
    mean_hz = 1000.0/mean_dt_ms
    max_gap_ms = max(delta_ms)
    variance = sum((d - mean_dt_ms) ** 2 for d in delta_ms)/len(delta_ms)
    jitter_ms = math.sqrt(variance)

    if expected_freq_hz is not None:
        expected_dt_ms = 1000.0/expected_freq_hz
    else:
        sorted_deltas = sorted(delta_ms)
        expected_dt_ms = sorted_deltas[len(sorted_deltas)//2]
    dropped = 0

    for d in delta_ms:
        if d > 1.5 * expected_dt_ms:
            dropped += round(d / expected_dt_ms) - 1

    return {
        "mean_hz":mean_hz, 
        "jitter_ms":jitter_ms,
        "max_gap_ms":max_gap_ms,
        "dropped_messages":dropped
    }

def extract_topic_timestamps(bag_path):
    topic_timestamps = {}
    typestore = get_typestore(Stores.ROS2_HUMBLE)
    with AnyReader([Path(bag_path)], default_typestore=typestore) as reader:
        for connection, timestamp, _ in reader.messages():
            if connection.topic not in topic_timestamps:
                topic_timestamps[connection.topic] = []
            topic_timestamps[connection.topic].append(timestamp)
    return topic_timestamps

if __name__ == "__main__":
    # freq_hz = int(input("Inserisci la frequenza Hz: "))
    # timestamps = generate_mock_timestamps(1000, freq_hz)
    # results = analyze_timestamps(timestamps, freq_hz)
    # print(results)

    parser = argparse.ArgumentParser(description="Analyze ROS 2 bag topic frequencies, jitter, and packet drops.")
    parser.add_argument("bag_path", help="Path to the ROS 2 bag directory")
    args = parser.parse_args()


    topics = extract_topic_timestamps(args.bag_path)
    print(f"{'TOPIC':<35} | {'MSGS':>6} | {'FREQ':>9} | {'JITTER (ms)':>11} | {'MAX GAP (ms)':>12} | {'DROPS'}")
    print("-" * 95)
    for topic, ts in topics.items():
        stats = analyze_timestamps(ts)
        if stats is not None:
            print(f"{topic:<35} | {len(ts):>6} msg | {stats['mean_hz']:>6.1f} Hz | jitter: {stats['jitter_ms']:>6.2f} | max_gap: {stats['max_gap_ms']:>7.1f} | drops: {stats['dropped_messages']}")
