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
    # $ python3 minentropy.py
    #             #readings  min_entropy  available_entropy
    # station_id
    # S109               60     0.383329          22.999718
    # S106               60     1.584963          95.097750
    # S117               60     0.074001           4.440035
    # S107               60     0.952694          57.161657
    # S104               60     0.099536           5.972140
    # S115               60     0.736966          44.217936
    # S102               60     0.697437          41.846234
    # S60                60     0.819428          49.165665
    # S50                60     1.099536          65.972140
    # S44                60     0.658963          39.537785
    # S43                60     0.952694          57.161657
    # S24                60     0.514573          30.874390
    # S111               60     0.906891          54.413436
