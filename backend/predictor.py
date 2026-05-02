# -*- coding: utf-8 -*-
"""
predictor.py – Bộ não dự báo sử dụng mô hình LSTM (RNN).
Sử dụng thư viện skforecast và torch.
"""
import os
os.environ['KERAS_BACKEND'] = 'torch'
import json
import joblib
import pandas as pd
import numpy as np
import glob
from datetime import datetime, timedelta

from backend.config import BASE_DIR, DATA_DIR

MODEL_PATH = os.path.join(BASE_DIR, "backend", "models", "forecaster_aqi_rnn.joblib")
METADATA_PATH = os.path.join(BASE_DIR, "backend", "models", "model_metadata.json")
PIPELINE_PATH = os.path.join(BASE_DIR, "backend", "models", "exog_pipeline.joblib")

class AQIPredictor:
    def __init__(self):
        self.model = None
        self.metadata = None
        self.pipeline = None
        self.load_model()

    def load_model(self):
        try:
            if os.path.exists(MODEL_PATH):
                self.model = joblib.load(MODEL_PATH)
                with open(METADATA_PATH, "r") as f:
                    self.metadata = json.load(f)
                if os.path.exists(PIPELINE_PATH):
                    self.pipeline = joblib.load(PIPELINE_PATH)
                    print("[Predictor] Da load pipeline exog.")
                print(f"[Predictor] Da load mo hinh {type(self.model)} thanh cong.")
            else:
                print(f"[Predictor] Khong tim thay mo hinh tai {MODEL_PATH}")
            # Nạp dữ liệu residuals để hỗ trợ predict_interval (Dựa trên code bạn cung cấp)
            MODELS_DIR = os.path.join(BASE_DIR, "backend", "models")
            csv_path = os.path.join(MODELS_DIR, "khuat_duy_tien.csv")
            if os.path.exists(csv_path):
                df_train = pd.read_csv(csv_path)
                df_train.columns = df_train.columns.str.strip()
                df_train['date'] = pd.to_datetime(df_train['date'])
                df_train = df_train.set_index('date').asfreq('D').ffill()
                
                training_data = df_train.loc[:"2025-09-30"]
                raw_exog_cols = ['pm25', 'pm10', 'so2', 'no2', 'co']
                cols_for_pipeline = raw_exog_cols + self.metadata['series_col']
                
                if self.pipeline:
                    exog_train_transformed_full = self.pipeline.transform(training_data[cols_for_pipeline])
                    exog_train_transformed = exog_train_transformed_full[self.metadata['exog_features']]
                    
                    self.model.set_in_sample_residuals(
                        series=training_data[['AQI']],
                        exog=exog_train_transformed
                    )
                    print("[Predictor] Da thiet lap residuals cho du bao khoang.")
                else:
                    print("[Predictor] Can co pipeline de thiet lap residuals.")

        except Exception as e:
            print(f"[Predictor] Loi khi load mo hinh: {e}")

    def _get_historical_window(self, fallback_aqi=0):
        """
        Lấy 10 giá trị AQI trung bình thực tế từ 10 file CSV gần nhất.
        Độc lập hoàn toàn với danh sách hiển thị trên UI.
        """
        try:
            import glob
            files = sorted(glob.glob(os.path.join(DATA_DIR, "air_aqi_*.csv")))
            if len(files) > self.metadata['lags']:
                files = files[-self.metadata['lags']:]
            
            window = []
            for fpath in files:
                try:
                    df = pd.read_csv(fpath)
                    df.columns = df.columns.str.strip()
                    # Tìm cột AQI linh hoạt hơn nữa
                    aqi_col = None
                    for c in df.columns:
                        c_lower = c.lower()
                        if 'aqi' in c_lower and ('total' in c_lower or 'tổng' in c_lower):
                            aqi_col = c
                            break
                    if not aqi_col:
                        # Fallback nếu không thấy Total thì tìm cột AQI bất kỳ
                        for c in df.columns:
                            if c.lower() == 'aqi':
                                aqi_col = c
                                break
                    
                    if aqi_col:
                        val = df[aqi_col].mean()
                        window.append(float(val))
                        print(f"[Predictor] File: {os.path.basename(fpath)} -> Found {aqi_col}: {val}")
                    else:
                        window.append(float(fallback_aqi))
                        print(f"[Predictor] File: {os.path.basename(fpath)} -> AQI NOT FOUND, using fallback.")
                except Exception as fe:
                    window.append(float(fallback_aqi))
                    print(f"[Predictor] File: {os.path.basename(fpath)} -> Error: {fe}")
            
            # Dam bao du 10 gia tri
            while len(window) < self.metadata['lags']:
                window.insert(0, window[0] if window else fallback_aqi)
                
            print(f"[Predictor] Cua so dau vao CUOI CUNG (10 ngay): {window}")
            return window
        except Exception as e:
            print(f"[Predictor] Loi khi lay cua so lich su: {e}")
            return [fallback_aqi] * self.metadata['lags']

    def generate_time_features(self, start_date, steps=30):
        """
        Tạo các đặc trưng sin/cos cho thời gian (month, week, day, etc.)
        """
        dates = pd.date_range(start=start_date, periods=steps, freq='D')
        df = pd.DataFrame(index=dates)
        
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
        Dự báo dựa trên chuỗi 10 ngày lịch sử.
        """
        if self.model is None or self.metadata is None:
            return None

        try:
            # 1. Xác định ngày bắt đầu dựa trên file CSV cuối cùng trong folder data
            import glob
            from datetime import datetime, timedelta
            files = sorted(glob.glob(os.path.join(DATA_DIR, "air_aqi_*.csv")))
            if files:
                last_file = os.path.basename(files[-1])
                # air_aqi_20260501.csv -> 20260501
                date_str = last_file.replace("air_aqi_", "").replace(".csv", "")
                try:
                    last_date = datetime.strptime(date_str, "%Y%m%d")
                except:
                    last_date = datetime.now()
            else:
                last_date = datetime.now()

            start_date = last_date + timedelta(days=1)
            history_dates = pd.date_range(end=last_date, periods=self.metadata['lags'], freq='D')
            future_dates = pd.date_range(start=start_date, periods=steps, freq='D')

            # 2. Lấy dữ liệu trung bình từ file CSV cuối cùng để làm dòng "Input" gốc
            # Thay vì lấy dữ liệu tức thời từ App, ta tự tính trung bình file cuối
            last_data_row = {'AQI': 0, 'PM25': 0, 'PM10': 0, 'CO': 0, 'NO2': 0, 'SO2': 0}
            if files:
                # Tìm file có dữ liệu (không empty)
                valid_file = None
                for fpath in reversed(files):
                    try:
                        temp_df = pd.read_csv(fpath)
                        if not temp_df.empty:
                            valid_file = fpath
                            break
                    except:
                        pass
                
                if valid_file:
                    try:
                        df_last = pd.read_csv(valid_file)
                        df_last.columns = df_last.columns.str.strip()
                        
                        cols_to_avg = {
                            'PM25': ['AQI_PM2.5', 'PM25', 'pm2.5', 'aqi_pm25'],
                            'PM10': ['AQI_PM10', 'PM10', 'pm10', 'aqi_pm10'],
                            'CO':   ['AQI_CO', 'CO', 'co', 'aqi_co'],
                            'NO2':  ['AQI_NO2', 'NO2', 'no2', 'aqi_no2'],
                            'SO2':  ['AQI_SO2', 'SO2', 'so2', 'aqi_so2'],
                            'AQI':  ['AQI_Total', 'AQI', 'aqi total', 'aqi_tổng', 'aqi tổng']
                        }
                        for key, possible_cols in cols_to_avg.items():
                            found = False
                            for col in df_last.columns:
                                if col.lower() in [pc.lower() for pc in possible_cols]:
                                    val = df_last[col].mean()
                                    if pd.notna(val):
                                        last_data_row[key] = float(val)
                                        found = True
                                        break
                            if not found:
                                # Fallback cho AQI
                                if key == 'AQI':
                                    for col in df_last.columns:
                                        if 'aqi' in col.lower() and ('total' in col.lower() or 'tổng' in col.lower()):
                                            val = df_last[col].mean()
                                            if pd.notna(val):
                                                last_data_row[key] = float(val)
                                                found = True
                                                break
                        
                        print(f"[Predictor] Du lieu goc tu file cuoi ({os.path.basename(valid_file)}):")
                        print(f"            AQI: {last_data_row['AQI']}, PM25: {last_data_row['PM25']}")
                    except Exception as e:
                        print(f"[Predictor] Loi khi tinh trung binh file cuoi: {e}")
            
            current_aqi = float(last_data_row.get('AQI', 0))
            history_values = self._get_historical_window(fallback_aqi=current_aqi)
            last_window = pd.DataFrame(history_values, index=history_dates, columns=['AQI'])

            # 3. Chuẩn bị dữ liệu exog cho tương lai
            exog_future = pd.DataFrame(index=future_dates)
            
            mapping = {
                'pm25': ['PM25', 'AQI_PM2.5'],
                'pm10': ['PM10', 'AQI_PM10'],
                'co':   ['CO', 'AQI_CO'],
                'no2':  ['NO2', 'AQI_NO2'],
                'so2':  ['SO2', 'AQI_SO2'],
                'AQI':  ['AQI', 'AQI_Total']
            }
            
            # Với yêu cầu của bạn, dữ liệu exog cho 30 ngày tới sẽ lấy giá trị trung bình 
            # của ngày cuối cùng này làm hằng số (steady state)
            for feat, possible_keys in mapping.items():
                val = 0
                for k in possible_keys:
                    if k in last_data_row:
                        val = float(last_data_row[k])
                        break
                exog_future[feat] = val

            if self.pipeline:
                try:
                    # Pipeline mong đợi 6 cột: pm25, pm10, so2, no2, co, AQI
                    exog_future = self.pipeline.transform(exog_future)
                    print("[Predictor] Da transform exog qua pipeline thanh cong.")
                except Exception as pe:
                    print(f"[Predictor] Loi khi transform exog: {pe}")
                    pass

            # 4. Đảm bảo các feature cuối cùng khớp TUYỆT ĐỐI với yêu cầu của model
            if isinstance(exog_future, pd.DataFrame):
                # Chỉ lấy các cột có trong metadata và sắp xếp đúng thứ tự
                exog_future = exog_future[self.metadata['exog_features']]
            
            # 5. Gọi hàm dự báo
            print(f"[Predictor] Input window (AQI):\n{last_window.values.flatten()}")
            if isinstance(exog_future, pd.DataFrame):
                print(f"[Predictor] Input exog head (top 2):\n{exog_future.head(2)}")
            
            predictions = self.model.predict_interval(
                steps=steps,
                last_window=last_window,
                exog=exog_future,
                interval=[2.5, 97.5],
                n_boot=100
            )
            
            if predictions is not None:
                preds_array = predictions['pred'].values.flatten().astype(float)
                lower_array = predictions['lower_bound'].values.flatten().astype(float)
                upper_array = predictions['upper_bound'].values.flatten().astype(float)
                
                preds_list = preds_array.tolist()
                lower_list = lower_array.tolist()
                upper_list = upper_array.tolist()
                print(f"[Predictor] Raw predictions (first 5): {preds_list[:5]}")
            else:
                print("[Predictor] Model returned None")
                return None

            # 6. Format kết quả
            result = []
            for i, val in enumerate(preds_list):
                date_str = future_dates[i].strftime("%d-%b")
                # Dam bao ratio khong bi chia cho 0
                denom = current_aqi if current_aqi > 0 else (history_values[-1] if history_values else 1)
                ratio = val / denom if denom > 0 else 1
                
                def get_val(f):
                    k1 = f.upper() if f != 'pm25' else 'PM25'
                    k2 = f"AQI_{f.upper()}" if f != 'pm25' else 'AQI_PM2.5'
                    if f == 'pm10': k2 = 'AQI_PM10'
                    return last_data_row.get(k1, last_data_row.get(k2, 0))

                result.append({
                    "date": date_str,
                    "AQI": int(val),
                    "AQI_lower": int(lower_list[i]),
                    "AQI_upper": int(upper_list[i]),
                    "PM25": round(get_val('pm25') * ratio, 1),
                    "PM10": round(get_val('pm10') * ratio, 1),
                    "CO":   round(get_val('co') * ratio, 1),
                    "NO2":  round(get_val('no2') * ratio, 1),
                    "SO2":  round(get_val('so2') * ratio, 1),
                    "is_forecast": True
                })
            return result
            
        except Exception as e:
            print(f"[Predictor] Loi du bao: {e}")
            import traceback
            traceback.print_exc()
            return None

# Singleton instance
predictor = AQIPredictor()
