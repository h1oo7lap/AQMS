# -*- coding: utf-8 -*-
"""
air_quality_app.py  –  3-column layout:
  Left  : AQI card + chart + button
  Middle: 5 pollutant cards stacked
  Right : 2 data rows + forecast header + date list
"""
import os, json, tkinter as tk, threading, requests
from tkinter import ttk
from datetime import datetime
import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ─── LIVE API ─────────────────────────────────────────────────────────────
API_KEY = "aad13a68f7255fbb9145f7cca67b7ff48564849e"
STATION_MAP = {
    "UBND Minh Khai - Bắc Từ Liêm": "@13251",
    "Hà Đông - Mỗ Lao": "A573400",
    "UNIS - Tây Hồ": "@8688",
    "Chi cục BVMT": "@13026"
}
DEFAULT_STATION = "UBND Minh Khai - Bắc Từ Liêm"

def fetch_live_data(station_slug=None):
    if not station_slug:
        station_slug = STATION_MAP[DEFAULT_STATION]
    try:
        url = f"https://api.waqi.info/feed/{station_slug}/?token={API_KEY}"
        print(f"DEBUG: Fetching {url}")
        resp = requests.get(url, timeout=10)
        d = resp.json()
        if d.get("status") != "ok":
            print(f"DEBUG: API Error status: {d.get('status')} - Data: {d.get('data')}")
            return None
        info = d["data"]
        iaqi = info.get("iaqi", {})

        def iaqi_val(k):
            try:
                return round(float(iaqi[k]["v"]), 1) if k in iaqi else 0.0
            except:
                return 0.0

        # Lay thoi gian an toan
        time_data = info.get("time", {})
        ts = time_data.get("s") or time_data.get("v") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        try:
            date = datetime.strptime(str(ts), "%Y-%m-%d %H:%M:%S").strftime("%d-%b").lstrip("0")
        except:
            date = datetime.now().strftime("%d-%b").lstrip("0")
            
        try:
            aqi_val = int(info.get("aqi", 0))
        except:
            aqi_val = 0

        print(f"DEBUG: Success {station_slug} - AQI: {aqi_val}")
        return {
            "date": date,
            "CO": iaqi_val("co"),
            "NO2": iaqi_val("no2"),
            "SO2": iaqi_val("so2"),
            "PM25": iaqi_val("pm25"),
            "PM10": iaqi_val("pm10"),
            "AQI": aqi_val,
            "live": True,
            "raw_time": ts
        }
    except Exception as e:
        print(f"DEBUG: Fetch Exception: {e}")
        return None

def get_time_ago(ts_str):
    try:
        dt = datetime.strptime(str(ts_str), "%Y-%m-%d %H:%M:%S")
        diff = datetime.now() - dt
        mins = int(diff.total_seconds() / 60)
        day_str = dt.strftime("%A")
        days_vn = {"Monday":"Thứ Hai", "Tuesday":"Thứ Ba", "Wednesday":"Thứ Tư", "Thursday":"Thứ Năm", 
                   "Friday":"Thứ Sáu", "Saturday":"Thứ Bảy", "Sunday":"Chủ Nhật"}
        vn_day = days_vn.get(day_str, day_str)
        time_str = dt.strftime("%I:%M %p").replace("AM", "SA").replace("PM", "CH")
        if mins < 1: return f"Vừa cập nhật ({vn_day} {time_str})"
        if mins < 60: return f"Cập nhật {mins} phút trước ({vn_day} {time_str})"
        hrs = mins // 60
        return f"Cập nhật {hrs} giờ trước ({vn_day} {time_str})"
    except:
        return ""



