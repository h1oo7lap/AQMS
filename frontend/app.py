# -*- coding: utf-8 -*-
import os
import threading
from datetime import datetime
import customtkinter as ctk

# Import Backend
from backend.config import STATION_MAP, DEFAULT_STATION, SENSOR_DATA_JSON
from backend.data_store import DATA
from backend.aqi_calculator import aqi_info, POLL_CARDS
from backend.live_api import fetch_live_data, get_time_ago
from backend.sensor_reader import read_sensor_json
from backend.sensor_service import SensorService
from backend.predictor import predictor

# Import Frontend Components
from frontend.components.header import build_header
from frontend.components.aqi_card import make_aqi_card, update_aqi_card
from frontend.components.date_list import build_date_list
from frontend.components.chart import build_chart
from frontend.components.pollutant_cards import build_pollutant_cards
from frontend.components.station_row import build_station_row

class AirQualityApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Quan Trắc Chất Lượng Không Khí (Refactored)")
        self.geometry("1280x860")
        self.minsize(1100, 780)
        self.configure(fg_color="#ffffff")
        
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        
        # State
        self._selected_station_name = DEFAULT_STATION
        self._live_row = None
        self._sensor_row = None
        self._selected_row_idx = -1
        self._station_cache = {}
        self._sensor_file_mtime = None
        
        # Build UI
        self._header_refs = build_header(self)
        
        self._body = ctk.CTkFrame(self, fg_color="#f0f4fa", corner_radius=0)
        self._body.grid(row=1, column=0, sticky="nsew")
        self._body.columnconfigure(0, weight=3)   # LEFT
        self._body.columnconfigure(1, weight=27)  # CENTER
        self._body.columnconfigure(2, weight=1)   # RIGHT
        self._body.rowconfigure(0, weight=1)
        
        self._build_main_content()
        
        # Start Sensor Service in background
        self._sensor_service = SensorService()
        self._sensor_service.start()
        
        # Logic Start
        self._fetch_and_refresh()
        self._watch_sensor_file()
        self._tick()
        
        # Pre-fetch stations
        for sname in STATION_MAP:
            if sname != self._selected_station_name:
                self.after(2000, lambda s=sname: self._fetch_and_refresh(force_station=s, silent=True))
                
        # Initial View
        self.after(200, self._show_live)

    def _build_main_content(self):
        # LEFT: Date List
        self._date_row_widgets = build_date_list(self._body, DATA, self._show_history_row, self._on_ai_predict_click)
        
        # CENTER: AQI Cards & Chart
        mid = ctk.CTkFrame(self._body, fg_color="transparent")
        mid.grid(row=0, column=1, padx=(0, 6), pady=14, sticky="nsew")
        mid.columnconfigure(0, weight=1)
        mid.rowconfigure(0, weight=4)
        mid.rowconfigure(1, weight=4)
        mid.rowconfigure(2, weight=3)
        
        top_card, self._top_refs = make_aqi_card(mid, title="AQI GHI NHẬN TẠI TRẠM QUAN TRẮC")
        top_card.grid(row=0, column=0, sticky="nsew", pady=(0, 5))
        
        bot_card, self._bot_refs = make_aqi_card(mid, title="AQI DỰ BÁO")
        bot_card.grid(row=1, column=0, sticky="nsew", pady=(0, 5))
        
        self._chart_cv, self._chart_state, self._draw_chart_fn = build_chart(mid)
        
        # RIGHT: Station Row & Pollutants
        right = ctk.CTkFrame(self._body, fg_color="transparent")
        right.grid(row=0, column=2, padx=(0, 14), pady=14, sticky="nsew")
        right.columnconfigure(0, weight=1)
        right.rowconfigure(2, weight=1)
        
        self._station_refs = build_station_row(
            right, STATION_MAP, 
            self._on_station_change, 
            self._show_live, 
            self._show_sensor
        )
        
        self._poll_val_lbls = build_pollutant_cards(right)

    def _fetch_and_refresh(self, force_station=None, silent=False):
        def _bg(station_name):
            slug = STATION_MAP.get(station_name)
            row = fetch_live_data(slug)
            now_str = datetime.now().strftime("%H:%M")
            
            if row:
                self._station_cache[station_name] = row
                if self._selected_station_name == station_name:
                    self._live_row = row
                    _, col = aqi_info(row["AQI"])
                    
                    def _update():
                        if self._selected_station_name == station_name:
                            self._header_refs["live_badge"].configure(
                                text=f"\u25cf LIVE  {now_str}", text_color="#a5d6a7"
                            )
                            self._station_refs["live_row_aqi_lbl"].configure(
                                text=f"AQI {row['AQI']}", text_color=col
                            )
                            if self._selected_row_idx == -2:
                                update_aqi_card(self._top_refs, row, station_name, get_time_ago)
                    
                    if not silent: self.after(0, _update)
            else:
                if not silent:
                    self.after(0, lambda: self._header_refs["live_badge"].configure(
                        text="\u25cf LIVE  Lỗi kết nối", text_color="#ef9a9a"
                    ))

        target = force_station if force_station else self._selected_station_name
        threading.Thread(target=_bg, args=(target,), daemon=True).start()
        
        if not force_station:
            self.after(60000, self._fetch_and_refresh)

    def _on_station_change(self, v):
        self._selected_station_name = v
        self._show_live()
        if v in self._station_cache:
            cached = self._station_cache[v]
            self._live_row = cached
            _, col = aqi_info(cached["AQI"])
            now_str = datetime.now().strftime("%H:%M")
            self._header_refs["live_badge"].configure(text=f"\u25cf LIVE  {now_str}", text_color="#a5d6a7")
            self._station_refs["live_row_aqi_lbl"].configure(text=f"AQI {cached['AQI']}", text_color=col)
            update_aqi_card(self._top_refs, cached, v, get_time_ago)
        else:
            for lbl in self._poll_val_lbls: lbl.configure(text="...")
        
        self.after(10, lambda: self._station_refs["station_menu"].set("DỮ LIỆU TỪ TRẠM QUAN TRẮC"))
        self._fetch_and_refresh(force_station=v)

    def _show_live(self):
        self._reset_selection_styles()
        self._station_refs["live_row_frame"].configure(fg_color="#fff8e1")
        self._selected_row_idx = -2
        if self._live_row:
            update_aqi_card(self._top_refs, self._live_row, self._selected_station_name, get_time_ago)

    def _show_sensor(self):
        self._reset_selection_styles()
        self._station_refs["sensor_row_frame"].configure(fg_color="#c8e6c9")
        self._selected_row_idx = -3
        if self._sensor_row:
            update_aqi_card(self._top_refs, self._sensor_row)
            for ri, poll in enumerate(POLL_CARDS):
                self._poll_val_lbls[ri].configure(text=str(self._sensor_row[poll[2]]))

    def _show_history_row(self, row):
        update_aqi_card(self._bot_refs, row)
        ci = next((i for i, d in enumerate(DATA) if d["date"] == row["date"]), 0)
        self._chart_state["days"] = DATA[ci:ci+6]
        self._chart_state["cur"] = row["date"]
        self._draw_chart_fn()
        
        new_idx = next((i for i, (rf, dl, dr) in enumerate(self._date_row_widgets) if dr["date"] == row["date"]), -1)
        if new_idx >= 0:
            self._reset_selection_styles()
            new_f, new_lbl, _ = self._date_row_widgets[new_idx]
            new_f.configure(fg_color="#eef4ff"); new_lbl.configure(text_color="#1565c0")
            self._selected_row_idx = new_idx

    def _reset_selection_styles(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent"); old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -2:
            self._station_refs["live_row_frame"].configure(fg_color="#fff3e0")
        elif self._selected_row_idx == -3:
            self._station_refs["sensor_row_frame"].configure(fg_color="#f1f8e9")

    def _on_ai_predict_click(self):
        """Xử lý khi bấm nút 🔄."""
        target_data = None
        if self._selected_row_idx == -2 and self._live_row:
            target_data = self._live_row
        elif self._selected_row_idx == -3 and self._sensor_row:
            target_data = self._sensor_row
        else:
            target_data = self._sensor_row or self._live_row

        if target_data:
            print(f"[Predictor] Dang du bao dua tren du lieu hien tai...")
            self._update_forecast_from_model(target_data)

    def _update_forecast_from_model(self, base_row):
        """Gọi LSTM để cập nhật danh sách dự báo 30 ngày."""
        predictions = predictor.predict(base_row, steps=30)
        if predictions:
            for i, (row_f, date_lbl, _) in enumerate(self._date_row_widgets):
                if i < len(predictions):
                    new_data = predictions[i]
                    aqi_lbl = row_f.winfo_children()[2]
                    _, bc = aqi_info(new_data["AQI"])
                    aqi_lbl.configure(text=f"AQI {new_data['AQI']}", text_color=bc)
                    self._date_row_widgets[i] = (row_f, date_lbl, new_data)

    def _watch_sensor_file(self):
        try:
            if os.path.exists(SENSOR_DATA_JSON):
                mtime = os.path.getmtime(SENSOR_DATA_JSON)
                if mtime != self._sensor_file_mtime:
                    self._sensor_file_mtime = mtime
                    srow = read_sensor_json(SENSOR_DATA_JSON)
                    if srow:
                        self._sensor_row = srow
                        _, col = aqi_info(srow["AQI"])
                        self._station_refs["sensor_aqi_lbl"].configure(text=f"AQI {srow['AQI']}", text_color=col)
                        if self._selected_row_idx == -3:
                            update_aqi_card(self._top_refs, srow)
                        
                        # Always update poll labels from sensor
                        for ri, poll in enumerate(POLL_CARDS):
                            self._poll_val_lbls[ri].configure(text=str(srow[poll[2]]))
        except Exception as e:
            print(f"DEBUG: Watch Sensor Error: {e}")
        self.after(2000, self._watch_sensor_file)

    def _tick(self):
        self._header_refs["lbl_time"].configure(text=datetime.now().strftime("%d-%b-%Y  •  %H:%M"))
        self.after(30000, self._tick)

if __name__ == "__main__":
    app = AirQualityApp()
    app.mainloop()
