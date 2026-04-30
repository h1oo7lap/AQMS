# -*- coding: utf-8 -*-
"""
air_quality_app.py
Giao dien khop y het anh mau:
  - Header xanh, nut 30 Ngay trang
  - Left card: Chi so AQI + so to + badge + gradient bar + legend + advice
  - Right: 5 the trang sach voi ten mau, so den, don vi xam
"""
import os, tkinter as tk
from tkinter import ttk
import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ─── DATA ────────────────────────────────────────────────────────────────────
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

# ─── AQI ─────────────────────────────────────────────────────────────────────
LEVELS = [
    (50,  "Tốt",            "#27ae60"),
    (100, "Trung bình",     "#f9a825"),
    (150, "Kém",             "#e67e22"),
    (200, "Xấu",             "#e74c3c"),
    (300, "Rất xấu",        "#8e44ad"),
    (500, "Nguy hại",       "#6b2d3e"),
]
ADVICE = {
    "Tốt":          ("✔", "#27ae60", "Không khí trong lành.","Thích hợp cho mọi hoạt động ngoài trời."),
    "Trung bình":   ("✔", "#f9a825", "Không khí ở mức trung bình.","Nên đeo khẩu trang khi ra ngoài."),
    "Kém":          ("⚠", "#e67e22", "Không khí kém.","Hạn chế ở ngoài quá lâu, đặc biệt khi có bệnh về hô hấp."),
    "Xấu":          ("⚠", "#e74c3c", "Không khí ô nhiễm!","Hạn chế ra ngoài, sử dụng máy lọc không khí nếu có."),
    "Rất xấu":      ("⚠", "#8e44ad", "Không khí cực tệ.","Không nên ra ngoài"),
    "Nguy hại":     ("🚨","#c62828",  "NGUY HIỂM!", "Ở trong nhà tuyệt đối."),
}
GRADIENT = [("#27ae60",.17),("#f9a825",.17),("#e67e22",.17),
            ("#e74c3c",.17),("#8e44ad",.16),("#6b2d3e",.16)]

# Cac khoang AQI tuong ung voi 6 phan tren thanh
AQI_RANGES = [(0,50),(50,100),(100,150),(150,200),(200,300),(300,500)]

def aqi_to_pct(aqi):
    """Map AQI to bar position (0.0-1.0) theo 6 khoang thuc te."""
    n = len(AQI_RANGES)
    seg = 1.0 / n
    for i, (lo, hi) in enumerate(AQI_RANGES):
        if aqi <= hi:
            within = max(0.0, min(1.0, (aqi - lo) / (hi - lo)))
            return (i + within) * seg
    return 1.0

def aqi_info(aqi):
    for lim, lbl, col in LEVELS:
        if aqi <= lim:
            return lbl, col
    return "Nguy hại", "#6b2d3e"

# ─── History popup ────────────────────────────────────────────────────────────
_STYLE = False
def _tree_style():
    global _STYLE
    if _STYLE: return
    s = ttk.Style(); s.theme_use("clam")
    s.configure("AQ.Treeview", background="#fafcff", foreground="#1a237e",
                fieldbackground="#fafcff", rowheight=30,
                font=("Segoe UI",10), borderwidth=0)
    s.configure("AQ.Treeview.Heading", background="#dce8fb", foreground="#1565c0",
                font=("Segoe UI",10,"bold"), relief="flat")
    s.map("AQ.Treeview", background=[("selected","#bbdefb")],
          foreground=[("selected","#0d47a1")])
    _STYLE = True