# ─── DATA ─────────────────────────────────────────────────────────────────────
DATA = [
    {
        "date": "22-Mar",
        "CO": 11.5,
        "NO2": 6.3,
        "SO2": 5.6,
        "PM25": 37,
        "PM10": 68,
        "AQI": 68,
    },
    {
        "date": "23-Mar",
        "CO": 10.0,
        "NO2": 7.0,
        "SO2": 8.3,
        "PM25": 47,
        "PM10": 67,
        "AQI": 67,
    },
    {
        "date": "24-Mar",
        "CO": 9.9,
        "NO2": 5.2,
        "SO2": 5.9,
        "PM25": 89,
        "PM10": 157,
        "AQI": 157,
    },
    {
        "date": "25-Mar",
        "CO": 8.7,
        "NO2": 9.0,
        "SO2": 2.6,
        "PM25": 67,
        "PM10": 77,
        "AQI": 77,
    },
    {
        "date": "26-Mar",
        "CO": 13.0,
        "NO2": 6.0,
        "SO2": 22.0,
        "PM25": 93,
        "PM10": 69,
        "AQI": 93,
    },
    {
        "date": "27-Mar",
        "CO": 15.0,
        "NO2": 7.8,
        "SO2": 23.7,
        "PM25": 126,
        "PM10": 62,
        "AQI": 126,
    },
    {
        "date": "28-Mar",
        "CO": 4.0,
        "NO2": 3.2,
        "SO2": 17.0,
        "PM25": 142,
        "PM10": 59,
        "AQI": 142,
    },
    {
        "date": "29-Mar",
        "CO": 6.0,
        "NO2": 21.0,
        "SO2": 10.9,
        "PM25": 43,
        "PM10": 79,
        "AQI": 79,
    },
    {
        "date": "30-Mar",
        "CO": 7.3,
        "NO2": 20.0,
        "SO2": 11.0,
        "PM25": 66,
        "PM10": 84,
        "AQI": 84,
    },
    {
        "date": "31-Mar",
        "CO": 9.0,
        "NO2": 47.0,
        "SO2": 32.1,
        "PM25": 39,
        "PM10": 69,
        "AQI": 69,
    },
    {
        "date": "1-Apr",
        "CO": 30.0,
        "NO2": 32.0,
        "SO2": 29.0,
        "PM25": 109,
        "PM10": 120,
        "AQI": 120,
    },
    {
        "date": "2-Apr",
        "CO": 23.0,
        "NO2": 7.0,
        "SO2": 3.1,
        "PM25": 127,
        "PM10": 69,
        "AQI": 127,
    },
    {
        "date": "3-Apr",
        "CO": 17.0,
        "NO2": 9.0,
        "SO2": 6.7,
        "PM25": 189,
        "PM10": 59,
        "AQI": 189,
    },
    {
        "date": "4-Apr",
        "CO": 6.0,
        "NO2": 5.7,
        "SO2": 44.5,
        "PM25": 48,
        "PM10": 99,
        "AQI": 99,
    },
    {
        "date": "5-Apr",
        "CO": 7.0,
        "NO2": 2.9,
        "SO2": 6.4,
        "PM25": 167,
        "PM10": 94,
        "AQI": 167,
    },
    {
        "date": "6-Apr",
        "CO": 9.0,
        "NO2": 4.8,
        "SO2": 7.3,
        "PM25": 54,
        "PM10": 67,
        "AQI": 67,
    },
    {
        "date": "7-Apr",
        "CO": 16.0,
        "NO2": 6.9,
        "SO2": 9.5,
        "PM25": 78,
        "PM10": 157,
        "AQI": 157,
    },
    {
        "date": "8-Apr",
        "CO": 45.0,
        "NO2": 31.0,
        "SO2": 10.0,
        "PM25": 49,
        "PM10": 77,
        "AQI": 77,
    },
    {
        "date": "9-Apr",
        "CO": 8.0,
        "NO2": 6.3,
        "SO2": 5.8,
        "PM25": 69,
        "PM10": 69,
        "AQI": 69,
    },
    {
        "date": "10-Apr",
        "CO": 18.0,
        "NO2": 8.6,
        "SO2": 26.5,
        "PM25": 45,
        "PM10": 62,
        "AQI": 62,
    },
    {
        "date": "11-Apr",
        "CO": 5.5,
        "NO2": 9.4,
        "SO2": 17.7,
        "PM25": 112,
        "PM10": 59,
        "AQI": 112,
    },
    {
        "date": "12-Apr",
        "CO": 4.9,
        "NO2": 6.3,
        "SO2": 18.3,
        "PM25": 127,
        "PM10": 79,
        "AQI": 127,
    },
    {
        "date": "13-Apr",
        "CO": 12.0,
        "NO2": 10.0,
        "SO2": 31.4,
        "PM25": 34,
        "PM10": 84,
        "AQI": 84,
    },
    {
        "date": "14-Apr",
        "CO": 3.8,
        "NO2": 4.0,
        "SO2": 26.6,
        "PM25": 37,
        "PM10": 69,
        "AQI": 69,
    },
    {
        "date": "15-Apr",
        "CO": 8.5,
        "NO2": 10.7,
        "SO2": 33.0,
        "PM25": 45,
        "PM10": 120,
        "AQI": 120,
    },
    {
        "date": "16-Apr",
        "CO": 22.0,
        "NO2": 16.7,
        "SO2": 28.4,
        "PM25": 68,
        "PM10": 69,
        "AQI": 69,
    },
    {
        "date": "17-Apr",
        "CO": 21.0,
        "NO2": 14.3,
        "SO2": 33.2,
        "PM25": 62,
        "PM10": 59,
        "AQI": 62,
    },
    {
        "date": "18-Apr",
        "CO": 34.0,
        "NO2": 6.9,
        "SO2": 26.4,
        "PM25": 88,
        "PM10": 99,
        "AQI": 99,
    },
    {
        "date": "19-Apr",
        "CO": 28.0,
        "NO2": 7.2,
        "SO2": 28.4,
        "PM25": 75,
        "PM10": 94,
        "AQI": 94,
    },
    {
        "date": "20-Apr",
        "CO": 15.0,
        "NO2": 5.3,
        "SO2": 29.4,
        "PM25": 29,
        "PM10": 68,
        "AQI": 68,
    },
]

# ─── AQI / POLL helpers ───────────────────────────────────────────────────────
LEVELS = [
    (50, "Tốt", "#27ae60"),
    (100, "Trung bình", "#f9a825"),
    (150, "Kém", "#e67e22"),
    (200, "Xấu", "#e74c3c"),
    (300, "Rất xấu", "#8e44ad"),
    (500, "Nguy hại", "#6b2d3e"),
]
ADVICE = {
    "Tốt": (
        "✔",
        "#27ae60",
        "Không khí trong lành.",
        "Thích hợp cho mọi hoạt động ngoài trời.",
    ),
    "Trung bình": (
        "✔",
        "#f9a825",
        "Không khí ở mức trung bình.",
        "Nên đeo khẩu trang khi ra ngoài.",
    ),
    "Kém": (
        "⚠",
        "#e67e22",
        "Không khí kém.",
        "Hạn chế ở ngoài, đặc biệt khi có bệnh hô hấp.",
    ),
    "Xấu": (
        "⚠",
        "#e74c3c",
        "Không khí ô nhiễm!",
        "Hạn chế ra ngoài, dùng máy lọc không khí.",
    ),
    "Rất xấu": ("⚠", "#8e44ad", "Không khí cực tệ.", "Không nên ra ngoài."),
    "Nguy hại": ("🚨", "#c62828", "NGUY HIỂM!", "Ở trong nhà tuyệt đối."),
}
GRADIENT = [
    ("#27ae60", 0.17),
    ("#f9a825", 0.17),
    ("#e67e22", 0.17),
    ("#e74c3c", 0.17),
    ("#8e44ad", 0.16),
    ("#6b2d3e", 0.16),
]
AQI_RANGES = [(0, 50), (50, 100), (100, 150), (150, 200), (200, 300), (300, 500)]

