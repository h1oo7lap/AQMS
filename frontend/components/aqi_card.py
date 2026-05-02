# -*- coding: utf-8 -*-
import tkinter as tk
import customtkinter as ctk
from datetime import datetime
from frontend.styles import FONT_MAIN, GRADIENT, LEVEL_LIGHT
from backend.aqi_calculator import aqi_info, aqi_to_pct, ADVICE, aqi_to_pct

def make_aqi_card(parent, title="Chỉ số AQI"):
    card = ctk.CTkFrame(parent, fg_color="white", corner_radius=16,
                         border_width=1, border_color="#dde4f0")
    card.columnconfigure(0, weight=1)
    
    # Chia icon "bam" vao 2 goc
    icons = [("\U0001f33f","#e8f5e9"),("\u2b50","#e3f2fd"),("\u2600\ufe0f","#fffde7"),
             ("\u2728","#e8eaf6"),("\U0001f331","#f1f8e9"),("\u2b50","#fce4ec")]
    for i, (em, cl) in enumerate(icons):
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
        ctk.CTkLabel(b, text=em, font=ctk.CTkFont(size=14), 
                     fg_color="transparent").place(relx=0.5, rely=0.5, anchor="center")

    lbl_title = ctk.CTkLabel(card, text=title,
                 font=ctk.CTkFont(family=FONT_MAIN, size=13, weight="bold"),
                 text_color="#5c7a9a")
    lbl_title.pack(pady=(10, 0))
    
    lbl_info = ctk.CTkLabel(card, text="",
                            font=ctk.CTkFont(family=FONT_MAIN, size=12, weight="bold"),
                            text_color="#455a64",
                            anchor="center")
    lbl_info.pack(pady=(0, 2))

    lbl_aqi = ctk.CTkLabel(card, text="---",
                           font=ctk.CTkFont(family=FONT_MAIN, size=60, weight="bold"),
                           text_color="#27ae60", width=180, height=70, anchor="center")
    lbl_aqi.pack(pady=(0, 0))
    lbl_status = ctk.CTkLabel(card, text="  ---  ",
                              font=ctk.CTkFont(family=FONT_MAIN, size=13, weight="bold"),
                              text_color="white", fg_color="#27ae60", corner_radius=12,
                              padx=10, pady=4, width=160, anchor="center")
    lbl_status.pack(pady=(0, 4))
    
    # lbl_range - tạo nhưng KHÔNG pack, chỉ dùng để configure text khi cần
    lbl_range = ctk.CTkLabel(card, text="",
                             font=ctk.CTkFont(family=FONT_MAIN, size=11),
                             text_color="#78909c")
    # KHÔNG pack lbl_range để không chiếm khoảng trống
    
    bar_cv = tk.Canvas(card, height=20, bg="white", highlightthickness=0, bd=0)
    bar_cv.pack(fill="x", padx=22, pady=(0, 0))
    pct_ref = [0.0]
    
    def draw_bar(e=None, cv=bar_cv, p=pct_ref):
        cv.delete("all")
        bw = cv.winfo_width() or 300
        x = 0
        for c2, frac in GRADIENT:
            sw = int(bw * frac)
            cv.create_rectangle(x, 8, x+sw, 16, fill=c2, outline="")
            x += sw
        mx = int(p[0] * bw)
        cv.create_polygon(mx-7, 0, mx+7, 0, mx, 12, fill="#333")
        
    bar_cv.bind("<Configure>", draw_bar)
    
    leg = ctk.CTkFrame(card, fg_color="transparent")
    leg.pack(fill="x", padx=14, pady=(2, 10))
    for i, (rng, nm, lc) in enumerate([
        ("0-50","Tốt","#27ae60"),("51-100","Trung bình","#f9a825"),
        ("101-150","Kém","#e67e22"),("151-200","Xấu","#e74c3c"),
        ("201-300","Rất xấu","#8e44ad"),("301-500","Nguy hại","#6b2d3e"),
    ]):
        leg.columnconfigure(i, weight=1)
        f = ctk.CTkFrame(leg, fg_color="transparent")
        f.grid(row=0, column=i, sticky="nsew")
        ctk.CTkLabel(f, text=rng, font=ctk.CTkFont(size=13, weight="bold"), text_color=lc).pack()
        ctk.CTkLabel(f, text=nm, font=ctk.CTkFont(size=12, weight="bold"), text_color=lc).pack()
    
    refs = {
        "lbl_title": lbl_title, "lbl_info": lbl_info, "lbl_aqi": lbl_aqi, "lbl_status": lbl_status,
        "lbl_range": lbl_range,
        "bar_cv": bar_cv, "pct": pct_ref, "draw_bar": draw_bar
    }
    return card, refs

def update_aqi_card(refs, row, station_name="", time_ago_fn=None):
    aqi = row.get("AQI", 0)
    lbl, col = aqi_info(aqi)
    pct = aqi_to_pct(aqi)
    
    # Kiem tra xem co phai card du bao khong
    if "AQI_lower" in row and "AQI_upper" in row:
        low, high = row["AQI_lower"], row["AQI_upper"]
        refs["lbl_aqi"].configure(text=f"{low} - {high}", text_color=col, font=ctk.CTkFont(family=FONT_MAIN, size=48, weight="bold"))
        refs["lbl_range"].configure(text="")
    else:
        refs["lbl_aqi"].configure(text=str(aqi), text_color=col, font=ctk.CTkFont(family=FONT_MAIN, size=60, weight="bold"))
        refs["lbl_range"].configure(text="")
        
    refs["lbl_status"].configure(text=f"  {lbl}  ", fg_color=col)
    refs["pct"][0] = pct
    refs["draw_bar"]()
    
    if row.get("live"):
        tago = time_ago_fn(row.get("raw_time")) if time_ago_fn else ""
        refs["lbl_info"].configure(text=f"{station_name}  •  {tago}")
        refs["lbl_title"].configure(text="AQI GHI NHẬN TẠI TRẠM QUAN TRẮC")
    elif row.get("sensor"):
        refs["lbl_info"].configure(text="Cảm biến hiện tại")
        refs["lbl_title"].configure(text="DỮ LIỆU ĐO TỪ CẢM BIẾN")
    else:
        d_str = row.get("date", "")
        refs["lbl_info"].configure(text=f"Dự báo cho ngày: {d_str}")
        refs["lbl_title"].configure(text="AQI DỰ BÁO")
