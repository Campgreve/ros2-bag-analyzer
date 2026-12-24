import random
import math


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

def analyze_timestamps(timestamps, expected_freq_hz):
    delta_ms = []
    for i in range(1, len(timestamps)):
        delta_ms.append((timestamps[i] - timestamps[i-1])/(10**6))
    mean_dt_ms = sum(delta_ms)/len(delta_ms)
    mean_hz = 1000.0/mean_dt_ms
    max_gap_ms = max(delta_ms)
    variance = sum((d - mean_dt_ms) ** 2 for d in delta_ms)/len(delta_ms)
    jitter_ms = math.sqrt(variance)
    expected_dt_ms = 1000.0/expected_freq_hz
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

if __name__ == "__main__":
    freq_hz = int(input("Inserisci la frequenza Hz: "))
    timestamps = generate_mock_timestamps(1000, freq_hz)
    results = analyze_timestamps(timestamps, freq_hz)
    print(results)