POLL_LEVELS = {
    "PM25": [
        (25, "Tốt", "#27ae60"),
        (50, "Trung bình", "#f9a825"),
        (80, "Kém", "#e67e22"),
        (150, "Xấu", "#e74c3c"),
        (500, "Rất xấu", "#8e44ad"),
    ],
    "PM10": [
        (50, "Tốt", "#27ae60"),
        (100, "Trung bình", "#f9a825"),
        (150, "Kém", "#e67e22"),
        (200, "Xấu", "#e74c3c"),
        (500, "Rất xấu", "#8e44ad"),
    ],
    "NO2": [
        (53, "Tốt", "#27ae60"),
        (100, "Trung bình", "#f9a825"),
        (200, "Kém", "#e67e22"),
        (400, "Xấu", "#e74c3c"),
        (1000, "Rất xấu", "#8e44ad"),
    ],
    "SO2": [
        (35, "Tốt", "#27ae60"),
        (75, "Trung bình", "#f9a825"),
        (185, "Kém", "#e67e22"),
        (304, "Xấu", "#e74c3c"),
        (500, "Rất xấu", "#8e44ad"),
    ],
    "CO": [
        (4, "Tốt", "#27ae60"),
        (9, "Trung bình", "#f9a825"),
        (12, "Kém", "#e67e22"),
        (15, "Xấu", "#e74c3c"),
        (50, "Rất xấu", "#8e44ad"),
    ],
}
POLL_CARDS = [
    ("PM2.5", "Bụi mịn", "PM25", "µg/m³", "💧", "#1565c0", "#e8f3fd"),
    ("PM10", "Bụi thô", "PM10", "µg/m³", "🌫", "#e65100", "#fff3e0"),
    ("NO2", "Khí NO₂", "NO2", "ppb", "🚗", "#c62828", "#fce4ec"),
    ("SO2", "Khí SO₂", "SO2", "ppb", "🏭", "#f57f17", "#fff8e1"),
    ("CO", "Khí CO", "CO", "ppb", "💨", "#2e7d32", "#e8f5e9"),
]
LEVEL_LIGHT = {
    "#27ae60": "#e8f5e9",
    "#f9a825": "#fffde7",
    "#e67e22": "#fff3e0",
    "#e74c3c": "#ffebee",
    "#8e44ad": "#f3e5f5",
    "#6b2d3e": "#fce4ec",
}


def aqi_to_pct(aqi):
    for i, (lo, hi) in enumerate(AQI_RANGES):
        if aqi <= hi:
            return (i + max(0.0, min(1.0, (aqi - lo) / (hi - lo)))) / len(AQI_RANGES)
    return 1.0


def aqi_info(aqi):
    for lim, lbl, col in LEVELS:
        if aqi <= lim:
            return lbl, col
    return "Nguy hại", "#6b2d3e"


def poll_level(key, val):
    for lim, lbl, col in POLL_LEVELS.get(key, []):
        if val <= lim:
            return lbl, col
    return "Rất xấu", "#8e44ad"


def top_pollutant(row):
    norms = {
        "PM2.5": (row["PM25"], "µg/m³", row["PM25"] / 150),
        "PM10": (row["PM10"], "µg/m³", row["PM10"] / 250),
        "NO2": (row["NO2"], "ppb", row["NO2"] / 200),
        "SO2": (row["SO2"], "ppb", row["SO2"] / 300),
        "CO": (row["CO"], "ppb", row["CO"] / 50),
    }
    best = max(norms, key=lambda k: norms[k][2])
    val, unit, _ = norms[best]
    return best, val, unit


# ─── History popup ────────────────────────────────────────────────────────────
_STYLE = False


def _tree_style():
    global _STYLE
    if _STYLE:
        return
    s = ttk.Style()
    s.theme_use("clam")
    s.configure(
        "AQ.Treeview",
        background="#fafcff",
        foreground="#1a237e",
        fieldbackground="#fafcff",
        rowheight=30,
        font=("Segoe UI", 10),
        borderwidth=0,
    )
    s.configure(
        "AQ.Treeview.Heading",
        background="#dce8fb",
        foreground="#1565c0",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
    )
    s.map(
        "AQ.Treeview",
        background=[("selected", "#bbdefb")],
        foreground=[("selected", "#0d47a1")],
    )
    _STYLE = True


def open_history(parent, on_pick):
    _tree_style()
    win = ctk.CTkToplevel(parent)
    win.title("Lịch sử 30 ngày")
    win.geometry("700x580")
    win.grab_set()
    ctk.CTkLabel(
        win,
        text="📅  Dữ liệu 30 ngày  –  click để xem chi tiết",
        font=ctk.CTkFont(size=14, weight="bold"),
        text_color="#1565c0",
    ).pack(pady=(16, 8))
    box = ctk.CTkFrame(
        win,
        corner_radius=10,
        fg_color="#f5f8ff",
        border_width=1,
        border_color="#dce8fb",
    )
    box.pack(fill="both", expand=True, padx=16, pady=(0, 16))
    cols = ("Ngày", "CO", "NO2", "SO2", "PM2.5", "PM10", "AQI")
    widths = (84, 56, 56, 60, 64, 64, 58)
    tree = ttk.Treeview(
        box, columns=cols, show="headings", style="AQ.Treeview", selectmode="browse"
    )
    for c, w in zip(cols, widths):
        tree.heading(c, text=c)
        tree.column(c, width=w, anchor="center", stretch=False)
    TC = {
        "today": "#fff59d",
        "good": "#e8f5e9",
        "mod": "#fffde7",
        "sens": "#fff3e0",
        "bad": "#ffebee",
        "vbad": "#f3e5f5",
        "haz": "#fce4ec",
    }
    for t, bg in TC.items():
        tree.tag_configure(
            t, background=bg, foreground="#4e342e" if t == "today" else "#1a237e"
        )
    iid_map = {}
    for i, row in enumerate(DATA):
        a = row["AQI"]
        tag = (
            "today"
            if i == 0
            else (
                "good"
                if a <= 50
                else (
                    "mod"
                    if a <= 100
                    else (
                        "sens"
                        if a <= 150
                        else "bad" if a <= 200 else "vbad" if a <= 300 else "haz"
                    )
                )
            )
        )
        iid = tree.insert(
            "",
            "end",
            tags=(tag,),
            values=(
                row["date"],
                row["CO"],
                row["NO2"],
                row["SO2"],
                row["PM25"],
                row["PM10"],
                a,
            ),
        )
        iid_map[iid] = row

    def pick(e):
        sel = tree.selection()
        if sel:
            on_pick(iid_map[sel[0]])
            win.destroy()

    tree.bind("<ButtonRelease-1>", pick)
    sb = ttk.Scrollbar(box, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y", pady=8, padx=(0, 6))
    tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=8)
    first = tree.get_children()[0]
    tree.selection_set(first)
    tree.see(first)
    win.lift()
    win.focus_force()


