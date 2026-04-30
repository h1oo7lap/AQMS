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
API_URL = f"https://api.waqi.info/feed/vietnam/ha-noi/chi-cuc-bvmt/?token={API_KEY}"

def fetch_live_data():
    try:
        resp = requests.get(API_URL, timeout=8)
        d    = resp.json()
        if d.get("status") != "ok":
            return None
        info = d["data"]
        iaqi = info.get("iaqi", {})
        def iaqi_val(k):
            return round(float(iaqi[k]["v"]), 1) if k in iaqi else 0.0
        pm25 = iaqi_val("pm25"); pm10 = iaqi_val("pm10")
        co   = iaqi_val("co");   no2  = iaqi_val("no2"); so2 = iaqi_val("so2")
        ts = info["time"]["s"]
        try:
            date = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").strftime("%d-%b").lstrip("0")
        except Exception:
            date = datetime.now().strftime("%d-%b").lstrip("0")
        return {"date":date,"CO":co,"NO2":no2,"SO2":so2,"PM25":pm25,"PM10":pm10,
                "AQI":int(info["aqi"]),"live":True}
    except Exception:
        return None

# ─── DATA ─────────────────────────────────────────────────────────────────────
DATA = [
    {"date":"22-Mar","CO":11.5,"NO2": 6.3,"SO2": 5.6,"PM25": 37,"PM10": 68,"AQI": 68},
    {"date":"23-Mar","CO":10.0,"NO2": 7.0,"SO2": 8.3,"PM25": 47,"PM10": 67,"AQI": 67},
    {"date":"24-Mar","CO": 9.9,"NO2": 5.2,"SO2": 5.9,"PM25": 89,"PM10":157,"AQI":157},
    {"date":"25-Mar","CO": 8.7,"NO2": 9.0,"SO2": 2.6,"PM25": 67,"PM10": 77,"AQI": 77},
    {"date":"26-Mar","CO":13.0,"NO2": 6.0,"SO2":22.0,"PM25": 93,"PM10": 69,"AQI": 93},
    {"date":"27-Mar","CO":15.0,"NO2": 7.8,"SO2":23.7,"PM25":126,"PM10": 62,"AQI":126},
    {"date":"28-Mar","CO": 4.0,"NO2": 3.2,"SO2":17.0,"PM25":142,"PM10": 59,"AQI":142},
    {"date":"29-Mar","CO": 6.0,"NO2":21.0,"SO2":10.9,"PM25": 43,"PM10": 79,"AQI": 79},
    {"date":"30-Mar","CO": 7.3,"NO2":20.0,"SO2":11.0,"PM25": 66,"PM10": 84,"AQI": 84},
    {"date":"31-Mar","CO": 9.0,"NO2":47.0,"SO2":32.1,"PM25": 39,"PM10": 69,"AQI": 69},
    {"date": "1-Apr","CO":30.0,"NO2":32.0,"SO2":29.0,"PM25":109,"PM10":120,"AQI":120},
    {"date": "2-Apr","CO":23.0,"NO2": 7.0,"SO2": 3.1,"PM25":127,"PM10": 69,"AQI":127},
    {"date": "3-Apr","CO":17.0,"NO2": 9.0,"SO2": 6.7,"PM25":189,"PM10": 59,"AQI":189},
    {"date": "4-Apr","CO": 6.0,"NO2": 5.7,"SO2":44.5,"PM25": 48,"PM10": 99,"AQI": 99},
    {"date": "5-Apr","CO": 7.0,"NO2": 2.9,"SO2": 6.4,"PM25":167,"PM10": 94,"AQI":167},
    {"date": "6-Apr","CO": 9.0,"NO2": 4.8,"SO2": 7.3,"PM25": 54,"PM10": 67,"AQI": 67},
    {"date": "7-Apr","CO":16.0,"NO2": 6.9,"SO2": 9.5,"PM25": 78,"PM10":157,"AQI":157},
    {"date": "8-Apr","CO":45.0,"NO2":31.0,"SO2":10.0,"PM25": 49,"PM10": 77,"AQI": 77},
    {"date": "9-Apr","CO": 8.0,"NO2": 6.3,"SO2": 5.8,"PM25": 69,"PM10": 69,"AQI": 69},
    {"date":"10-Apr","CO":18.0,"NO2": 8.6,"SO2":26.5,"PM25": 45,"PM10": 62,"AQI": 62},
    {"date":"11-Apr","CO": 5.5,"NO2": 9.4,"SO2":17.7,"PM25":112,"PM10": 59,"AQI":112},
    {"date":"12-Apr","CO": 4.9,"NO2": 6.3,"SO2":18.3,"PM25":127,"PM10": 79,"AQI":127},
    {"date":"13-Apr","CO":12.0,"NO2":10.0,"SO2":31.4,"PM25": 34,"PM10": 84,"AQI": 84},
    {"date":"14-Apr","CO": 3.8,"NO2": 4.0,"SO2":26.6,"PM25": 37,"PM10": 69,"AQI": 69},
    {"date":"15-Apr","CO": 8.5,"NO2":10.7,"SO2":33.0,"PM25": 45,"PM10":120,"AQI":120},
    {"date":"16-Apr","CO":22.0,"NO2":16.7,"SO2":28.4,"PM25": 68,"PM10": 69,"AQI": 69},
    {"date":"17-Apr","CO":21.0,"NO2":14.3,"SO2":33.2,"PM25": 62,"PM10": 59,"AQI": 62},
    {"date":"18-Apr","CO":34.0,"NO2": 6.9,"SO2":26.4,"PM25": 88,"PM10": 99,"AQI": 99},
    {"date":"19-Apr","CO":28.0,"NO2": 7.2,"SO2":28.4,"PM25": 75,"PM10": 94,"AQI": 94},
    {"date":"20-Apr","CO":15.0,"NO2": 5.3,"SO2":29.4,"PM25": 29,"PM10": 68,"AQI": 68},
]

