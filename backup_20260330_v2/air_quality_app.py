# -*- coding: utf-8 -*-
"""
air_quality_app.py  –  3-column layout:
  Left  : AQI card + chart + button
  Middle: 5 pollutant cards stacked
  Right : Date list / forecast sections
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
API_URL = f"https://api.waqi.info/feed/hanoi/?token={API_KEY}"

def fetch_live_data():
    """Gọi API AQICN, trả về dict cùng format với DATA rows."""
    try:
        resp = requests.get(API_URL, timeout=8)
        d    = resp.json()
        if d.get("status") != "ok":
            return None
        info = d["data"]
        iaqi = info.get("iaqi", {})
        def g(k): return round(float(iaqi[k]["v"]), 1) if k in iaqi else 0.0
        ts   = info["time"]["s"]           # "2026-03-30 10:00:00"
        date = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").strftime("%-d-%b") \
               if "%" in "%-d" else datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").strftime("%d-%b").lstrip("0")
        return {
            "date": date,
            "CO"  : g("co"),
            "NO2" : g("no2"),
            "SO2" : g("so2"),
            "PM25": g("pm25"),
            "PM10": g("pm10"),
            "AQI" : int(info["aqi"]),
            "live": True,
        }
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

# ─── AQI / POLL helpers ────────────────────────────────────────────────────────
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

# ─── History popup ─────────────────────────────────────────────────────────────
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
        self._live_row = None
        self._live_file_mtime = None
        self._show(DATA[0])   # hiển thị tạm data cũ
        self._tick()
        self._fetch_and_refresh()  # fetch live ngay khi khởi động
        self._watch_live_file()    # theo dõi live_data.json từ fetch_aqi.py

    def _fetch_and_refresh(self):
        """Fetch API trong background thread, cập nhật UI khi xong."""
        def _bg():
            row = fetch_live_data()
            if row:
                self._live_row = row
                self.after(0, lambda: self._show(row))
            self.after(300_000, self._fetch_and_refresh)  # auto-refresh 5 phút
        threading.Thread(target=_bg, daemon=True).start()

    def _watch_live_file(self):
        """Theo dõi live_data.json – khi fetch_aqi.py ghi file mới thì cập nhật UI."""
        path = os.path.join(BASE_DIR, "live_data.json")
        try:
            if os.path.exists(path):
                mtime = os.path.getmtime(path)
                if mtime != self._live_file_mtime:
                    self._live_file_mtime = mtime
                    with open(path, "r", encoding="utf-8") as f:
                        d = json.load(f)
                    # Chuyển sang format row giống DATA[]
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
        self.after(10_000, self._watch_live_file)  # kiểm tra mỗi 10 giây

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
        ctk.CTkLabel(rh,text="  📍  Hà Nội  ",
            font=ctk.CTkFont(family="Segoe UI",size=12,weight="bold"),
            fg_color="white",text_color="#1565c0",corner_radius=8,padx=4,pady=2
        ).pack(anchor="e",pady=(3,0))

    # ── _show ──────────────────────────────────────────────────────────────────
    def _show(self, row):
        for w in self._body.winfo_children(): w.destroy()
        self._body.rowconfigure(0,weight=1)

        aqi=row["AQI"]; lbl,col=aqi_info(aqi); pct=aqi_to_pct(aqi)
        icon,icol,boldw,plainw=ADVICE.get(lbl,("✔","#27ae60","OK",""))
        tp_name,tp_val,tp_unit=top_pollutant(row)

        # ═══ LEFT CARD ═══════════════════════════════════════════════════════════
        lcard=ctk.CTkFrame(self._body,fg_color="white",corner_radius=16,
                           border_width=1,border_color="#dde4f0")
        lcard.grid(row=0,column=0,padx=(14,6),pady=14,sticky="nsew")
        lcard.columnconfigure(0,weight=1)

        # ── Decorative sticker row (top) ──
        stk=ctk.CTkFrame(lcard,fg_color="transparent"); stk.pack(pady=(18,0))
        for emoji,color in [("🌿","#e8f5e9"),("💨","#e3f2fd"),("☀️","#fffde7"),("🌬","#e8eaf6"),("🌱","#f1f8e9"),("✨","#fce4ec")]:
            b=ctk.CTkFrame(stk,fg_color=color,corner_radius=14,width=38,height=38)
            b.pack(side="left",padx=4); b.pack_propagate(False)
            ctk.CTkLabel(b,text=emoji,font=ctk.CTkFont(size=18)).place(relx=.5,rely=.5,anchor="center")

        ctk.CTkLabel(lcard,text="Chỉ số AQI",
            font=ctk.CTkFont(family="Segoe UI",size=15,weight="bold"),
            text_color="#5c7a9a").pack(pady=(12,0))
        ctk.CTkLabel(lcard,text=str(aqi),
            font=ctk.CTkFont(family="Segoe UI",size=80,weight="bold"),
            text_color=col).pack(pady=(2,0))
        ctk.CTkLabel(lcard,text=f"  {lbl}  ",
            font=ctk.CTkFont(family="Segoe UI",size=17,weight="bold"),
            text_color="white",fg_color=col,corner_radius=14,padx=12,pady=6
        ).pack(pady=(2,12))

        # Gradient bar
        bar_cv=tk.Canvas(lcard,height=20,bg="white",highlightthickness=0,bd=0)
        bar_cv.pack(fill="x",padx=24)
        def draw_bar(e=None,cv=bar_cv,p=pct):
            cv.delete("all"); bw=cv.winfo_width() or 360; x=0
            for c2,frac in GRADIENT:
                sw=int(bw*frac); cv.create_rectangle(x,6,x+sw,18,fill=c2,outline=""); x+=sw
            mx=int(p*bw); cv.create_polygon(mx-6,2,mx+6,2,mx,14,fill="#222")
        bar_cv.bind("<Configure>",draw_bar)

        # Legend
        leg=ctk.CTkFrame(lcard,fg_color="transparent"); leg.pack(fill="x",padx=16,pady=(4,0))
        for i,(rng,nm,lc) in enumerate([("0-50","Tốt","#27ae60"),("51-100","Trung bình","#f9a825"),
            ("101-150","Kém","#e67e22"),("151-200","Xấu","#e74c3c"),
            ("201-300","Rất xấu","#8e44ad"),("301-500","Nguy hại","#6b2d3e")]):
            leg.columnconfigure(i,weight=1)
            f=ctk.CTkFrame(leg,fg_color="transparent"); f.grid(row=0,column=i,sticky="nsew",pady=2)
            ctk.CTkLabel(f,text=rng,font=ctk.CTkFont(size=13,weight="bold"),text_color=lc).pack()
            ctk.CTkLabel(f,text=nm, font=ctk.CTkFont(size=13),text_color=lc).pack()

        # Advice
        adv_bg=LEVEL_LIGHT.get(icol,"#fffff0")
        adv=ctk.CTkFrame(lcard,fg_color=adv_bg,corner_radius=10)
        adv.pack(fill="x",padx=16,pady=(10,4))
        circ=ctk.CTkFrame(adv,width=26,height=26,corner_radius=13,fg_color=icol)
        circ.pack(side="left",padx=(10,6),pady=8); circ.pack_propagate(False)
        ctk.CTkLabel(circ,text=icon,font=ctk.CTkFont(size=12),
                     text_color="white").place(relx=.5,rely=.5,anchor="center")
        txt=ctk.CTkFrame(adv,fg_color="transparent"); txt.pack(side="left",fill="x",expand=True,pady=8)
        ctk.CTkLabel(txt,text=f"{boldw}  {plainw}",
            font=ctk.CTkFont(size=13,weight="bold"),text_color="#37474f",anchor="w"
        ).pack(anchor="w")

        # Chart
        ctk.CTkLabel(lcard,text="📈  Dự báo AQI theo tuần",
            font=ctk.CTkFont(size=15,weight="bold"),text_color="#5c7a9a"
        ).pack(pady=(35,0))
        ci=next((i for i,d in enumerate(DATA) if d["date"]==row["date"]),0)
        week=DATA[ci:ci+6]
        chart_cv=tk.Canvas(lcard,height=200,bg="white",highlightthickness=0,bd=0)
        chart_cv.pack(fill="x",padx=16,pady=(16,10))
        def draw_chart(e=None,cv=chart_cv,days=week):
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
                if d["date"]==row["date"]:
                    cv.create_rectangle(cx2-bw2/2-2,by0-2,cx2+bw2/2+2,by1+2,
                                        outline="#1565c0",width=2)
        chart_cv.bind("<Configure>",draw_chart)

        # ── Bottom sticker row ──
        bot_stk=ctk.CTkFrame(lcard,fg_color="transparent"); bot_stk.pack(pady=(4,16))
        for emoji,color in [("🌤️","#fff8e1"),("🍃","#e8f5e9"),("💧","#e3f2fd"),("🌈","#fce4ec"),("⭐","#fffde7"),("🌺","#f3e5f5")]:
            b=ctk.CTkFrame(bot_stk,fg_color=color,corner_radius=14,width=36,height=36); b.pack(side="left",padx=4); b.pack_propagate(False)
            ctk.CTkLabel(b,text=emoji,font=ctk.CTkFont(size=17)).place(relx=.5,rely=.5,anchor="center")


        # ═══ MIDDLE: 5 pollutant cards stacked ═══════════════════════════════════
        mid=ctk.CTkFrame(self._body,fg_color="transparent")
        mid.grid(row=0,column=1,padx=(0,6),pady=14,sticky="nsew")
        mid.columnconfigure(0,weight=1)
        for ri in range(5): mid.rowconfigure(ri,weight=1)

        # Pastel card backgrounds per pollutant
        PASTEL_BG = [
            "#e8f3fd",  # PM2.5 – xanh nhạt
            "#fff3e0",  # PM10  – cam nhạt
            "#fce4ec",  # NO2   – hồng nhạt
            "#fffde7",  # SO2   – vàng nhạt
            "#e8f5e9",  # CO    – xanh lá nhạt
        ]
        PASTEL_BORDER = [
            "#b3d4f5","#ffcc80","#f48fb1","#fff176","#a5d6a7"
        ]

        for ri,(name,sub,key,unit,ico,icon_col,bg) in enumerate(POLL_CARDS):
            val=row[key]; plbl,pcol=poll_level(key,val)
            card_bg   = PASTEL_BG[ri]
            card_bdr  = PASTEL_BORDER[ri]

            card=ctk.CTkFrame(mid,fg_color=card_bg,corner_radius=14,
                              border_width=2,border_color=card_bdr)
            card.grid(row=ri,column=0,padx=0,pady=(0,6),sticky="nsew")
            card.columnconfigure(0,weight=1)

            # ── Fully centred layout ──
            # Icon row
            ic_row=ctk.CTkFrame(card,fg_color="transparent")
            ic_row.pack(pady=(7,0))
            ic_f=ctk.CTkFrame(ic_row,width=32,height=32,corner_radius=16,fg_color=bg)
            ic_f.pack(); ic_f.pack_propagate(False)
            ctk.CTkLabel(ic_f,text=ico,font=ctk.CTkFont(size=15)
                         ).place(relx=.5,rely=.5,anchor="center")
            # Name + subtitle
            ctk.CTkLabel(card,text=name,
                font=ctk.CTkFont(family="Segoe UI",size=15,weight="bold"),
                text_color=icon_col).pack()
            ctk.CTkLabel(card,text=sub,
                font=ctk.CTkFont(size=11),text_color="#90a4ae").pack()
            # Value + unit on same line, centred
            vf=ctk.CTkFrame(card,fg_color="transparent")
            vf.pack(pady=(1,6))
            ctk.CTkLabel(vf,
                text=str(val),
                font=ctk.CTkFont(family="Segoe UI",size=26,weight="bold"),
                text_color=icon_col).pack(side="left")
            ctk.CTkLabel(vf,text=f" {unit}",
                font=ctk.CTkFont(size=10),text_color="#90a4ae").pack(side="left",anchor="s",pady=(0,4))

        # ═══ RIGHT: 1 header + 30-day scrollable list ═══════════════════════════
        right=ctk.CTkFrame(self._body,fg_color="white",corner_radius=14,
                           border_width=1,border_color="#e0eaf5")
        right.grid(row=0,column=2,padx=(0,14),pady=14,sticky="nsew")
        right.columnconfigure(0,weight=1)
        right.rowconfigure(1,weight=1)

        # Header – orange highlight
        rh=ctk.CTkFrame(right,fg_color="#e65100",corner_radius=10)
        rh.grid(row=0,column=0,sticky="ew",padx=10,pady=(10,4))
        ctk.CTkLabel(rh,text="🔥",font=ctk.CTkFont(size=15),
                     text_color="white").pack(side="left",padx=(10,5),pady=8)
        ctk.CTkLabel(rh,text="XEM DỰ BÁO CHI TIẾT",
            font=ctk.CTkFont(size=13,weight="bold"),
            text_color="white").pack(side="left")
        ctk.CTkLabel(rh,text="›",
            font=ctk.CTkFont(size=18,weight="bold"),
            text_color="#ffcc80").pack(side="right",padx=(0,10))
        tk.Frame(right,height=1,bg="#e8eef6").grid(row=0,column=0,sticky="ew",
                                                    padx=8,pady=(52,0))

        # Scrollable list of all 30 days
        scroll=ctk.CTkScrollableFrame(right,fg_color="transparent",
                                      scrollbar_button_color="#c8d8ec",
                                      scrollbar_button_hover_color="#a0b8d8")
        scroll.grid(row=1,column=0,sticky="nsew",padx=4,pady=(2,8))
        scroll.columnconfigure(0,weight=1)

        for idx,dr in enumerate(DATA):
            _,bc=aqi_info(dr["AQI"])
            is_cur=(dr["date"]==row["date"])
            row_bg="#eef4ff" if is_cur else "transparent"
            row_f=ctk.CTkFrame(scroll,fg_color=row_bg,corner_radius=8,cursor="hand2")
            row_f.pack(fill="x",padx=4,pady=2)
            row_f.columnconfigure(1,weight=1)
            ctk.CTkLabel(row_f,text="📋",font=ctk.CTkFont(size=12),
                         text_color="#90a4ae").grid(row=0,column=0,padx=(8,4),pady=5)
            ctk.CTkLabel(row_f,
                text=dr["date"]+"-2026",
                font=ctk.CTkFont(size=12,weight="bold" if is_cur else "normal"),
                text_color="#1565c0" if is_cur else "#37474f",
                anchor="w"
            ).grid(row=0,column=1,sticky="w")
            ctk.CTkLabel(row_f,text=f"AQI {dr['AQI']}",
                font=ctk.CTkFont(size=11,weight="bold"),
                text_color=bc,anchor="e",width=60
            ).grid(row=0,column=2,padx=(0,4))
            ctk.CTkLabel(row_f,text="›",
                font=ctk.CTkFont(size=14,weight="bold"),
                text_color="#aaa").grid(row=0,column=3,padx=(0,6))
            row_f.bind("<Button-1>",lambda e,r=dr: self._show(r))
            for c in row_f.winfo_children():
                c.bind("<Button-1>",lambda e,r=dr: self._show(r))

if __name__ == "__main__":
    app=AirQualityApp()
    app.mainloop()
