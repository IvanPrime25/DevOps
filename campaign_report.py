#!/usr/bin/env python3
"""Campaign report script: reads CSV and reports hours with high abandon rate
or outlier average talk time."""

import csv
import statistics
import sys


def main():
    csv_path = "case4_outbound_campaign_hourly.csv"

    # Read the CSV
    hours_data = {}
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            hour = row["hour"]
            abandon_rate = float(row["abandon_rate_pct"])
            avg_talk_time = float(row["avg_talk_time_sec"])
            hours_data[hour] = {
                "abandon_rate_pct": abandon_rate,
                "avg_talk_time_sec": avg_talk_time,
            }

    # 1. Hours where abandon_rate_pct > 3
    high_abandon = [
        hour for hour, data in hours_data.items()
        if data["abandon_rate_pct"] > 3
    ]
    print("\n=== Hours with abandon_rate_pct > 3 ===")
    for hour in sorted(high_abandon, key=lambda h: int(h.split(":")[0])):
        print(f"{hour}: abandon_rate_pct = {hours_data[hour]['abandon_rate_pct']}%")

    # 2. Hours where avg_talk_time_sec deviates from median by more than 40%
    all_talk_times = [data["avg_talk_time_sec"] for data in hours_data.values()]
    median_talk_time = statistics.median(all_talk_times)
    threshold_low = median_talk_time * 0.6  # more than 40% below median
    threshold_high = median_talk_time * 1.4  # more than 40% above median

    outlier_hours = []
    for hour, data in hours_data.items():
        talk_time = data["avg_talk_time_sec"]
        if talk_time < threshold_low or talk_time > threshold_high:
            outlier_hours.append(hour)

    print("\n=== Hours with avg_talk_time_sec deviating from median by >40% ===")
    print(f"Median avg_talk_time_sec across all hours: {median_talk_time:.2f} sec")
    print(f"Threshold range: [{threshold_low:.2f}, {threshold_high:.2f}] sec")
    for hour in sorted(outlier_hours, key=lambda h: int(h.split(":")[0])):
        talk_time = hours_data[hour]["avg_talk_time_sec"]
        deviation = abs(talk_time - median_talk_time) / median_talk_time * 100
        print(f"{hour}: avg_talk_time_sec = {talk_time} (deviation from median: {deviation:.1f}%)")


if __name__ == "__main__":
    main()