# ─── AQI / POLL helpers ───────────────────────────────────────────────────────
LEVELS = [
    (50,  "Tốt",       "#27ae60"),
    (100, "Trung bình","#f9a825"),
    (150, "Kém",       "#e67e22"),
    (200, "Xấu",       "#e74c3c"),
    (300, "Rất xấu",   "#8e44ad"),
    (500, "Nguy hại",  "#6b2d3e"),
]
ADVICE = {
    "Tốt":       ("✔","#27ae60","Không khí trong lành.","Thích hợp cho mọi hoạt động ngoài trời."),
    "Trung bình":("✔","#f9a825","Không khí ở mức trung bình.","Nên đeo khẩu trang khi ra ngoài."),
    "Kém":       ("⚠","#e67e22","Không khí kém.","Hạn chế ở ngoài, đặc biệt khi có bệnh hô hấp."),
    "Xấu":       ("⚠","#e74c3c","Không khí ô nhiễm!","Hạn chế ra ngoài, dùng máy lọc không khí."),
    "Rất xấu":  ("⚠","#8e44ad","Không khí cực tệ.","Không nên ra ngoài."),
    "Nguy hại": ("🚨","#c62828","NGUY HIỂM!","Ở trong nhà tuyệt đối."),
}
GRADIENT = [("#27ae60",.17),("#f9a825",.17),("#e67e22",.17),
            ("#e74c3c",.17),("#8e44ad",.16),("#6b2d3e",.16)]
AQI_RANGES = [(0,50),(50,100),(100,150),(150,200),(200,300),(300,500)]

POLL_LEVELS = {
    "PM25":[(25,"Tốt","#27ae60"),(50,"Trung bình","#f9a825"),
            (80,"Kém","#e67e22"),(150,"Xấu","#e74c3c"),(500,"Rất xấu","#8e44ad")],
    "PM10":[(50,"Tốt","#27ae60"),(100,"Trung bình","#f9a825"),
            (150,"Kém","#e67e22"),(200,"Xấu","#e74c3c"),(500,"Rất xấu","#8e44ad")],
    "NO2": [(53,"Tốt","#27ae60"),(100,"Trung bình","#f9a825"),
            (200,"Kém","#e67e22"),(400,"Xấu","#e74c3c"),(1000,"Rất xấu","#8e44ad")],
    "SO2": [(35,"Tốt","#27ae60"),(75,"Trung bình","#f9a825"),
            (185,"Kém","#e67e22"),(304,"Xấu","#e74c3c"),(500,"Rất xấu","#8e44ad")],
    "CO":  [(4,"Tốt","#27ae60"),(9,"Trung bình","#f9a825"),
            (12,"Kém","#e67e22"),(15,"Xấu","#e74c3c"),(50,"Rất xấu","#8e44ad")],
}
POLL_CARDS = [
    ("PM2.5","Bụi mịn", "PM25","µg/m³","💧","#1565c0","#e8f3fd"),
    ("PM10", "Bụi thô", "PM10","µg/m³","🌫","#e65100","#fff3e0"),
    ("NO2",  "Khí NO₂", "NO2", "ppb",  "🚗","#c62828","#fce4ec"),
    ("SO2",  "Khí SO₂", "SO2", "ppb",  "🏭","#f57f17","#fff8e1"),
    ("CO",   "Khí CO",  "CO",  "ppb",  "💨","#2e7d32","#e8f5e9"),
]
LEVEL_LIGHT = {
    "#27ae60":"#e8f5e9","#f9a825":"#fffde7","#e67e22":"#fff3e0",
    "#e74c3c":"#ffebee","#8e44ad":"#f3e5f5","#6b2d3e":"#fce4ec",
}

