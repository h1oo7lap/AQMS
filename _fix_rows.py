"""Fix: remove AQI labels, make rows same height as forecast header."""
lines = open('air_quality_app.py', encoding='utf-8').readlines()

live_start  = next(i for i,l in enumerate(lines) if 'HÀNG LIVE (Trạm quan trắc)' in l)
sensor_start= next(i for i,l in enumerate(lines) if 'HÀNG SENSOR (Cảm biến)' in l)
header_line = next(i for i,l in enumerate(lines) if 'HEADER DỰ BÁO' in l)

live_new = """\
        # ─── HÀNG LIVE (Trạm quan trắc) ──────────────────────────────────────
        live_f=ctk.CTkFrame(scroll,fg_color="#fff3e0",corner_radius=8,
                            border_width=2,border_color="#ffcc80",cursor="hand2")
        live_f.pack(fill="x",padx=4,pady=(0,4))
        ctk.CTkLabel(live_f,text="›",font=ctk.CTkFont(size=16,weight="bold"),
            text_color="#ffb74d").pack(side="right",padx=(0,10))
        ctk.CTkLabel(live_f,text="\U0001f534  DỮ LIỆU TỪ TRẠM QUAN TRẮC",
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
"""

sensor_new = """\

        # ─── HÀNG SENSOR (Cảm biến) ──────────────────────────────────────────
        sensor_f=ctk.CTkFrame(scroll,fg_color="#f1f8e9",corner_radius=8,
                              border_width=2,border_color="#a5d6a7",cursor="hand2")
        sensor_f.pack(fill="x",padx=4,pady=(0,4))
        ctk.CTkLabel(sensor_f,text="›",font=ctk.CTkFont(size=16,weight="bold"),
            text_color="#81c784").pack(side="right",padx=(0,10))
        ctk.CTkLabel(sensor_f,text="\U0001f50c  DỮ LIỆU ĐO TỪ CẢM BIẾN",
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
"""

new_lines = lines[:live_start] + [live_new] + [sensor_new] + lines[header_line:]
open('air_quality_app.py', 'w', encoding='utf-8').writelines(new_lines)

import ast
ast.parse(open('air_quality_app.py', encoding='utf-8').read())
print("OK -", len(new_lines), "lines")
