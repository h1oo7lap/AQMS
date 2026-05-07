# -*- coding: utf-8 -*-
"""
sensor_service.py – Dịch vụ chạy nền đọc dữ liệu từ Arduino.
"""

import serial
import time
import csv
import json
import os
import threading
from datetime import datetime

from backend.config import SERIAL_PORT, BAUD_RATE, SENSOR_DATA_JSON, DATA_DIR
from backend.aqi_calculator import aqi_pm25, aqi_pm10, aqi_co, aqi_no2, aqi_so2


class SensorService(threading.Thread):
    def __init__(self):
        super().__init__()
        self.daemon = True  # Tự động dừng khi app chính đóng
        self.running = False
        # Không còn khởi tạo _filename ở đây vì sẽ thay đổi theo ngày

    def parse_line(self, line):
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

    def run(self):
        self.running = True
        print(f"[SensorService] Dang mo cong {SERIAL_PORT}...")

        ser = None
        f = None
        writer = None
        last_date = None

        try:
            ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
            time.sleep(2)

            while self.running:
                line = ser.readline().decode("utf-8").strip()
                if not line:
                    continue

                # Kiểm tra đổi ngày để tạo file mới
                now_dt = datetime.now()
                curr_date = now_dt.strftime("%Y%m%d")

                if curr_date != last_date:
                    if f:
                        f.close()
                    last_date = curr_date
                    filename = os.path.join(DATA_DIR, f"air_aqi_{curr_date}.csv")
                    file_exists = os.path.exists(filename)

                    f = open(filename, mode="a", newline="", encoding="utf-8")
                    writer = csv.writer(f)

                    # Nếu file mới hoặc rỗng, ghi tiêu đề
                    if not file_exists or os.path.getsize(filename) == 0:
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
                        f.flush()

                parsed = self.parse_line(line)
                if not parsed:
                    continue

                now_str = now_dt.strftime("%Y-%m-%d %H:%M:%S")

                # Quy đổi giá trị thực
                co_real = parsed["CO"]
                no2_real = parsed["NO2"] * 1000
                so2_real = parsed["SO2"] * 1000

                # Tính AQI
                aqi_pm25_val = round(aqi_pm25(parsed["PM2.5"]), 1)
                aqi_pm10_val = round(aqi_pm10(parsed["PM10"]), 1)
                aqi_co_val = round(aqi_co(co_real), 1)
                aqi_no2_val = round(aqi_no2(no2_real), 1)
                aqi_so2_val = round(aqi_so2(so2_real), 1)

                aqi_total = max(
                    aqi_pm25_val, aqi_pm10_val, aqi_co_val, aqi_no2_val, aqi_so2_val
                )

                # Ghi CSV
                if writer:
                    writer.writerow(
                        [
                            now_str,
                            aqi_pm25_val,
                            aqi_pm10_val,
                            aqi_co_val,
                            aqi_no2_val,
                            aqi_so2_val,
                            aqi_total,
                        ]
                    )
                    f.flush()

                # Cập nhật JSON để UI đọc
                data = {
                    "time": now_str,
                    "aqi_pm25": aqi_pm25_val,
                    "aqi_pm10": aqi_pm10_val,
                    "aqi_co": aqi_co_val,
                    "aqi_no2": aqi_no2_val,
                    "aqi_so2": aqi_so2_val,
                    "aqi_total": int(aqi_total),
                }
                with open(SENSOR_DATA_JSON, "w", encoding="utf-8") as jf:
                    json.dump(data, jf, ensure_ascii=False)

        except Exception as e:
            print(f"[SensorService] Loi: {e}")
        finally:
            self.running = False
            if f:
                f.close()
            if ser:
                ser.close()

    def stop(self):
        self.running = False