def open_history(parent, on_pick):
    _tree_style()
    win = ctk.CTkToplevel(parent)
    win.title("Lịch sử 30 ngày")
    win.geometry("700x580")
    win.grab_set()
    ctk.CTkLabel(win, text="📅  Dữ liệu 30 ngày  –  click để xem chi tiết",
                 font=ctk.CTkFont(size=14, weight="bold"),
                 text_color="#1565c0").pack(pady=(16,8))
    box = ctk.CTkFrame(win, corner_radius=10, fg_color="#f5f8ff",
                       border_width=1, border_color="#dce8fb")
    box.pack(fill="both", expand=True, padx=16, pady=(0,16))
    cols = ("Ngày","CO","NO2","SO2","PM2.5","PM10","AQI")
    widths = (84,56,56,60,64,64,58)
    tree = ttk.Treeview(box, columns=cols, show="headings",
                        style="AQ.Treeview", selectmode="browse")
    for c,w in zip(cols,widths):
        tree.heading(c,text=c); tree.column(c,width=w,anchor="center",stretch=False)
    TC = {"today":"#fff59d","good":"#e8f5e9","mod":"#fffde7",
          "sens":"#fff3e0","bad":"#ffebee","vbad":"#f3e5f5","haz":"#fce4ec"}
    for t,bg in TC.items():
        tree.tag_configure(t, background=bg,
                           foreground="#4e342e" if t=="today" else "#1a237e")
    iid_map = {}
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
        self.geometry("1000x840")
        self.minsize(860, 760)
        self.configure(fg_color="#ffffff")
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self._build_header()
        # Main content area
        self._body = ctk.CTkFrame(self, fg_color="#f4f6fb", corner_radius=0)
        self._body.grid(row=1, column=0, sticky="nsew")
        self._body.columnconfigure(0, weight=5)
        self._body.columnconfigure(1, weight=7)
        self._body.rowconfigure(0, weight=1)
        self._show(DATA[0])

    def _build_header(self):
        hdr = ctk.CTkFrame(self, fg_color="#1565c0", corner_radius=0, height=64)
        hdr.grid(row=0, column=0, sticky="ew")
        hdr.columnconfigure(1, weight=1)
        hdr.grid_propagate(False)

        ctk.CTkLabel(hdr, text="🌿",
                     font=ctk.CTkFont(size=26)).grid(row=0, column=0, padx=(18,8), pady=10)
        ctk.CTkLabel(hdr,
            text="QUAN TRẮC CHẤT LƯỢNG KHÔNG KHÍ",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color="white").grid(row=0, column=1, sticky="w")

        self._lbl_date = ctk.CTkLabel(hdr, text="22-Mar-2026",
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color="#bbdefb")
        self._lbl_date.grid(row=0, column=2, padx=16)


    def _show(self, row):
        for w in self._body.winfo_children():
            w.destroy()
        self._body.rowconfigure(0, weight=1)

        aqi = row["AQI"]
        lbl, col = aqi_info(aqi)
        pct = aqi_to_pct(aqi)
        icon, icol, boldw, plainw = ADVICE.get(lbl, ("✔","#27ae60","OK",""))
        self._lbl_date.configure(text=row["date"] + "-2026")

        # ── LEFT CARD ───────────────────────────────────────────────────────
        lcard = ctk.CTkFrame(self._body, fg_color="white", corner_radius=16,
                             border_width=1, border_color="#dde4f0")
        lcard.grid(row=0, column=0, padx=(16,8), pady=16, sticky="nsew")
        lcard.columnconfigure(0, weight=1)

        # "Chỉ số AQI"
        ctk.CTkLabel(lcard,
            text="Chỉ số AQI",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color="#5c7a9a"
        ).pack(pady=(24,0))

        # Big AQI number
        ctk.CTkLabel(lcard,
            text=str(aqi),
            font=ctk.CTkFont(family="Segoe UI", size=86, weight="bold"),
            text_color=col
        ).pack(pady=(4,0))

        # Status badge
        badge = ctk.CTkLabel(lcard,
            text=f"  {lbl}  ",
            font=ctk.CTkFont(family="Segoe UI", size=17, weight="bold"),
            text_color="white", fg_color=col,
            corner_radius=14, padx=12, pady=6)
        badge.pack(pady=(2,14))

        # Gradient bar + marker
        bar_cv = tk.Canvas(lcard, height=20, bg="white",
                           highlightthickness=0, bd=0)
        bar_cv.pack(fill="x", padx=28)

        def draw_bar(e=None, cv=bar_cv, p=pct):
            cv.delete("all"); w = cv.winfo_width() or 380
            x = 0
            for c2, frac in GRADIENT:
                sw = int(w * frac)
                cv.create_rectangle(x, 6, x+sw, 18, fill=c2, outline="")
                x += sw
            mx = int(p * w)
            # Downward triangle marker
            cv.create_polygon(mx-6,2, mx+6,2, mx,14, fill="#111")
        bar_cv.bind("<Configure>", draw_bar)

        # Legend row
        leg = ctk.CTkFrame(lcard, fg_color="transparent")
        leg.pack(fill="x", padx=20, pady=(4,0))
        legend_items = [
            ("0-50",    "Tốt",       "#27ae60"),
            ("50-100",  "Trung bình","#f9a825"),
            ("101-150", "Kém",        "#e67e22"),
            ("151-200", "Xấu",        "#e74c3c"),
            ("201-300", "Rất xấu",   "#8e44ad"),
            ("301-500", "Nguy hại",  "#6b2d3e"),
        ]
        for i, (rng, name, lc) in enumerate(legend_items):
            leg.columnconfigure(i, weight=1)
            f = ctk.CTkFrame(leg, fg_color="transparent")
            f.grid(row=0, column=i, sticky="nsew", pady=2)
            ctk.CTkLabel(f, text=rng, font=ctk.CTkFont(size=13, weight="bold"),
                         text_color=lc).pack()
            ctk.CTkLabel(f, text=name, font=ctk.CTkFont(size=13),
                         text_color=lc).pack()

        # Advice row
        adv_bg = "#f1faf5" if icol=="#27ae60" else "#fff8f0"
        adv = ctk.CTkFrame(lcard, fg_color=adv_bg, corner_radius=10)
        adv.pack(fill="x", padx=20, pady=(12, 8))
        circ = ctk.CTkFrame(adv, width=28, height=28, corner_radius=14, fg_color=icol)
        circ.pack(side="left", padx=(12,8), pady=10)
        circ.pack_propagate(False)
        ctk.CTkLabel(circ, text=icon, font=ctk.CTkFont(size=13),
                     text_color="white").place(relx=.5, rely=.5, anchor="center")
        txt = ctk.CTkFrame(adv, fg_color="transparent")
        txt.pack(side="left", fill="x", expand=True, pady=8)
        ctk.CTkLabel(txt, text=boldw + "  " + plainw,
                     font=ctk.CTkFont(size=14),
                     text_color="#37474f",
                     wraplength=600, justify="left",
                     anchor="w").pack(anchor="w")

        # ── Biểu đồ AQI 7 ngày ──────────────────────────────────────────────
        ctk.CTkLabel(lcard,
            text="Biểu đồ AQI theo tuần",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#5c7a9a"
        ).pack(pady=(0, 0))
        cur_idx = next((i for i, d in enumerate(DATA) if d["date"]==row["date"]), 0)
        week = DATA[cur_idx: cur_idx + 7]
        chart_cv = tk.Canvas(lcard, height=260, bg="white",
                             highlightthickness=0, bd=0)
        chart_cv.pack(fill="x", padx=20, pady=(4, 8))
        def draw_chart(e=None, cv=chart_cv, days=week):
            cv.delete("all")
            cw = cv.winfo_width() or 380
            ch = cv.winfo_height() or 110
            n  = len(days)
            if n == 0: return
            pad_l, pad_r = 6, 6
            pad_top, pad_bot = 18, 28
            bar_area_w = cw - pad_l - pad_r
            bar_slot   = bar_area_w / n
            bar_w      = max(6, bar_slot * 0.55)
            max_aqi    = max(500, max(d["AQI"] for d in days))
            for i, d in enumerate(days):
                a   = d["AQI"]
                _, bc = aqi_info(a)
                bh  = int((a / max_aqi) * (ch - pad_top - pad_bot))
                bh  = max(bh, 4)
                cx2 = pad_l + (i + 0.5) * bar_slot
                bx0 = cx2 - bar_w / 2
                bx1 = cx2 + bar_w / 2
                by0 = ch - pad_bot - bh
                by1 = ch - pad_bot
                cv.create_rectangle(bx0, by0, bx1, by1, fill=bc, outline="")
                cv.create_text(cx2, by0 - 3, text=str(a),
                               fill="#333", font=("Segoe UI", 12, "bold"), anchor="s")
                cv.create_text(cx2, ch - 2, text=d["date"],
                               fill="#555", font=("Segoe UI", 10), anchor="s")
                if i == 0:
                    cv.create_rectangle(bx0-2, by0-2, bx1+2, by1+2,
                                        outline="#1565c0", width=2)
        chart_cv.bind("<Configure>", draw_chart)

        # Nút Dự Báo – dưới biểu đồ
        ctk.CTkButton(lcard,
            text="DỰ BÁO",
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#f57c00", text_color="white",
            hover_color="#e65100", corner_radius=10,
            command=lambda: open_history(self, self._show)
        ).pack(fill="x", padx=20, pady=(4, 16))

        # ── RIGHT: pollutant cards ────────────────────────────────────────
        POLLS = [
            ("PM2.5", f"{row['PM25']}", "µg/m³", "#1565c0", (0,0)),
            ("PM10",  f"{row['PM10']}", "µg/m³", "#1565c0", (0,1)),
            ("NO2",   f"{row['NO2']}",  "ppb",   "#e67e22", (1,0)),
            ("SO2",   f"{row['SO2']}",  "ppb",   "#f9a825", (1,1)),
            ("CO",    f"{row['CO']}",   "ppb",   "#27ae60", (2,0)),
        ]

        right = ctk.CTkFrame(self._body, fg_color="transparent")
        right.grid(row=0, column=1, padx=(8,16), pady=16, sticky="nsew")
        right.columnconfigure((0,1), weight=1, uniform="p")
        right.rowconfigure((0,1,2), weight=1, uniform="r")

        for name, val, unit, color, (r, c) in POLLS:
            span = 2 if name == "CO" else 1
            card = ctk.CTkFrame(right, fg_color="white", corner_radius=16,
                                border_width=1, border_color="#dde4f0")
            card.grid(row=r, column=c, columnspan=span,
                      padx=6, pady=6, sticky="nsew")
            card.columnconfigure(0, weight=1)
            card.rowconfigure((0,1,2), weight=1)

            ctk.CTkLabel(card, text=name,
                         font=ctk.CTkFont(family="Segoe UI", size=21, weight="bold"),
                         text_color=color
                         ).grid(row=0, column=0, pady=(18,2))
            ctk.CTkLabel(card, text=val,
                         font=ctk.CTkFont(family="Segoe UI", size=36, weight="bold"),
                         text_color="#1a1a2e"
                         ).grid(row=1, column=0)
            ctk.CTkLabel(card, text=unit,
                         font=ctk.CTkFont(size=13),
                         text_color="#b0bec5"
                         ).grid(row=2, column=0, pady=(0,18))


if __name__ == "__main__":
    app = AirQualityApp()
    app.mainloop()