def aqi_to_pct(aqi):
    for i,(lo,hi) in enumerate(AQI_RANGES):
        if aqi<=hi:
            return (i+max(0.0,min(1.0,(aqi-lo)/(hi-lo))))/len(AQI_RANGES)
    return 1.0

def aqi_info(aqi):
    for lim,lbl,col in LEVELS:
        if aqi<=lim: return lbl,col
    return "Nguy hại","#6b2d3e"

def poll_level(key, val):
    for lim,lbl,col in POLL_LEVELS.get(key,[]):
        if val<=lim: return lbl,col
    return "Rất xấu","#8e44ad"

def top_pollutant(row):
    norms = {
        "PM2.5":(row["PM25"],"µg/m³",row["PM25"]/150),
        "PM10": (row["PM10"],"µg/m³",row["PM10"]/250),
        "NO2":  (row["NO2"], "ppb",  row["NO2"]/200),
        "SO2":  (row["SO2"], "ppb",  row["SO2"]/300),
        "CO":   (row["CO"],  "ppb",  row["CO"]/50),
    }
    best=max(norms, key=lambda k: norms[k][2])
    val,unit,_=norms[best]
    return best,val,unit

# ─── History popup ────────────────────────────────────────────────────────────
_STYLE=False
def _tree_style():
    global _STYLE
    if _STYLE: return
    s=ttk.Style(); s.theme_use("clam")
    s.configure("AQ.Treeview",background="#fafcff",foreground="#1a237e",
                fieldbackground="#fafcff",rowheight=30,font=("Segoe UI",10),borderwidth=0)
    s.configure("AQ.Treeview.Heading",background="#dce8fb",foreground="#1565c0",
                font=("Segoe UI",10,"bold"),relief="flat")
    s.map("AQ.Treeview",background=[("selected","#bbdefb")],
          foreground=[("selected","#0d47a1")])
    _STYLE=True

def open_history(parent, on_pick):
    _tree_style()
    win=ctk.CTkToplevel(parent); win.title("Lịch sử 30 ngày")
    win.geometry("700x580"); win.grab_set()
    ctk.CTkLabel(win,text="📅  Dữ liệu 30 ngày  –  click để xem chi tiết",
                 font=ctk.CTkFont(size=14,weight="bold"),
                 text_color="#1565c0").pack(pady=(16,8))
    box=ctk.CTkFrame(win,corner_radius=10,fg_color="#f5f8ff",
                     border_width=1,border_color="#dce8fb")
    box.pack(fill="both",expand=True,padx=16,pady=(0,16))
    cols=("Ngày","CO","NO2","SO2","PM2.5","PM10","AQI"); widths=(84,56,56,60,64,64,58)
    tree=ttk.Treeview(box,columns=cols,show="headings",
                      style="AQ.Treeview",selectmode="browse")
    for c,w in zip(cols,widths):
        tree.heading(c,text=c); tree.column(c,width=w,anchor="center",stretch=False)
    TC={"today":"#fff59d","good":"#e8f5e9","mod":"#fffde7",
        "sens":"#fff3e0","bad":"#ffebee","vbad":"#f3e5f5","haz":"#fce4ec"}
    for t,bg in TC.items():
        tree.tag_configure(t,background=bg,
                           foreground="#4e342e" if t=="today" else "#1a237e")
    iid_map={}
    for i,row in enumerate(DATA):
        a=row["AQI"]
        tag=("today" if i==0 else "good" if a<=50 else "mod" if a<=100
             else "sens" if a<=150 else "bad" if a<=200 else "vbad" if a<=300 else "haz")
        iid=tree.insert("","end",tags=(tag,),
            values=(row["date"],row["CO"],row["NO2"],row["SO2"],row["PM25"],row["PM10"],a))
        iid_map[iid]=row
    def pick(e):
        sel=tree.selection()
        if sel: on_pick(iid_map[sel[0]]); win.destroy()
    tree.bind("<ButtonRelease-1>",pick)
    sb=ttk.Scrollbar(box,orient="vertical",command=tree.yview)
    tree.configure(yscrollcommand=sb.set)
    sb.pack(side="right",fill="y",pady=8,padx=(0,6))
    tree.pack(side="left",fill="both",expand=True,padx=(8,0),pady=8)
    first=tree.get_children()[0]; tree.selection_set(first); tree.see(first)
    win.lift(); win.focus_force()

