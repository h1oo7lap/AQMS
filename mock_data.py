"""
mock_data.py - Sinh du lieu chat luong khong khi gia lap theo thoi gian thuc.
Du lieu duoc ghi vao file 'sensor_data.json' moi giay.
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import json
import time
import random
import math
import os

OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "sensor_data.json")


def generate_value(base: float, noise: float, t: float, period: float = 60.0) -> float:
    """Giả lập giá trị cảm biến với dao động sin + nhiễu ngẫu nhiên."""
    sinusoidal = base + (base * 0.3) * math.sin(2 * math.pi * t / period)
    noisy = sinusoidal + random.uniform(-noise, noise)
    return max(0.0, round(noisy, 2))


def main():
    print(f"[MockData] Writing data to: {OUTPUT_FILE}")
    start = time.time()
    try:
        while True:
            t = time.time() - start
            data = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "PM2_5": generate_value(35.0, 8.0, t, 90),    # µg/m³
                "PM10":  generate_value(70.0, 15.0, t, 120),   # µg/m³
                "SO2":   generate_value(50.0, 12.0, t, 75),    # ppb
                "NO2":   generate_value(60.0, 10.0, t, 100),   # ppb
                "CO":    generate_value(3000.0, 800.0, t, 150) # ppb
            }
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"[{data['timestamp']}] PM2.5={data['PM2_5']} PM10={data['PM10']} "
                  f"SO2={data['SO2']} NO2={data['NO2']} CO={data['CO']}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[MockData] Stopped.")


if __name__ == "__main__":
    main()
