#!/usr/bin/env python3
from collections import Counter
from math import log2

import pandas as pd


def analyze_min_entropy(readings):
    """Calculate the actual min-entropy."""
    # Find most common reading (worst-case entropy)
    counter = Counter(readings)
    most_common_value, most_common_count = counter.most_common(1)[0]

    # Calculate frequency and min-entropy
    frequency = most_common_count / len(readings)
    min_entropy = -log2(frequency)
    total_entropy = min_entropy * len(readings)

    return min_entropy, total_entropy


if __name__ == "__main__":
    df = pd.read_csv("airtemp.csv", parse_dates=["timestamp"], index_col="timestamp")

    data = []
    for col in df.columns:
        readings = ((df[col].dropna().values) * 10).astype(int)[:60]
        min_entropy, available = analyze_min_entropy(readings)
        data.append(
            {
                "station_id": col,
                "#readings": len(readings),
                "min_entropy": min_entropy,
                "available_entropy": available,
            }
        )

    print(pd.DataFrame(data).set_index("station_id"))