# ─── Main App ─────────────────────────────────────────────────────────────────
class AirQualityApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Quan Trắc Chất Lượng Không Khí")
        self.geometry("1280x860")
        self.minsize(1100, 780)
        self.configure(fg_color="#ffffff")
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self._build_header()
        self._body = ctk.CTkFrame(self, fg_color="#f0f4fa", corner_radius=0)
        self._body.grid(row=1, column=0, sticky="nsew")
        self._body.columnconfigure(0, weight=3)   # LEFT
        self._body.columnconfigure(1, weight=27)  # CENTER
        self._body.columnconfigure(2, weight=1)   # RIGHT (nhỏ hơn)
        self._body.rowconfigure(0, weight=1)
        self._body.grid_propagate(False)
        self._live_row = None
        self._sensor_row = None
        self._live_file_mtime = None
        self._sensor_file_mtime = None
        self._station_cache = {}  # Cache du lieu da fetch cua tung tram
        self._build_body()
        self._live_row = None
        self._selected_station_name = DEFAULT_STATION
        self._fetch_and_refresh()
        self._watch_live_file()
        self._watch_sensor_file()
        self._tick()
        # Pre-fetch tat ca cac tram ngay khi khoi dong
        for sname in STATION_MAP:
            if sname != self._selected_station_name:
                self.after(2000, lambda s=sname: self._fetch_and_refresh(force_station=s, silent=True))
        # Ve lai chart sau khi window da render
        self.after(200, lambda: self._show_live())

    def _fetch_and_refresh(self, force_station=None, silent=False):
        def _bg(station_name):
            slug = STATION_MAP.get(station_name)
            row = fetch_live_data(slug)
            
            now_str = datetime.now().strftime("%H:%M")
            if row:
                # Luu vao cache
                self._station_cache[station_name] = row
                self._live_row = row
                _, col = aqi_info(row["AQI"])

                def _update():
                    # Chi cap nhat UI neu station dang chon van la station vua fetch xong
                    if self._selected_station_name == station_name:
                        if hasattr(self, "_live_badge"):
                            self._live_badge.configure(
                                text=f"\u25cf LIVE  {now_str}", text_color="#a5d6a7"
                            )
                        self._live_row_aqi_lbl.configure(
                            text=f"AQI {row['AQI']}", text_color=col
                        )
                        if self._selected_row_idx == -2:
                            row["station_name"] = station_name
                            self._update_aqi_card(self._top_refs, row)
                            # Khong cap nhat poll_val_lbls tu du lieu tram nua

                if not silent:
                    self.after(0, _update)
            else:
                if not silent:
                    self.after(
                        0,
                        lambda: hasattr(self, "_live_badge") and self._live_badge.configure(
                            text="\u25cf LIVE  L\u1ed7i k\u1ebft n\u1ed1i", text_color="#ef9a9a"
                        )
                    )

        # Loop refresh hoac fetch ngay lap tuc
        target = force_station if force_station else self._selected_station_name
        threading.Thread(target=_bg, args=(target,), daemon=True).start()
        
        if not force_station:
            self.after(60000, self._fetch_and_refresh)
    def _on_station_change(self, v):
        self._selected_station_name = v
        # Chuyen sang che do Live ngay lap tuc
        self._show_live()
        # Neu co cache thi hien thi ngay, khong phai cho API
        if v in self._station_cache:
            cached = self._station_cache[v]
            self._live_row = cached
            _, col = aqi_info(cached["AQI"])
            now_str = datetime.now().strftime("%H:%M")
            if hasattr(self, "_live_badge"):
                self._live_badge.configure(text=f"\u25cf LIVE  {now_str}", text_color="#a5d6a7")
            self._live_row_aqi_lbl.configure(text=f"AQI {cached['AQI']}", text_color=col)
            cached["station_name"] = v
            self._update_aqi_card(self._top_refs, cached)
            # Khong cap nhat poll_val_lbls tu du lieu tram nua
        else:
            # Chua co cache thi hien thi dang tai
            for lbl in self._poll_val_lbls:
                lbl.configure(text="...")
        
        # Reset text menu (de luon hien thi tieu de)
        self.after(10, lambda: self._station_menu.set("DỮ LIỆU TỪ TRẠM QUAN TRẮC"))
        # Fetch moi o background de cap nhat data moi nhat
        self._fetch_and_refresh(force_station=v)

    def _show_live(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent"); old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -3:
            self._sensor_row_frame.configure(fg_color="#f1f8e9")
        self._live_row_frame.configure(fg_color="#fff8e1")
        self._selected_row_idx = -2
        if self._live_row:
            self._update_aqi_card(self._top_refs, self._live_row)
            # Khong cap nhat poll_val_lbls tu du lieu live nua

    def _watch_live_file(self):
        path = os.path.join(BASE_DIR, "live_data.json")
        try:
            if os.path.exists(path):
                mtime = os.path.getmtime(path)
                if mtime != self._live_file_mtime:
                    self._live_file_mtime = mtime
                    with open(path, "r", encoding="utf-8") as f:
                        d = json.load(f)
                    ts = d.get("time", "")
                    try:
                        date = (
                            datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
                            .strftime("%d-%b")
                            .lstrip("0")
                        )
                    except Exception:
                        date = datetime.now().strftime("%d-%b").lstrip("0")
                    row = {
                        "date": date,
                        "CO": round(float(d.get("co", 0)), 1),
                        "NO2": round(float(d.get("no2", 0)), 1),
                        "SO2": round(float(d.get("so2", 0)), 1),
                        "PM25": round(float(d.get("pm25", 0)), 1),
                        "PM10": round(float(d.get("pm10", 0)), 1),
                        "AQI": int(d.get("aqi", 0)),
                        "live": True,
                    }
                    self._live_row = row
                    self._update_aqi_card(self._top_refs, row)
        except Exception:
            pass
        self.after(10_000, self._watch_live_file)

    def _tick(self):
        self._lbl_time.configure(text=datetime.now().strftime("%d-%b-%Y  •  %H:%M"))
        self.after(30000, self._tick)

    def _build_header(self):
        hdr = ctk.CTkFrame(self, fg_color="#1a6dc5", corner_radius=0, height=64)
        hdr.grid(row=0, column=0, sticky="ew")
        hdr.columnconfigure(1, weight=1)
        hdr.grid_propagate(False)
        ctk.CTkLabel(hdr, text="🍃", font=ctk.CTkFont(size=26)).grid(
            row=0, column=0, padx=(18, 8), pady=10
        )
        ctk.CTkLabel(
            hdr,
            text="QUAN TRẮC CHẤT LƯỢNG KHÔNG KHÍ",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color="white",
        ).grid(row=0, column=1, sticky="w")
        rh = ctk.CTkFrame(hdr, fg_color="transparent")
        rh.grid(row=0, column=2, padx=16)
        self._lbl_time = ctk.CTkLabel(
            rh,
            text="",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color="#bbdefb",
        )
        self._lbl_time.pack(anchor="e")
        loc_badge_row = ctk.CTkFrame(rh, fg_color="transparent")
        loc_badge_row.pack(anchor="e", pady=(3, 0))
        self._live_badge = ctk.CTkLabel(
            loc_badge_row,
            text="● LIVE  Đang tải...",
            font=ctk.CTkFont(family="Segoe UI", size=11),
            fg_color="#1a5ba0",
            text_color="#90caf9",
            corner_radius=8,
            padx=6,
            pady=2,
        )
        self._live_badge.pack(side="left", padx=(0, 6))
        ctk.CTkLabel(
            loc_badge_row,
            text="  📍  Hà Nội  ",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            fg_color="white",
            text_color="#1565c0",
            corner_radius=8,
            padx=4,
            pady=2,
        ).pack(side="left")

    # ── _build_body ──────────────────────────────────────────────────────────
    def _build_body(self):
        # Helper: build one AQI card, return (frame, refs)
        def _make_aqi_card(parent, title="Chỉ số AQI"):
            card = ctk.CTkFrame(parent, fg_color="white", corner_radius=16,
                                 border_width=1, border_color="#dde4f0")
            card.columnconfigure(0, weight=1)
            
            # Chia icon "bam" vao 2 goc (mau Pastel cu)
            icons = [("\U0001f33f","#e8f5e9"),("\u2b50","#e3f2fd"),("\u2600\ufe0f","#fffde7"),
                     ("\u2728","#e8eaf6"),("\U0001f331","#f1f8e9"),("\u2b50","#fce4ec")]
            for i, (em, cl) in enumerate(icons):
                # Tang corner_radius len 14 (nua chieu rong 28) de tao hinh tron mem mai
                b = ctk.CTkFrame(card, fg_color=cl, corner_radius=14, width=28, height=28)
                if i < 3: # Goc trai
                    coords = [(12, 12), (44, 12), (12, 44)]
                    bx, by = coords[i]
                    b.place(x=bx, y=by)
                else: # Goc phai
                    coords = [(12, 12), (44, 12), (12, 44)]
                    bx, by = coords[i-3]
                    b.place(relx=1.0, x=-bx, y=by, anchor="ne")
                b.pack_propagate(False)
                # Can giua tuyet doi
                ctk.CTkLabel(b, text=em, font=ctk.CTkFont(size=14), 
                             fg_color="transparent").place(relx=0.5, rely=0.5, anchor="center")

            lbl_title = ctk.CTkLabel(card, text=title,
                         font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                         text_color="#5c7a9a")
            lbl_title.pack(pady=(15, 0))
            
            # Label hien thi ten tram va thoi gian cap nhat (moi)
            lbl_info = ctk.CTkLabel(card, text="",
                                    font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
                                    text_color="#455a64")
            lbl_info.pack(pady=(0, 2))


            lbl_aqi = ctk.CTkLabel(card, text="---",
                                   font=ctk.CTkFont(family="Segoe UI", size=60, weight="bold"),
                                   text_color="#27ae60", width=180, anchor="center")
            lbl_aqi.pack(pady=(0, 0))
            lbl_status = ctk.CTkLabel(card, text="  ---  ",
                                      font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                                      text_color="white", fg_color="#27ae60", corner_radius=12,
                                      padx=10, pady=4, width=160, anchor="center")
            lbl_status.pack(pady=(0, 6))
            bar_cv = tk.Canvas(card, height=22, bg="white", highlightthickness=0, bd=0)
            bar_cv.pack(fill="x", padx=22)
            pct = [0.0]
            def draw_bar(e=None, cv=bar_cv, p=pct):
                cv.delete("all"); bw = cv.winfo_width() or 300; x = 0
                for c2, frac in GRADIENT:
                    sw = int(bw * frac); cv.create_rectangle(x, 10, x+sw, 18, fill=c2, outline=""); x += sw
                mx = int(p[0] * bw); cv.create_polygon(mx-8, 0, mx+8, 0, mx, 15, fill="#333")
            bar_cv.bind("<Configure>", draw_bar)
            leg = ctk.CTkFrame(card, fg_color="transparent")
            leg.pack(fill="x", padx=14, pady=(1, 0))
            for i, (rng, nm, lc) in enumerate([
                ("0-50","Tốt","#27ae60"),("51-100","Trung bình","#f9a825"),
                ("101-150","Kém","#e67e22"),("151-200","Xấu","#e74c3c"),
                ("201-300","Rất xấu","#8e44ad"),("301-500","Nguy hại","#6b2d3e"),
            ]):
                leg.columnconfigure(i, weight=1)
                f = ctk.CTkFrame(leg, fg_color="transparent")
                f.grid(row=0, column=i, sticky="nsew")
                ctk.CTkLabel(f, text=rng, font=ctk.CTkFont(size=12, weight="bold"), text_color=lc).pack()
                ctk.CTkLabel(f, text=nm, font=ctk.CTkFont(size=11, weight="bold"), text_color=lc).pack()
            adv_frame = ctk.CTkFrame(card, fg_color="#e8f5e9", corner_radius=8)
            adv_frame.pack(fill="x", padx=14, pady=(5, 10))
            adv_circ = ctk.CTkFrame(adv_frame, width=20, height=20, corner_radius=10, fg_color="#27ae60")
            adv_circ.pack(side="left", padx=(8, 5), pady=6); adv_circ.pack_propagate(False)
            adv_icon = ctk.CTkLabel(adv_circ, text="✔", font=ctk.CTkFont(size=10), text_color="white")
            adv_icon.place(relx=0.5, rely=0.5, anchor="center")
            atf = ctk.CTkFrame(adv_frame, fg_color="transparent")
            atf.pack(side="left", fill="x", expand=True, pady=6)
            adv_txt = ctk.CTkLabel(atf, text="", font=ctk.CTkFont(size=11, weight="bold"),
                                   text_color="#37474f", anchor="w", wraplength=420)
            adv_txt.pack(anchor="w", fill="x", expand=True)
            return card, {"lbl_title":lbl_title, "lbl_info":lbl_info, "lbl_aqi":lbl_aqi,"lbl_status":lbl_status,
                          "bar_cv":bar_cv,"pct":pct,"draw_bar":draw_bar,
                          "adv_frame":adv_frame,"adv_circ":adv_circ,
                          "adv_icon":adv_icon,"adv_txt":adv_txt}

        # col 0: LEFT – danh sach ngay
        left = ctk.CTkFrame(self._body, fg_color="white", corner_radius=14,
                            border_width=1, border_color="#e0eaf5")
        left.grid(row=0, column=0, padx=(14, 6), pady=14, sticky="nsew")
        left.columnconfigure(0, weight=1); left.rowconfigure(1, weight=1)
        lh = ctk.CTkFrame(left, fg_color="#e65100", corner_radius=8)
        lh.pack(fill="x", padx=8, pady=(8, 4))
        ctk.CTkLabel(lh, text="\U0001f525", font=ctk.CTkFont(size=12), text_color="white").pack(side="left", padx=(10,4), pady=7)
        ctk.CTkLabel(lh, text="XEM D\u1ef0 B\u00c1O CHI TI\u1ebeT",
                     font=ctk.CTkFont(size=11, weight="bold"), text_color="white").pack(side="left")
        ctk.CTkLabel(lh, text="\u203a", font=ctk.CTkFont(size=16, weight="bold"),
                     text_color="#ffcc80").pack(side="right", padx=(0,10))
        scroll = ctk.CTkScrollableFrame(left, fg_color="transparent",
                                        scrollbar_button_color="#c8d8ec",
                                        scrollbar_button_hover_color="#a0b8d8")
        scroll.pack(fill="both", expand=True, padx=4, pady=(0, 8))
        scroll.columnconfigure(0, weight=1)
        self._date_row_widgets = []
        for idx, dr in enumerate(DATA):
            _, bc = aqi_info(dr["AQI"])
            row_f = ctk.CTkFrame(scroll, fg_color="transparent", corner_radius=8, cursor="hand2")
            row_f.pack(fill="x", padx=4, pady=2); row_f.columnconfigure(1, weight=1)
            ctk.CTkLabel(row_f, text="\U0001f4cb", font=ctk.CTkFont(size=11),
                         text_color="#90a4ae").grid(row=0, column=0, padx=(6,3), pady=5)
            date_lbl = ctk.CTkLabel(row_f, text=dr["date"]+"-2026",
                                    font=ctk.CTkFont(size=11), text_color="#37474f", anchor="w")
            date_lbl.grid(row=0, column=1, sticky="w")
            ctk.CTkLabel(row_f, text=f"AQI {dr['AQI']}",
                         font=ctk.CTkFont(size=10, weight="bold"), text_color=bc,
                         anchor="e", width=54).grid(row=0, column=2, padx=(0,3))
            ctk.CTkLabel(row_f, text="\u203a", font=ctk.CTkFont(size=13, weight="bold"),
                         text_color="#aaa").grid(row=0, column=3, padx=(0,4))
            row_f.bind("<Button-1>", lambda e, r=dr: self._show(r))
            for c in row_f.winfo_children():
                c.bind("<Button-1>", lambda e, r=dr: self._show(r))
            self._date_row_widgets.append((row_f, date_lbl, dr))
        self._selected_row_idx = -1

        # col 1: CENTER – 2 AQI cards + chart
        mid = ctk.CTkFrame(self._body, fg_color="transparent")
        mid.grid(row=0, column=1, padx=(0, 6), pady=14, sticky="nsew")
        mid.columnconfigure(0, weight=1)
        mid.rowconfigure(0, weight=4)
        mid.rowconfigure(1, weight=4)
        mid.rowconfigure(2, weight=3)

        # Top AQI card (live/sensor)
        top_card, self._top_refs = _make_aqi_card(mid, title="AQI GHI NHẬN TẠI TRẠM QUAN TRẮC")
        top_card.grid(row=0, column=0, sticky="nsew", pady=(0, 5))

        # Bottom AQI card (forecast/date selected)
        bot_card, self._bot_refs = _make_aqi_card(mid, title="AQI DỰ BÁO")
        bot_card.grid(row=1, column=0, sticky="nsew", pady=(0, 5))

        # Chart card
        chart_card = ctk.CTkFrame(mid, fg_color="white", corner_radius=16,
                                  border_width=1, border_color="#dde4f0")
        chart_card.grid(row=2, column=0, sticky="nsew")
        chart_card.columnconfigure(0, weight=1); chart_card.rowconfigure(1, weight=1)
        ch_hdr = ctk.CTkFrame(chart_card, fg_color="transparent")
        ch_hdr.pack(fill="x", padx=16, pady=(10, 0))
        ctk.CTkLabel(ch_hdr,
                     text="\U0001f4c8  DỰ BÁO AQI THEO TUẦN",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="#5c7a9a").pack(expand=True)
        self._chart_cv = tk.Canvas(chart_card, bg="white", highlightthickness=0, bd=0)
        self._chart_cv.pack(fill="both", expand=True, padx=12, pady=(6, 10))
        self._chart_days = []; self._chart_cur = ""
        def _draw_chart(e=None):
            cv = self._chart_cv; days = self._chart_days; cur = self._chart_cur
            cv.delete("all"); cw = cv.winfo_width() or 400; ch = cv.winfo_height() or 140
            n = len(days)
            if not n: return
            pl, pr, pt, pb = 6, 6, 20, 26
            slot = (cw - pl - pr) / n; bw2 = max(8, slot * 0.58)
            mxq = max(d["AQI"] for d in days) * 1.18
            for i, d in enumerate(days):
                a = d["AQI"]; _, bc = aqi_info(a)
                bh = max(5, int((a/mxq)*(ch-pt-pb)))
                cx2 = pl + (i+0.5)*slot; by0 = ch-pb-bh; by1 = ch-pb
                cv.create_rectangle(cx2-bw2/2, by0, cx2+bw2/2, by1, fill=bc, outline="")
                cv.create_text(cx2, by0-3, text=str(a), fill="#333", font=("Segoe UI",9,"bold"), anchor="s")
                cv.create_text(cx2, ch-1, text=d["date"], fill="#555", font=("Segoe UI",8), anchor="s")
                if d["date"] == cur:
                    cv.create_rectangle(cx2-bw2/2-2, by0-2, cx2+bw2/2+2, by1+2, outline="#1565c0", width=2)
        self._draw_chart = _draw_chart
        self._chart_cv.bind("<Configure>", lambda e: _draw_chart())

        # col 2: RIGHT – buttons + compact pollutant cards
        right = ctk.CTkFrame(self._body, fg_color="transparent")
        right.grid(row=0, column=2, padx=(0, 14), pady=14, sticky="nsew")
        right.columnconfigure(0, weight=1)
        right.rowconfigure(2, weight=1)
        live_f = ctk.CTkFrame(right, fg_color="#fff3e0", corner_radius=8,
                              border_width=2, border_color="#ffcc80")
        live_f.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        
        # Label left
        ctk.CTkLabel(live_f, text="\U0001f4e1", font=ctk.CTkFont(size=14),
                     text_color="#e65100").pack(side="left", padx=(8, 0), pady=8)
        
        # Dropdown for stations
        self._station_menu = ctk.CTkOptionMenu(
            live_f,
            values=list(STATION_MAP.keys()),
            command=lambda v: self._on_station_change(v),
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            fg_color="#fff3e0",
            button_color="#ffb74d",
            button_hover_color="#ffa726",
            text_color="#e65100",
            dropdown_fg_color="#fffde7",
            dropdown_text_color="#e65100",
            dropdown_hover_color="#fff9c4",
            height=28,
            width=210
        )
        self._station_menu.pack(side="left", padx=(5, 5), pady=8)
        self._station_menu.set("DỮ LIỆU TỪ TRẠM QUAN TRẮC")

        self._live_row_aqi_lbl = ctk.CTkLabel(live_f, text="", font=ctk.CTkFont(size=1), text_color="#fff3e0")
        self._live_row_aqi_lbl.pack(side="left")
        self._live_row_frame = live_f
        
        # Bind clicking the frame itself to show live data
        live_f.bind("<Button-1>", lambda e: self._show_live())
        sensor_f = ctk.CTkFrame(right, fg_color="#f1f8e9", corner_radius=8,
                                border_width=2, border_color="#a5d6a7", cursor="hand2")
        sensor_f.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        ctk.CTkLabel(sensor_f, text="\u203a", font=ctk.CTkFont(size=14, weight="bold"),
                     text_color="#81c784").pack(side="right", padx=(0,8))
        ctk.CTkLabel(sensor_f, text="\U0001f50c  D\u1eee LI\u1ec6U \u0110O T\u1eea C\u1ea2M BI\u1ebeN",
                     font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"), text_color="#2e7d32").pack(side="left", padx=(8,0), pady=8)
        self._sensor_aqi_lbl = ctk.CTkLabel(sensor_f, text="", font=ctk.CTkFont(size=1), text_color="#f1f8e9")
        self._sensor_aqi_lbl.pack(side="left")
        self._sensor_status_lbl = ctk.CTkLabel(sensor_f, text="", font=ctk.CTkFont(size=1), text_color="#f1f8e9")
        self._sensor_status_lbl.pack(side="left")
        self._sensor_row_frame = sensor_f
        sensor_f.bind("<Button-1>", lambda e: self._show_sensor())
        for c in sensor_f.winfo_children(): c.bind("<Button-1>", lambda e: self._show_sensor())
        cf = ctk.CTkFrame(right, fg_color="transparent")
        cf.grid(row=2, column=0, sticky="nsew")
        cf.columnconfigure(0, weight=1)
        for ri in range(5): cf.rowconfigure(ri, weight=1)
        PBGS = ["#e8f3fd","#fff3e0","#fce4ec","#fffde7","#e8f5e9"]
        PBDS = ["#b3d4f5","#ffcc80","#f48fb1","#fff176","#a5d6a7"]
        self._poll_val_lbls = []
        self._poll_time_lbls = []
        for ri, (name, sub, key, unit, ico, icon_col, bg) in enumerate(POLL_CARDS):
            card = ctk.CTkFrame(cf, fg_color=PBGS[ri], corner_radius=12,
                                border_width=1, border_color=PBDS[ri])
            card.grid(row=ri, column=0, pady=(0, 5), sticky="nsew")
            card.columnconfigure(0, weight=1)
            # Ten chat
            ctk.CTkLabel(card, text=name,
                         font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
                         text_color=icon_col, anchor="center").pack(pady=(6, 0))
            # Sub
            ctk.CTkLabel(card, text=sub,
                         font=ctk.CTkFont(size=11, weight="bold"), text_color="#78909c",
                         anchor="center").pack()
            # Gia tri
            val_lbl = ctk.CTkLabel(card, text="--",
                                   font=ctk.CTkFont(family="Segoe UI", size=20, weight="bold"),
                                   text_color=icon_col, anchor="center")
            val_lbl.pack(pady=(2, 8))
            self._poll_val_lbls.append(val_lbl)
            # Placeholder cho poll_time_lbls de khong loi index
            self._poll_time_lbls.append(val_lbl)

    def _update_aqi_card(self, refs, row):
        aqi = row["AQI"]; lbl, col = aqi_info(aqi); pct = aqi_to_pct(aqi)
        icon, icol, boldw, plainw = ADVICE.get(lbl, ("\u2714","#27ae60","OK",""))
        refs["lbl_aqi"].configure(text=str(aqi), text_color=col)
        refs["lbl_status"].configure(text=f"  {lbl}  ", fg_color=col)
        refs["pct"][0] = pct; refs["draw_bar"]()
        adv_bg = LEVEL_LIGHT.get(icol, "#fffff0")
        refs["adv_frame"].configure(fg_color=adv_bg)
        refs["adv_circ"].configure(fg_color=icol)
        refs["adv_icon"].configure(text=icon)
        refs["adv_txt"].configure(text=f"{boldw}  {plainw}")
        
        # Cap nhat thong tin phu (ten tram/thoi gian)
        if "lbl_info" in refs:
            if row.get("live"):
                sname = row.get("station_name", self._selected_station_name)
                tago = get_time_ago(row.get("raw_time"))
                refs["lbl_info"].configure(text=f"{sname}  •  {tago}")
                refs["lbl_title"].configure(text="AQI GHI NHẬN TẠI TRẠM QUAN TRẮC")
            elif row.get("sensor"):
                refs["lbl_info"].configure(text="Cảm biến hiện tại")
                refs["lbl_title"].configure(text="DỮ LIỆU ĐO TỪ CẢM BIẾN")
            else:
                # Day la phan du bao ngay chon tu danh sach
                d_str = row.get("date", "")
                try:
                    # Chuyen "27-Apr" thanh "27/04/2026"
                    dt = datetime.strptime(d_str + "-2026", "%d-%b-%Y")
                    f_date = dt.strftime("%d/%m/%Y")
                except:
                    f_date = d_str
                refs["lbl_info"].configure(text=f_date)
                refs["lbl_title"].configure(text="AQI DỰ BÁO")

    def _show_sensor(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent"); old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -2:
            self._live_row_frame.configure(fg_color="#fff3e0")
        self._sensor_row_frame.configure(fg_color="#c8e6c9")
        self._selected_row_idx = -3
        if self._sensor_row:
            self._update_aqi_card(self._top_refs, self._sensor_row)
            for ri, (_n, _s, key, _u, _i, _ic, _bg) in enumerate(POLL_CARDS):
                self._poll_val_lbls[ri].configure(text=str(self._sensor_row[key]))

    # ── _watch_sensor_file
    def _watch_sensor_file(self):
        path = os.path.join(BASE_DIR, "sensor_data.json")
        try:
            if os.path.exists(path):
                mtime = os.path.getmtime(path)
                if mtime != self._sensor_file_mtime:
                    self._sensor_file_mtime = mtime
                    with open(path, "r", encoding="utf-8") as f:
                        d = json.load(f)
                    # H\u1ed7 tr\u1ee3 c\u1ea3 2 format: aqi_pm25 (m\u1edbi) ho\u1eb7c pm25 (c\u0169)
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
                    srow = {
                        "date": "C\u1ea3m bi\u1ebfn",
                        "PM25": pm25_v,
                        "PM10": pm10_v,
                        "CO":   co_v,
                        "NO2":  no2_v,
                        "SO2":  so2_v,
                        "AQI":  aqi_total,
                        "sensor": True,
                    }
                    self._sensor_row = srow
                    _, col = aqi_info(aqi_total)
                    self._sensor_aqi_lbl.configure(
                        text=f"AQI {aqi_total}", text_color=col
                    )
                    self._sensor_status_lbl.configure(text="")
                    if self._selected_row_idx == -3:
                        self._update_aqi_card(self._top_refs, srow)
                    
                    # Luon cap nhat cac o o nhiem ben phai tu cam bien
                    for ri, (_n, _s, key, _u, _i, _ic, _bg) in enumerate(POLL_CARDS):
                        self._poll_val_lbls[ri].configure(text=str(srow[key]))
        except Exception:
            pass
        self.after(2000, self._watch_sensor_file)

    def _show(self, row):
        # Bottom card: AQI du bao theo ngay duoc chon
        self._update_aqi_card(self._bot_refs, row)
        if not row.get("live") and not row.get("sensor"):
            ci = next((i for i, d in enumerate(DATA) if d["date"] == row["date"]), 0)
            self._chart_days = DATA[ci:ci+6]; self._chart_cur = row["date"]
            self._draw_chart()
        # Khong cap nhat pollutant cards (chi cap nhat khi click tram/cam bien)
        if row.get("live") or row.get("sensor"): return
        new_idx = next((i for i, (rf, dl, dr) in enumerate(self._date_row_widgets) if dr["date"] == row["date"]), -1)
        if new_idx >= 0:
            if self._selected_row_idx == -2: self._live_row_frame.configure(fg_color="#fff3e0")
            if self._selected_row_idx == -3: self._sensor_row_frame.configure(fg_color="#f1f8e9")
        if self._selected_row_idx >= 0 and self._selected_row_idx != new_idx:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent"); old_lbl.configure(text_color="#37474f")
        if new_idx >= 0:
            new_f, new_lbl, _ = self._date_row_widgets[new_idx]
            new_f.configure(fg_color="#eef4ff"); new_lbl.configure(text_color="#1565c0")
            self._selected_row_idx = new_idx



if __name__ == "__main__":
    app = AirQualityApp()
    app.mainloop()
