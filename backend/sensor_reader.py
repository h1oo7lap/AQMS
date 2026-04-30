# -*- coding: utf-8 -*-
"""
sensor_reader.py – Đọc dữ liệu từ file sensor_data.json.
Dữ liệu này do script read_sensor.py (chạy độc lập) tạo ra.
"""
import json
import os
from datetime import datetime

def read_sensor_json(path):
    """
    Đọc file JSON và parse thành format row chuẩn của app.
    """
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                d = json.load(f)
            
            # Hỗ trợ cả 2 format: aqi_pm25 (mới) hoặc pm25 (cũ)
            if "aqi_pm25" in d:
                pm25_v = round(float(d.get("aqi_pm25", 0)), 1)
                pm10_v = round(float(d.get("aqi_pm10", 0)), 1)
                co_v   = round(float(d.get("aqi_co",   0)), 1)
                no2_v  = round(float(d.get("aqi_no2",  0)), 1)
                so2_v  = round(float(d.get("aqi_so2",  0)), 1)
                aqi_total = int(d.get("aqi_total", 0))
            else:
                pm25_v = round(float(d.get("pm25", 0)), 1)
                pm10_v = round(float(d.get("pm10", 0)), 1)
                co_v   = round(float(d.get("co",   0)), 1)
                no2_v  = round(float(d.get("no2",  0)), 1)
                so2_v  = round(float(d.get("so2",  0)), 1)
                aqi_total = int(d.get("aqi", 0))
                
            return {
                "date": "Cảm biến",
                "PM25": pm25_v,
                "PM10": pm10_v,
                "CO":   co_v,
                "NO2":  no2_v,
                "SO2":  so2_v,
                "AQI":  aqi_total,
                "sensor": True,
                "time": d.get("time", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            }
    except Exception as e:
        print(f"DEBUG: Sensor Read Error: {e}")
        
    return None
