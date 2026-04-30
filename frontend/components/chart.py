# -*- coding: utf-8 -*-
import tkinter as tk
import customtkinter as ctk
from backend.aqi_calculator import aqi_info

def build_chart(parent):
    chart_card = ctk.CTkFrame(parent, fg_color="white", corner_radius=16,
                              border_width=1, border_color="#dde4f0")
    chart_card.grid(row=2, column=0, sticky="nsew")
    chart_card.columnconfigure(0, weight=1); chart_card.rowconfigure(1, weight=1)
    
    ch_hdr = ctk.CTkFrame(chart_card, fg_color="transparent")
    ch_hdr.pack(fill="x", padx=16, pady=(10, 0))
    ctk.CTkLabel(ch_hdr,
                 text="\U0001f4c8  DỰ BÁO AQI THEO TUẦN",
                 font=ctk.CTkFont(size=12, weight="bold"),
                 text_color="#5c7a9a").pack(expand=True)
                 
    chart_cv = tk.Canvas(chart_card, bg="white", highlightthickness=0, bd=0)
    chart_cv.pack(fill="both", expand=True, padx=12, pady=(6, 10))
    
    state = {"days": [], "cur": ""}
    
    def draw_chart(e=None):
        cv = chart_cv; days = state["days"]; cur = state["cur"]
        cv.delete("all")
        cw = cv.winfo_width() or 400
        ch = cv.winfo_height() or 140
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
                
    chart_cv.bind("<Configure>", draw_chart)
    
    return chart_cv, state, draw_chart
