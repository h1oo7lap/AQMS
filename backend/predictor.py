# -*- coding: utf-8 -*-
"""
predictor.py – Bộ não dự báo sử dụng mô hình LSTM (RNN).
Sử dụng thư viện skforecast và torch.
"""
import os
import json
import joblib
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

from backend.config import BASE_DIR

MODEL_PATH = os.path.join(BASE_DIR, "backend", "models", "forecaster_aqi_rnn.joblib")
METADATA_PATH = os.path.join(BASE_DIR, "backend", "models", "model_metadata.json")

class AQIPredictor:
    def __init__(self):
        self.model = None
        self.metadata = None
        self.load_model()

    def load_model(self):
        try:
            if os.path.exists(MODEL_PATH):
                self.model = joblib.load(MODEL_PATH)
                with open(METADATA_PATH, "r") as f:
                    self.metadata = json.load(f)
                print("[Predictor] Da load mo hinh LSTM thanh cong.")
            else:
                print(f"[Predictor] Khong tim thay mo hinh tai {MODEL_PATH}")
        except Exception as e:
            print(f"[Predictor] Loi khi load mo hinh: {e}")

    def generate_time_features(self, start_date, steps=30):
        """
        Tạo các đặc trưng sin/cos cho thời gian (month, week, day, etc.)
        Giống như các cột exog mà mô hình yêu cầu.
        """
        dates = pd.date_range(start=start_date, periods=steps, freq='D')
        df = pd.DataFrame(index=dates)
        
        # Helper để tạo sin/cos
        def encode_cyclic(series, max_val):
            sin = np.sin(2 * np.pi * series / max_val)
            cos = np.cos(2 * np.pi * series / max_val)
            return sin, cos

        df['month_sin'], df['month_cos'] = encode_cyclic(df.index.month, 12)
        df['week_sin'], df['week_cos'] = encode_cyclic(df.index.isocalendar().week.astype(float), 52)
        df['day_of_week_sin'], df['day_of_week_cos'] = encode_cyclic(df.index.dayofweek, 7)
        df['day_of_year_sin'], df['day_of_year_cos'] = encode_cyclic(df.index.dayofyear, 365)
        df['quarter_sin'], df['quarter_cos'] = encode_cyclic(df.index.quarter, 4)
        
        return df

    def predict(self, last_data_row, steps=30):
        """
        Dự báo steps bước tiếp theo dựa trên dữ liệu hiện tại (last_data_row).
        last_data_row: dict chứa PM25, PM10, CO, NO2, SO2, AQI
        """
        if self.model is None or self.metadata is None:
            return None

        try:
            # 1. Chuẩn bị dữ liệu exog cho tương lai
            # Giả định các chỉ số khí (CO, NO2,...) trong tương lai gần bằng giá trị hiện tại
            # (Hoặc bạn có thể dùng một mô hình dự báo khác cho exog)
            start_date = datetime.now() + timedelta(days=1)
            exog_future = self.generate_time_features(start_date, steps)
            
            for feat in ['pm25', 'pm10', 'co', 'no2', 'so2']:
                # Map key từ metadata sang key trong row (pm25 -> PM25)
                row_key = feat.upper() if feat != 'pm25' else 'PM25'
                exog_future[feat] = last_data_row.get(row_key, 0)

            # Đảm bảo thứ tự cột exog đúng như lúc train
            exog_future = exog_future[self.metadata['exog_features']]

            # 2. Gọi hàm dự báo của skforecast
            # Lưu ý: skforecast cần dữ liệu quá khứ (last_window) để dự báo RNN
            # Ở đây mình giả định last_window là giá trị AQI hiện tại lặp lại (vì mình chỉ có 1 điểm live)
            # Trong thực tế, bạn nên truyền vào 10 điểm AQI gần nhất.
            last_window = pd.Series([last_data_row['AQI']] * self.metadata['lags'])
            
            predictions = self.model.predict(
                steps=steps,
                last_window=last_window,
                exog=exog_future
            )
            
            # 3. Format lại kết quả thành danh sách các dict để UI hiển thị
            result = []
            for i, val in enumerate(predictions):
                date_str = (start_date + timedelta(days=i)).strftime("%d-%b")
                # Giả lập các chỉ số khác dựa trên AQI dự báo (tỉ lệ thuận)
                ratio = val / last_data_row['AQI'] if last_data_row['AQI'] > 0 else 1
                result.append({
                    "date": date_str,
                    "AQI": int(val),
                    "PM25": round(last_data_row['PM25'] * ratio, 1),
                    "PM10": round(last_data_row['PM10'] * ratio, 1),
                    "CO":   round(last_data_row['CO'] * ratio, 1),
                    "NO2":  round(last_data_row['NO2'] * ratio, 1),
                    "SO2":  round(last_data_row['SO2'] * ratio, 1),
                })
            return result
            
        except Exception as e:
            print(f"[Predictor] Loi du bao: {e}")
            return None

# Singleton instance
predictor = AQIPredictor()
