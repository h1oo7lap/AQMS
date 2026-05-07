# -*- coding: utf-8 -*-
"""
data_store.py – Dữ liệu lịch sử 30 ngày (dự báo / ghi nhận).
"""

import os
import glob
import pandas as pd
from datetime import datetime, timedelta
from backend.config import DATA_DIR

def load_historical_data():
    """
    Tạo danh sách 30 ngày tương lai để hiển thị trên UI.
    """
    try:
        # Ưu tiên lấy ngày bắt đầu từ file dudoan1.csv của người dùng
        # DATA_DIR thường là c:\Users\pmp18\OneDrive\Desktop\GiaoDien\data
        dudoan_csv = os.path.join(DATA_DIR, "dudoan1.csv")
        base_date = datetime.now()
        
        if os.path.exists(dudoan_csv):
            try:
                df_dd = pd.read_csv(dudoan_csv)
                # Đọc ngày từ dòng cuối cùng, cột đầu tiên
                last_d_str = str(df_dd.iloc[-1, 0])
                base_date = pd.to_datetime(last_d_str)
                print(f"[DataStore] Bat dau danh sach tu sau ngay: {base_date.strftime('%d/%m/%Y')}")
            except Exception as e:
                print(f"[DataStore] Loi doc ngay tu dudoan1.csv: {e}")
        
        history = []
        # Bắt đầu từ ngày sau base_date
        for i in range(30):
            future_dt = base_date + timedelta(days=i+1)
            history.append({
                "date": future_dt.strftime("%d-%b"),
                "CO": "...", "NO2": "...", "SO2": "...", "PM25": "...", "PM10": "...", "AQI": "...",
                "is_forecast": True
            })
                
        return history
    except Exception as e:
        print(f"Loi khi tao khung du bao: {e}")
        return [{"date": "No Data", "AQI": 0, "is_forecast": True}] * 30

def get_last_hour_avg():
    """
    Tính AQI trung bình của giờ trước đó dựa trên file CSV.
    """
    try:
        now = datetime.now()
        target_dt = now - timedelta(hours=1)
        target_hour = target_dt.hour
        curr_date = target_dt.strftime("%Y%m%d")
        
        filename = os.path.join(DATA_DIR, f"air_aqi_{curr_date}.csv")
        if not os.path.exists(filename):
            return "---"
            
        df = pd.read_csv(filename)
        df['Time'] = pd.to_datetime(df['Time'])
        
        mask = (df['Time'].dt.date == target_dt.date()) & (df['Time'].dt.hour == target_hour)
        hour_data = df.loc[mask]
        
        if hour_data.empty:
            return "---"
            
        avg_aqi = hour_data['AQI_Total'].mean()
        return int(round(avg_aqi))
    except Exception as e:
        print(f"Error calculating last hour avg: {e}")
        return "---"

# Khởi tạo DATA
DATA = load_historical_data()