# ─── Main App ─────────────────────────────────────────────────────────────────
class AirQualityApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Quan Trắc Chất Lượng Không Khí")
        self.geometry("1200x840"); self.minsize(1000,760)
        self.configure(fg_color="#ffffff")
        self.columnconfigure(0,weight=1); self.rowconfigure(1,weight=1)
        self._build_header()
        self._body=ctk.CTkFrame(self,fg_color="#f0f4fa",corner_radius=0)
        self._body.grid(row=1,column=0,sticky="nsew")
        self._body.columnconfigure(0,weight=7)
        self._body.columnconfigure(1,weight=2)
        self._body.columnconfigure(2,weight=1)
        self._body.rowconfigure(0,weight=1)
        self._body.grid_propagate(False)
        self._live_row = None
        self._sensor_row = None
        self._live_file_mtime = None
        self._sensor_file_mtime = None
        self._build_body()
        self._show(DATA[0])
        self._tick()
        self._fetch_and_refresh()
        self._watch_live_file()
        self._watch_sensor_file()

    def _fetch_and_refresh(self):
        def _bg():
            row = fetch_live_data()
            now_str = datetime.now().strftime("%H:%M")
            if row:
                self._live_row = row
                lbl, col = aqi_info(row["AQI"])
                def _update():
                    self._live_badge.configure(
                        text=f"\u25cf LIVE  {now_str}",
                        text_color="#a5d6a7")
                    self._live_row_aqi_lbl.configure(
                        text=f"AQI {row['AQI']}", text_color=col)
                    self._live_row_time_lbl.configure(
                        text=f"Cập nhật {now_str}")
                    if self._selected_row_idx == -2:
                        self._show(row)
                self.after(0, _update)
            else:
                self.after(0, lambda: self._live_badge.configure(
                    text="\u25cf LIVE  Lỗi kết nối", text_color="#ef9a9a"))
            self.after(300_000, self._fetch_and_refresh)
        threading.Thread(target=_bg, daemon=True).start()

    def _show_live(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent")
            old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -3:
            self._sensor_row_frame.configure(fg_color="#f1f8e9")
        self._live_row_frame.configure(fg_color="#fff8e1")
        self._selected_row_idx = -2
        if self._live_row:
            self._show(self._live_row)

    def _watch_live_file(self):
        path = os.path.join(BASE_DIR, "live_data.json")
        try:
            if os.path.exists(path):
                mtime = os.path.getmtime(path)
                if mtime != self._live_file_mtime:
                    self._live_file_mtime = mtime
                    with open(path, "r", encoding="utf-8") as f:
                        d = json.load(f)
                    ts  = d.get("time", "")
                    try:
                        date = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").strftime("%d-%b").lstrip("0")
                    except Exception:
                        date = datetime.now().strftime("%d-%b").lstrip("0")
                    row = {
                        "date" : date,
                        "CO"   : round(float(d.get("co",   0)), 1),
                        "NO2"  : round(float(d.get("no2",  0)), 1),
                        "SO2"  : round(float(d.get("so2",  0)), 1),
                        "PM25" : round(float(d.get("pm25", 0)), 1),
                        "PM10" : round(float(d.get("pm10", 0)), 1),
                        "AQI"  : int(d.get("aqi", 0)),
                        "live" : True,
                    }
                    self._live_row = row
                    self._show(row)
        except Exception:
            pass
        self.after(10_000, self._watch_live_file)

    def _tick(self):
        self._lbl_time.configure(text=datetime.now().strftime("%d-%b-%Y  •  %H:%M"))
        self.after(30000,self._tick)

    def _build_header(self):
        hdr=ctk.CTkFrame(self,fg_color="#1a6dc5",corner_radius=0,height=64)
        hdr.grid(row=0,column=0,sticky="ew"); hdr.columnconfigure(1,weight=1)
        hdr.grid_propagate(False)
        ctk.CTkLabel(hdr,text="🍃",font=ctk.CTkFont(size=26)
                     ).grid(row=0,column=0,padx=(18,8),pady=10)
        ctk.CTkLabel(hdr,text="QUAN TRẮC CHẤT LƯỢNG KHÔNG KHÍ",
                     font=ctk.CTkFont(family="Segoe UI",size=18,weight="bold"),
                     text_color="white").grid(row=0,column=1,sticky="w")
        rh=ctk.CTkFrame(hdr,fg_color="transparent"); rh.grid(row=0,column=2,padx=16)
        self._lbl_time=ctk.CTkLabel(rh,text="",
            font=ctk.CTkFont(family="Segoe UI",size=13),text_color="#bbdefb")
        self._lbl_time.pack(anchor="e")
        loc_badge_row=ctk.CTkFrame(rh,fg_color="transparent"); loc_badge_row.pack(anchor="e",pady=(3,0))
        self._live_badge=ctk.CTkLabel(loc_badge_row,text="\u25cf LIVE  Đang tải...",
            font=ctk.CTkFont(family="Segoe UI",size=11),
            fg_color="#1a5ba0",text_color="#90caf9",corner_radius=8,padx=6,pady=2)
        self._live_badge.pack(side="left",padx=(0,6))
        ctk.CTkLabel(loc_badge_row,text="  📍  Hà Nội  ",
            font=ctk.CTkFont(family="Segoe UI",size=12,weight="bold"),
            fg_color="white",text_color="#1565c0",corner_radius=8,padx=4,pady=2
        ).pack(side="left")

    # ── _build_body ──────────────────────────────────────────────────────────
    def _build_body(self):
        # ═══ LEFT CARD ═══════════════════════════════════════════════════════
        lcard=ctk.CTkFrame(self._body,fg_color="white",corner_radius=16,
                           border_width=1,border_color="#dde4f0")
        lcard.grid(row=0,column=0,padx=(14,6),pady=14,sticky="nsew")
        lcard.columnconfigure(0,weight=1)

        stk=ctk.CTkFrame(lcard,fg_color="transparent"); stk.pack(pady=(18,0))
        for emoji,color in [("🌿","#e8f5e9"),("💨","#e3f2fd"),("☀️","#fffde7"),
                            ("🌬","#e8eaf6"),("🌱","#f1f8e9"),("✨","#fce4ec")]:
            b=ctk.CTkFrame(stk,fg_color=color,corner_radius=14,width=38,height=38)
            b.pack(side="left",padx=4); b.pack_propagate(False)
            ctk.CTkLabel(b,text=emoji,font=ctk.CTkFont(size=18)).place(relx=.5,rely=.5,anchor="center")

        ctk.CTkLabel(lcard,text="Chỉ số AQI",
            font=ctk.CTkFont(family="Segoe UI",size=15,weight="bold"),
            text_color="#5c7a9a").pack(pady=(12,0))

        self._lbl_aqi=ctk.CTkLabel(lcard,text="---",
            font=ctk.CTkFont(family="Segoe UI",size=80,weight="bold"),
            text_color="#27ae60",width=240,anchor="center")
        self._lbl_aqi.pack(pady=(2,0))

        self._lbl_status=ctk.CTkLabel(lcard,text="  Trung bình  ",
            font=ctk.CTkFont(family="Segoe UI",size=17,weight="bold"),
            text_color="white",fg_color="#27ae60",corner_radius=14,padx=12,pady=6,
            width=200,anchor="center")
        self._lbl_status.pack(pady=(2,12))

        self._bar_cv=tk.Canvas(lcard,height=20,bg="white",highlightthickness=0,bd=0)
        self._bar_cv.pack(fill="x",padx=24)
        self._bar_pct=0.0
        def _draw_bar(e=None):
            cv=self._bar_cv; p=self._bar_pct
            cv.delete("all"); bw=cv.winfo_width() or 360; x=0
            for c2,frac in GRADIENT:
                sw=int(bw*frac); cv.create_rectangle(x,6,x+sw,18,fill=c2,outline=""); x+=sw
            mx=int(p*bw); cv.create_polygon(mx-6,2,mx+6,2,mx,14,fill="#222")
        self._draw_bar=_draw_bar
        self._bar_cv.bind("<Configure>",lambda e: _draw_bar())

        leg=ctk.CTkFrame(lcard,fg_color="transparent"); leg.pack(fill="x",padx=16,pady=(4,0))
        for i,(rng,nm,lc) in enumerate([("0-50","Tốt","#27ae60"),("51-100","Trung bình","#f9a825"),
            ("101-150","Kém","#e67e22"),("151-200","Xấu","#e74c3c"),
            ("201-300","Rất xấu","#8e44ad"),("301-500","Nguy hại","#6b2d3e")]):
            leg.columnconfigure(i,weight=1)
            f=ctk.CTkFrame(leg,fg_color="transparent"); f.grid(row=0,column=i,sticky="nsew",pady=2)
            ctk.CTkLabel(f,text=rng,font=ctk.CTkFont(size=13,weight="bold"),text_color=lc).pack()
            ctk.CTkLabel(f,text=nm, font=ctk.CTkFont(size=13),text_color=lc).pack()

        self._adv_frame=ctk.CTkFrame(lcard,fg_color="#e8f5e9",corner_radius=10)
        self._adv_frame.pack(fill="x",padx=16,pady=(10,4))
        self._adv_circ=ctk.CTkFrame(self._adv_frame,width=26,height=26,corner_radius=13,fg_color="#27ae60")
        self._adv_circ.pack(side="left",padx=(10,6),pady=8); self._adv_circ.pack_propagate(False)
        self._adv_icon=ctk.CTkLabel(self._adv_circ,text="✔",font=ctk.CTkFont(size=12),text_color="white")
        self._adv_icon.place(relx=.5,rely=.5,anchor="center")
        _atxt=ctk.CTkFrame(self._adv_frame,fg_color="transparent")
        _atxt.pack(side="left",fill="x",expand=True,pady=8)
        self._adv_txt=ctk.CTkLabel(_atxt,text="",
            font=ctk.CTkFont(size=13,weight="bold"),text_color="#37474f",anchor="w",
            wraplength=760)
        self._adv_txt.pack(anchor="w",fill="x",expand=True)

        ctk.CTkLabel(lcard,text="📈  Dự báo AQI theo tuần",
            font=ctk.CTkFont(size=15,weight="bold"),text_color="#5c7a9a"
        ).pack(pady=(35,0))
        self._chart_cv=tk.Canvas(lcard,height=200,bg="white",highlightthickness=0,bd=0)
        self._chart_cv.pack(fill="x",padx=16,pady=(16,10))
        self._chart_days=[]; self._chart_cur=""
        def _draw_chart(e=None):
            cv=self._chart_cv; days=self._chart_days; cur=self._chart_cur
            cv.delete("all"); cw=cv.winfo_width() or 360; ch=cv.winfo_height() or 200
            n=len(days)
            if not n: return
            pl,pr,pt,pb=6,6,18,28; slot=(cw-pl-pr)/n; bw2=max(6,slot*0.6)
            mxq=max(d["AQI"] for d in days)*1.15
            for i,d in enumerate(days):
                a=d["AQI"]; _,bc=aqi_info(a)
                bh=max(4,int((a/mxq)*(ch-pt-pb)))
                cx2=pl+(i+.5)*slot; by0=ch-pb-bh; by1=ch-pb
                cv.create_rectangle(cx2-bw2/2,by0,cx2+bw2/2,by1,fill=bc,outline="")
                cv.create_text(cx2,by0-3,text=str(a),fill="#333",
                               font=("Segoe UI",10,"bold"),anchor="s")
                cv.create_text(cx2,ch-2,text=d["date"],fill="#555",
                               font=("Segoe UI",9),anchor="s")
                if d["date"]==cur:
                    cv.create_rectangle(cx2-bw2/2-2,by0-2,cx2+bw2/2+2,by1+2,
                                        outline="#1565c0",width=2)
        self._draw_chart=_draw_chart
        self._chart_cv.bind("<Configure>",lambda e: _draw_chart())

        bot_stk=ctk.CTkFrame(lcard,fg_color="transparent"); bot_stk.pack(pady=(4,16))
        for emoji,color in [("🌤️","#fff8e1"),("🍃","#e8f5e9"),("💧","#e3f2fd"),
                            ("🌈","#fce4ec"),("⭐","#fffde7"),("🌺","#f3e5f5")]:
            b=ctk.CTkFrame(bot_stk,fg_color=color,corner_radius=14,width=36,height=36)
            b.pack(side="left",padx=4); b.pack_propagate(False)
            ctk.CTkLabel(b,text=emoji,font=ctk.CTkFont(size=17)).place(relx=.5,rely=.5,anchor="center")

        # ═══ MIDDLE: 5 pollutant cards ═══════════════════════════════════════
        mid=ctk.CTkFrame(self._body,fg_color="transparent")
        mid.grid(row=0,column=1,padx=(0,6),pady=14,sticky="nsew")
        mid.columnconfigure(0,weight=1)
        for ri in range(5): mid.rowconfigure(ri,weight=1)

        PASTEL_BG    = ["#e8f3fd","#fff3e0","#fce4ec","#fffde7","#e8f5e9"]
        PASTEL_BORDER= ["#b3d4f5","#ffcc80","#f48fb1","#fff176","#a5d6a7"]

        self._poll_val_lbls=[]
        for ri,(name,sub,key,unit,ico,icon_col,bg) in enumerate(POLL_CARDS):
            card=ctk.CTkFrame(mid,fg_color=PASTEL_BG[ri],corner_radius=14,
                              border_width=2,border_color=PASTEL_BORDER[ri])
            card.grid(row=ri,column=0,padx=0,pady=(0,6),sticky="nsew")
            card.columnconfigure(0,weight=1)
            ic_row=ctk.CTkFrame(card,fg_color="transparent"); ic_row.pack(pady=(7,0))
            ic_f=ctk.CTkFrame(ic_row,width=32,height=32,corner_radius=16,fg_color=bg)
            ic_f.pack(); ic_f.pack_propagate(False)
            ctk.CTkLabel(ic_f,text=ico,font=ctk.CTkFont(size=15)).place(relx=.5,rely=.5,anchor="center")
            ctk.CTkLabel(card,text=name,
                font=ctk.CTkFont(family="Segoe UI",size=15,weight="bold"),
                text_color=icon_col).pack()
            ctk.CTkLabel(card,text=sub,font=ctk.CTkFont(size=11),text_color="#90a4ae").pack()
            # Giá trị – chỉ số, không đơn vị, căn giữa
            val_lbl=ctk.CTkLabel(card,text="--",
                font=ctk.CTkFont(family="Segoe UI",size=26,weight="bold"),
                text_color=icon_col,anchor="center")
            val_lbl.pack(pady=(2,8))
            self._poll_val_lbls.append(val_lbl)

        # ═══ RIGHT: scrollable list ═══════════════════════════════════════════
        right=ctk.CTkFrame(self._body,fg_color="white",corner_radius=14,
                           border_width=1,border_color="#e0eaf5")
        right.grid(row=0,column=2,padx=(0,14),pady=14,sticky="nsew")
        right.columnconfigure(0,weight=1)
        right.rowconfigure(0,weight=1)

        scroll=ctk.CTkScrollableFrame(right,fg_color="transparent",
                                      scrollbar_button_color="#c8d8ec",
                                      scrollbar_button_hover_color="#a0b8d8")
        scroll.grid(row=0,column=0,sticky="nsew",padx=4,pady=(4,8))
        scroll.columnconfigure(0,weight=1)

        # ─── HÀNG LIVE (Trạm quan trắc) ──────────────────────────────────────
        live_f=ctk.CTkFrame(scroll,fg_color="#fff3e0",corner_radius=8,
                            border_width=2,border_color="#ffcc80",cursor="hand2")
        live_f.pack(fill="x",padx=4,pady=(0,4))
        ctk.CTkLabel(live_f,text="›",font=ctk.CTkFont(size=16,weight="bold"),
            text_color="#ffb74d").pack(side="right",padx=(0,10))
        ctk.CTkLabel(live_f,text="🔴  DỮ LIỆU TỪ TRẠM QUAN TRẮC",
            font=ctk.CTkFont(size=12,weight="bold"),text_color="#e65100"
            ).pack(side="left",padx=(10,0),pady=7)
        self._live_row_aqi_lbl=ctk.CTkLabel(live_f,text="",font=ctk.CTkFont(size=1),text_color="#fff3e0")
        self._live_row_aqi_lbl.pack(side="left")
        self._live_row_time_lbl=ctk.CTkLabel(live_f,text="",font=ctk.CTkFont(size=1),text_color="#fff3e0")
        self._live_row_time_lbl.pack(side="left")
        self._live_row_frame=live_f
        live_f.bind("<Button-1>",lambda e: self._show_live())
        for c in live_f.winfo_children():
            c.bind("<Button-1>",lambda e: self._show_live())

        # ─── HÀNG SENSOR (Cảm biến) ──────────────────────────────────────────
        sensor_f=ctk.CTkFrame(scroll,fg_color="#f1f8e9",corner_radius=8,
                              border_width=2,border_color="#a5d6a7",cursor="hand2")
        sensor_f.pack(fill="x",padx=4,pady=(0,4))
        ctk.CTkLabel(sensor_f,text="›",font=ctk.CTkFont(size=16,weight="bold"),
            text_color="#81c784").pack(side="right",padx=(0,10))
        ctk.CTkLabel(sensor_f,text="🔌  DỮ LIỆU ĐO TỪ CẢM BIẾN",
            font=ctk.CTkFont(size=12,weight="bold"),text_color="#2e7d32"
            ).pack(side="left",padx=(10,0),pady=7)
        self._sensor_aqi_lbl=ctk.CTkLabel(sensor_f,text="",font=ctk.CTkFont(size=1),text_color="#f1f8e9")
        self._sensor_aqi_lbl.pack(side="left")
        self._sensor_status_lbl=ctk.CTkLabel(sensor_f,text="",font=ctk.CTkFont(size=1),text_color="#f1f8e9")
        self._sensor_status_lbl.pack(side="left")
        self._sensor_row_frame=sensor_f
        sensor_f.bind("<Button-1>",lambda e: self._show_sensor())
        for c in sensor_f.winfo_children():
            c.bind("<Button-1>",lambda e: self._show_sensor())
        # ─── HEADER DỰ BÁO ────────────────────────────────────────────────────
        fc_h=ctk.CTkFrame(scroll,fg_color="#e65100",corner_radius=8)
        fc_h.pack(fill="x",padx=4,pady=(4,6))
        ctk.CTkLabel(fc_h,text="🔥",font=ctk.CTkFont(size=13),
                     text_color="white").pack(side="left",padx=(10,5),pady=7)
        ctk.CTkLabel(fc_h,text="XEM DỰ BÁO CHI TIẾT",
            font=ctk.CTkFont(size=12,weight="bold"),
            text_color="white").pack(side="left")
        ctk.CTkLabel(fc_h,text="›",
            font=ctk.CTkFont(size=16,weight="bold"),
            text_color="#ffcc80").pack(side="right",padx=(0,10))

        # ─── DANH SÁCH NGÀY ───────────────────────────────────────────────────
        self._date_row_widgets=[]
        for idx,dr in enumerate(DATA):
            _,bc=aqi_info(dr["AQI"])
            row_f=ctk.CTkFrame(scroll,fg_color="transparent",corner_radius=8,cursor="hand2")
            row_f.pack(fill="x",padx=4,pady=2)
            row_f.columnconfigure(1,weight=1)
            ctk.CTkLabel(row_f,text="📋",font=ctk.CTkFont(size=12),
                         text_color="#90a4ae").grid(row=0,column=0,padx=(8,4),pady=5)
            date_lbl=ctk.CTkLabel(row_f,text=dr["date"]+"-2026",
                font=ctk.CTkFont(size=12),text_color="#37474f",anchor="w")
            date_lbl.grid(row=0,column=1,sticky="w")
            ctk.CTkLabel(row_f,text=f"AQI {dr['AQI']}",
                font=ctk.CTkFont(size=11,weight="bold"),
                text_color=bc,anchor="e",width=60).grid(row=0,column=2,padx=(0,4))
            ctk.CTkLabel(row_f,text="›",
                font=ctk.CTkFont(size=14,weight="bold"),
                text_color="#aaa").grid(row=0,column=3,padx=(0,6))
            row_f.bind("<Button-1>",lambda e,r=dr: self._show(r))
            for c in row_f.winfo_children():
                c.bind("<Button-1>",lambda e,r=dr: self._show(r))
            self._date_row_widgets.append((row_f, date_lbl, dr))
        self._selected_row_idx = -1

    # ── _show_sensor ─────────────────────────────────────────────────────────
    def _show_sensor(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent")
            old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -2:
            self._live_row_frame.configure(fg_color="#fff3e0")
        self._sensor_row_frame.configure(fg_color="#c8e6c9")
        self._selected_row_idx = -3
        if self._sensor_row:
            self._show(self._sensor_row)

    # ── _watch_sensor_file ────────────────────────────────────────────────────
    def _watch_sensor_file(self):
        path = os.path.join(BASE_DIR, "sensor_data.json")
        try:
            if os.path.exists(path):
                mtime = os.path.getmtime(path)
                if mtime != self._sensor_file_mtime:
                    self._sensor_file_mtime = mtime
                    with open(path, "r", encoding="utf-8") as f:
                        d = json.load(f)
                    ts = d.get("time", "")
                    try:
                        time_str = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").strftime("%H:%M:%S")
                    except Exception:
                        time_str = datetime.now().strftime("%H:%M:%S")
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
                    srow = {
                        "date": "Cảm biến",
                        "PM25": pm25_v, "PM10": pm10_v,
                        "CO"  : co_v,   "NO2" : no2_v, "SO2": so2_v,
                        "AQI" : aqi_total,
                        "sensor": True,
                    }
                    self._sensor_row = srow
                    _, col = aqi_info(aqi_total)
                    self._sensor_aqi_lbl.configure(text=f"AQI {aqi_total}", text_color=col)
                    self._sensor_status_lbl.configure(text=f"Cập nhật {time_str}")
                    if self._selected_row_idx == -3:
                        self._show(srow)
        except Exception:
            pass
        self.after(2000, self._watch_sensor_file)

    # ── _show: chỉ update giá trị ────────────────────────────────────────────
    def _show(self, row):
        aqi=row["AQI"]; lbl,col=aqi_info(aqi); pct=aqi_to_pct(aqi)
        icon,icol,boldw,plainw=ADVICE.get(lbl,("✔","#27ae60","OK",""))

        self._lbl_aqi.configure(text=str(aqi),text_color=col)
        self._lbl_status.configure(text=f"  {lbl}  ",fg_color=col)

        self._bar_pct=pct
        self._draw_bar()

        adv_bg=LEVEL_LIGHT.get(icol,"#fffff0")
        self._adv_frame.configure(fg_color=adv_bg)
        self._adv_circ.configure(fg_color=icol)
        self._adv_icon.configure(text=icon)
        self._adv_txt.configure(text=f"{boldw}  {plainw}")

        # Chart – chỉ vẽ khi là row ngày (không phải live/sensor)
        if not row.get("live") and not row.get("sensor"):
            ci=next((i for i,d in enumerate(DATA) if d["date"]==row["date"]),0)
            self._chart_days=DATA[ci:ci+6]; self._chart_cur=row["date"]
            self._draw_chart()

        for ri,(_n,_s,key,_u,_i,_ic,_bg) in enumerate(POLL_CARDS):
            self._poll_val_lbls[ri].configure(text=str(row[key]))

        # Highlight – bỏ qua nếu live/sensor
        if row.get("live") or row.get("sensor"):
            return
        new_idx = next((i for i,(rf,dl,dr) in enumerate(self._date_row_widgets)
                        if dr["date"]==row["date"]), -1)
        if new_idx >= 0:
            if self._selected_row_idx == -2:
                self._live_row_frame.configure(fg_color="#fff3e0")
            if self._selected_row_idx == -3:
                self._sensor_row_frame.configure(fg_color="#f1f8e9")
        if self._selected_row_idx >= 0 and self._selected_row_idx != new_idx:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent")
            old_lbl.configure(text_color="#37474f")
        if new_idx >= 0:
            new_f, new_lbl, _ = self._date_row_widgets[new_idx]
            new_f.configure(fg_color="#eef4ff")
            new_lbl.configure(text_color="#1565c0")
            self._selected_row_idx = new_idx


if __name__ == "__main__":
    app=AirQualityApp()
    app.mainloop()
