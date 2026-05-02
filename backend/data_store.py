# -*- coding: utf-8 -*-
"""
data_store.py – Dữ liệu lịch sử 30 ngày (dự báo / ghi nhận).
"""

import os
import glob
import pandas as pd
from datetime import datetime
from backend.config import DATA_DIR

from datetime import datetime, timedelta
from backend.config import DATA_DIR

def load_historical_data():
    """
    Tạo danh sách 30 ngày tương lai để hiển thị trên UI.
    Không hiển thị dữ liệu lịch sử (đầu vào) trong khung này theo yêu cầu.
    """
    try:
        history = []
        # Bắt đầu từ ngày mai
        start_date = datetime.now()
        
        for i in range(30):
            future_dt = start_date + timedelta(days=i+1)
            history.append({
                "date": future_dt.strftime("%d-%b"),
                "CO": "...", "NO2": "...", "SO2": "...", "PM25": "...", "PM10": "...", "AQI": "...",
                "is_forecast": True
            })
                
        return history
    except Exception as e:
        print(f"Loi khi tao khung du bao: {e}")
        return [{"date": "No Data", "AQI": 0, "is_forecast": True}] * 30

# Khởi tạo DATA
DATA = load_historical_data()
