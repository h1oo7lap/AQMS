# -*- coding: utf-8 -*-
"""
read_sensor.py – Đọc dữ liệu từ Arduino qua Serial.
Ghi CSV + ghi sensor_data.json để giao diện tự cập nhật.
"""
import serial
import time
import csv
import json
import os
from datetime import datetime

# ==============================
# CONFIG
# ==============================
SERIAL_PORT = "COM3"
BAUD_RATE = 9600
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SENSOR_JSON = os.path.join(BASE_DIR, "sensor_data.json")


# ==============================
# AQI FORMULA
# ==============================
def calc_aqi(C, Clow, Chigh, Ilow, Ihigh):
    return (Ihigh - Ilow) / (Chigh - Clow) * (C - Clow) + Ilow


def aqi_pm25(c):
    if c <= 12:
        return calc_aqi(c, 0, 12, 0, 50)
    elif c <= 35.4:
        return calc_aqi(c, 12.1, 35.4, 51, 100)
    elif c <= 55.4:
        return calc_aqi(c, 35.5, 55.4, 101, 150)
    elif c <= 150.4:
        return calc_aqi(c, 55.5, 150.4, 151, 200)
    else:
        return 300


def aqi_pm10(c):
    if c <= 54:
        return calc_aqi(c, 0, 54, 0, 50)
    elif c <= 154:
        return calc_aqi(c, 55, 154, 51, 100)
    elif c <= 254:
        return calc_aqi(c, 155, 254, 101, 150)
    else:
        return 300


def aqi_co(c):
    if c <= 4.4:
        return calc_aqi(c, 0, 4.4, 0, 50)
    elif c <= 9.4:
        return calc_aqi(c, 4.5, 9.4, 51, 100)
    else:
        return 150


def aqi_no2(c):
    if c <= 53:
        return calc_aqi(c, 0, 53, 0, 50)
    elif c <= 100:
        return calc_aqi(c, 54, 100, 51, 100)
    elif c <= 360:
        return calc_aqi(c, 101, 360, 101, 150)
    elif c <= 649:
        return calc_aqi(c, 361, 649, 151, 200)
    elif c <= 1249:
        return calc_aqi(c, 650, 1249, 201, 300)
    else:
        return 300


def aqi_so2(c):
    if c <= 35:
        return calc_aqi(c, 0, 35, 0, 50)
    elif c <= 75:
        return calc_aqi(c, 36, 75, 51, 100)
    elif c <= 185:
        return calc_aqi(c, 76, 185, 101, 150)
    elif c <= 304:
        return calc_aqi(c, 186, 304, 151, 200)
    elif c <= 604:
        return calc_aqi(c, 305, 604, 201, 300)
    else:
        return 300


# ==============================
# PARSE DATA
# ==============================
def parse_line(line):
    try:
        parts = line.split(",")
        return {
            "PM2.5": float(parts[0]),
            "PM10": float(parts[1]),
            "NO2": float(parts[2]),
            "SO2": float(parts[3]),
            "CO": float(parts[4]),
        }
    except:
        return None


# ==============================
# MAIN
# ==============================
def read_arduino():
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)

    filename = f"air_aqi_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    print(f"💾 Lưu file: {filename}")
    print("📡 Đang chạy... (Ctrl + C để dừng)\n")

    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "Time",
                "AQI_PM2.5",
                "AQI_PM10",
                "AQI_CO",
                "AQI_NO2",
                "AQI_SO2",
                "AQI_Total",
            ]
        )

        try:
            while True:
                line = ser.readline().decode("utf-8").strip()
                if not line:
                    continue

                parsed = parse_line(line)
                if not parsed:
                    continue

                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                # ===== SCALE CHUẨN =====
                co_real = parsed["CO"]
                no2_real = parsed["NO2"] * 1000
                so2_real = parsed["SO2"] * 1000

                # ===== AQI =====
                aqi_pm25_val = round(aqi_pm25(parsed["PM2.5"]), 1)
                aqi_pm10_val = round(aqi_pm10(parsed["PM10"]), 1)
                aqi_co_val = round(aqi_co(co_real), 1)
                aqi_no2_val = round(aqi_no2(no2_real), 1)
                aqi_so2_val = round(aqi_so2(so2_real), 1)

                aqi_total = max(
                    aqi_pm25_val, aqi_pm10_val, aqi_co_val, aqi_no2_val, aqi_so2_val
                )

                writer.writerow(
                    [
                        now,
                        aqi_pm25_val,
                        aqi_pm10_val,
                        aqi_co_val,
                        aqi_no2_val,
                        aqi_so2_val,
                        aqi_total,
                    ]
                )
                f.flush()

                data = {
                    "time": now,
                    "aqi_pm25": aqi_pm25_val,
                    "aqi_pm10": aqi_pm10_val,
                    "aqi_co": aqi_co_val,
                    "aqi_no2": aqi_no2_val,
                    "aqi_so2": aqi_so2_val,
                    "aqi_total": int(aqi_total),
                }
                with open(SENSOR_JSON, "w", encoding="utf-8") as jf:
                    json.dump(data, jf, ensure_ascii=False)

                print(
                    f"{now} | "
                    f"PM2.5={aqi_pm25_val} PM10={aqi_pm10_val} "
                    f"CO={aqi_co_val} NO2={aqi_no2_val} SO2={aqi_so2_val} "
                    f"| AQI={int(aqi_total)}"
                )

        except KeyboardInterrupt:
            print("\n🛑 Đã dừng. File đã lưu.")

    ser.close()


# ==============================
# RUN
# ==============================
if __name__ == "__main__":
    read_arduino()
