# -*- coding: utf-8 -*-
import customtkinter as ctk
from backend.aqi_calculator import POLL_CARDS
from frontend.styles import FONT_MAIN

def build_pollutant_cards(parent):
    cf = ctk.CTkFrame(parent, fg_color="transparent")
    cf.grid(row=2, column=0, sticky="nsew")
    cf.columnconfigure(0, weight=1)
    for ri in range(5): cf.rowconfigure(ri, weight=1)
    
    PBGS = ["#e8f3fd","#fff3e0","#fce4ec","#fffde7","#e8f5e9"]
    PBDS = ["#b3d4f5","#ffcc80","#f48fb1","#fff176","#a5d6a7"]
    
    poll_val_lbls = []
    
    for ri, (name, sub, key, unit, ico, icon_col, bg) in enumerate(POLL_CARDS):
        card = ctk.CTkFrame(cf, fg_color=PBGS[ri], corner_radius=12,
                            border_width=1, border_color=PBDS[ri])
        card.grid(row=ri, column=0, pady=(0, 5), sticky="nsew")
        card.columnconfigure(0, weight=1)
        
        # Ten chat
        ctk.CTkLabel(card, text=name,
                     font=ctk.CTkFont(family=FONT_MAIN, size=14, weight="bold"),
                     text_color=icon_col, anchor="center").pack(pady=(6, 0))
        # Sub
        ctk.CTkLabel(card, text=sub,
                     font=ctk.CTkFont(size=11, weight="bold"), text_color="#78909c",
                     anchor="center").pack()
        # Gia tri
        val_lbl = ctk.CTkLabel(card, text="--",
                               font=ctk.CTkFont(family=FONT_MAIN, size=20, weight="bold"),
                               text_color=icon_col, anchor="center")
        val_lbl.pack(pady=(2, 8))
        poll_val_lbls.append(val_lbl)
        
    return poll_val_lbls
