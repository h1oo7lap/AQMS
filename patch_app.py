
# -*- coding: utf-8 -*-
src = open("air_quality_app.py", encoding="utf-8").read()

# 1. Fix column weights: right col = 1
src = src.replace(
    'self._body.columnconfigure(0, weight=2)   # LEFT:  danh sach ngay\n        self._body.columnconfigure(1, weight=5)   # CENTER: AQI + chart\n        self._body.columnconfigure(2, weight=3)   # RIGHT: nguon + cards',
    'self._body.columnconfigure(0, weight=2)   # LEFT:  danh sach ngay\n        self._body.columnconfigure(1, weight=6)   # CENTER: AQI + chart\n        self._body.columnconfigure(2, weight=2)   # RIGHT: nguon + cards'
)

NEW_BUILD_BODY = '''    def _build_body(self):
        # Helper: build one AQI card, return (frame, refs)
        def _make_aqi_card(parent):
            card = ctk.CTkFrame(parent, fg_color="white", corner_radius=16,
                                border_width=1, border_color="#dde4f0")
            card.columnconfigure(0, weight=1)
            stk = ctk.CTkFrame(card, fg_color="transparent")
            stk.pack(pady=(10, 0))
            for em, cl in [("\\U0001f33f","#e8f5e9"),("\\U0001f4a8","#e3f2fd"),
                            ("\\u2600\\ufe0f","#fffde7"),("\\U0001f32c","#e8eaf6"),
                            ("\\U0001f331","#f1f8e9"),("\\u2728","#fce4ec")]:
                b = ctk.CTkFrame(stk, fg_color=cl, corner_radius=12, width=30, height=30)
                b.pack(side="left", padx=3); b.pack_propagate(False)
                ctk.CTkLabel(b, text=em, font=ctk.CTkFont(size=14)).place(relx=0.5, rely=0.5, anchor="center")
            ctk.CTkLabel(card, text="Ch\\u1ec9 s\\u1ed1 AQI",
                         font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                         text_color="#5c7a9a").pack(pady=(8, 0))
            lbl_aqi = ctk.CTkLabel(card, text="---",
                                   font=ctk.CTkFont(family="Segoe UI", size=68, weight="bold"),
                                   text_color="#27ae60", width=180, anchor="center")
            lbl_aqi.pack(pady=(0, 0))
            lbl_status = ctk.CTkLabel(card, text="  ---  ",
                                      font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                                      text_color="white", fg_color="#27ae60", corner_radius=12,
                                      padx=10, pady=4, width=160, anchor="center")
            lbl_status.pack(pady=(2, 8))
            bar_cv = tk.Canvas(card, height=16, bg="white", highlightthickness=0, bd=0)
            bar_cv.pack(fill="x", padx=22)
            pct = [0.0]
            def draw_bar(e=None, cv=bar_cv, p=pct):
                cv.delete("all"); bw = cv.winfo_width() or 300; x = 0
                for c2, frac in GRADIENT:
                    sw = int(bw * frac); cv.create_rectangle(x, 4, x+sw, 13, fill=c2, outline=""); x += sw
                mx = int(p[0] * bw); cv.create_polygon(mx-5, 1, mx+5, 1, mx, 11, fill="#222")
            bar_cv.bind("<Configure>", draw_bar)
            leg = ctk.CTkFrame(card, fg_color="transparent")
            leg.pack(fill="x", padx=14, pady=(3, 0))
            for i, (rng, nm, lc) in enumerate([
                ("0-50","T\\u1ed1t","#27ae60"),("51-100","Trung b\\u00ecnh","#f9a825"),
                ("101-150","K\\u00e9m","#e67e22"),("151-200","X\\u1ea5u","#e74c3c"),
                ("201-300","R\\u1ea5t x\\u1ea5u","#8e44ad"),("301-500","Nguy h\\u1ea1i","#6b2d3e"),
            ]):
                leg.columnconfigure(i, weight=1)
                f = ctk.CTkFrame(leg, fg_color="transparent")
                f.grid(row=0, column=i, sticky="nsew")
                ctk.CTkLabel(f, text=rng, font=ctk.CTkFont(size=9, weight="bold"), text_color=lc).pack()
                ctk.CTkLabel(f, text=nm, font=ctk.CTkFont(size=8), text_color=lc).pack()
            adv_frame = ctk.CTkFrame(card, fg_color="#e8f5e9", corner_radius=8)
            adv_frame.pack(fill="x", padx=14, pady=(5, 10))
            adv_circ = ctk.CTkFrame(adv_frame, width=20, height=20, corner_radius=10, fg_color="#27ae60")
            adv_circ.pack(side="left", padx=(8, 5), pady=6); adv_circ.pack_propagate(False)
            adv_icon = ctk.CTkLabel(adv_circ, text="\\u2714", font=ctk.CTkFont(size=10), text_color="white")
            adv_icon.place(relx=0.5, rely=0.5, anchor="center")
            atf = ctk.CTkFrame(adv_frame, fg_color="transparent")
            atf.pack(side="left", fill="x", expand=True, pady=6)
            adv_txt = ctk.CTkLabel(atf, text="", font=ctk.CTkFont(size=11, weight="bold"),
                                   text_color="#37474f", anchor="w", wraplength=420)
            adv_txt.pack(anchor="w", fill="x", expand=True)
            return card, {"lbl_aqi":lbl_aqi,"lbl_status":lbl_status,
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
        ctk.CTkLabel(lh, text="\\U0001f525", font=ctk.CTkFont(size=12), text_color="white").pack(side="left", padx=(10,4), pady=7)
        ctk.CTkLabel(lh, text="XEM D\\u1ef0 B\\u00c1O CHI TI\\u1ebeT",
                     font=ctk.CTkFont(size=11, weight="bold"), text_color="white").pack(side="left")
        ctk.CTkLabel(lh, text="\\u203a", font=ctk.CTkFont(size=16, weight="bold"),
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
            ctk.CTkLabel(row_f, text="\\U0001f4cb", font=ctk.CTkFont(size=11),
                         text_color="#90a4ae").grid(row=0, column=0, padx=(6,3), pady=5)
            date_lbl = ctk.CTkLabel(row_f, text=dr["date"]+"-2026",
                                    font=ctk.CTkFont(size=11), text_color="#37474f", anchor="w")
            date_lbl.grid(row=0, column=1, sticky="w")
            ctk.CTkLabel(row_f, text=f"AQI {dr[\'AQI\']}",
                         font=ctk.CTkFont(size=10, weight="bold"), text_color=bc,
                         anchor="e", width=54).grid(row=0, column=2, padx=(0,3))
            ctk.CTkLabel(row_f, text="\\u203a", font=ctk.CTkFont(size=13, weight="bold"),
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
        top_card, self._top_refs = _make_aqi_card(mid)
        top_card.grid(row=0, column=0, sticky="nsew", pady=(0, 5))

        # Bottom AQI card (forecast/date selected)
        bot_card, self._bot_refs = _make_aqi_card(mid)
        bot_card.grid(row=1, column=0, sticky="nsew", pady=(0, 5))

        # Chart card
        chart_card = ctk.CTkFrame(mid, fg_color="white", corner_radius=16,
                                  border_width=1, border_color="#dde4f0")
        chart_card.grid(row=2, column=0, sticky="nsew")
        chart_card.columnconfigure(0, weight=1); chart_card.rowconfigure(1, weight=1)
        ch_hdr = ctk.CTkFrame(chart_card, fg_color="transparent")
        ch_hdr.pack(fill="x", padx=16, pady=(10, 0))
        ctk.CTkLabel(ch_hdr, text="\\U0001f4c8  D\\u1ef1 b\\u00e1o AQI",
                     font=ctk.CTkFont(size=12, weight="bold"), text_color="#5c7a9a").pack(side="left")
        ctk.CTkLabel(ch_hdr, text="theo tu\\u1ea7n",
                     font=ctk.CTkFont(size=10), text_color="#90a4ae").pack(side="left", padx=(5,0))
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
                              border_width=2, border_color="#ffcc80", cursor="hand2")
        live_f.grid(row=0, column=0, sticky="ew", pady=(0, 5))
        ctk.CTkLabel(live_f, text="\\u203a", font=ctk.CTkFont(size=14, weight="bold"),
                     text_color="#ffb74d").pack(side="right", padx=(0,8))
        ctk.CTkLabel(live_f, text="\\U0001f534  D\\u1eee LI\\u1ec6U T\\u1eeb TR\\u1ea0M QUAN TR\\u1eaec",
                     font=ctk.CTkFont(size=10, weight="bold"), text_color="#e65100").pack(side="left", padx=(8,0), pady=7)
        self._live_row_aqi_lbl = ctk.CTkLabel(live_f, text="", font=ctk.CTkFont(size=1), text_color="#fff3e0")
        self._live_row_aqi_lbl.pack(side="left")
        self._live_row_time_lbl = ctk.CTkLabel(live_f, text="", font=ctk.CTkFont(size=1), text_color="#fff3e0")
        self._live_row_time_lbl.pack(side="left")
        self._live_row_frame = live_f
        live_f.bind("<Button-1>", lambda e: self._show_live())
        for c in live_f.winfo_children(): c.bind("<Button-1>", lambda e: self._show_live())
        sensor_f = ctk.CTkFrame(right, fg_color="#f1f8e9", corner_radius=8,
                                border_width=2, border_color="#a5d6a7", cursor="hand2")
        sensor_f.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        ctk.CTkLabel(sensor_f, text="\\u203a", font=ctk.CTkFont(size=14, weight="bold"),
                     text_color="#81c784").pack(side="right", padx=(0,8))
        ctk.CTkLabel(sensor_f, text="\\U0001f50c  D\\u1eee LI\\u1ec6U \\u0110O T\\u1eea C\\u1ea2M BI\\u1ebeN",
                     font=ctk.CTkFont(size=10, weight="bold"), text_color="#2e7d32").pack(side="left", padx=(8,0), pady=7)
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
        for ri, (name, sub, key, unit, ico, icon_col, bg) in enumerate(POLL_CARDS):
            card = ctk.CTkFrame(cf, fg_color=PBGS[ri], corner_radius=10,
                                border_width=1, border_color=PBDS[ri])
            card.grid(row=ri, column=0, pady=(0,4), sticky="nsew")
            card.columnconfigure(2, weight=1)
            ic_f = ctk.CTkFrame(card, width=24, height=24, corner_radius=12, fg_color=bg)
            ic_f.grid(row=0, column=0, padx=(8,5), pady=5); ic_f.grid_propagate(False)
            ctk.CTkLabel(ic_f, text=ico, font=ctk.CTkFont(size=11)).place(relx=0.5, rely=0.5, anchor="center")
            nf = ctk.CTkFrame(card, fg_color="transparent")
            nf.grid(row=0, column=1, sticky="w")
            ctk.CTkLabel(nf, text=name, font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
                         text_color=icon_col).pack(anchor="w")
            ctk.CTkLabel(nf, text=sub, font=ctk.CTkFont(size=8), text_color="#90a4ae").pack(anchor="w")
            val_lbl = ctk.CTkLabel(card, text="--",
                                   font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
                                   text_color=icon_col, anchor="e", width=50)
            val_lbl.grid(row=0, column=2, padx=(2,8), sticky="e")
            self._poll_val_lbls.append(val_lbl)

    def _update_aqi_card(self, refs, row):
        aqi = row["AQI"]; lbl, col = aqi_info(aqi); pct = aqi_to_pct(aqi)
        icon, icol, boldw, plainw = ADVICE.get(lbl, ("\\u2714","#27ae60","OK",""))
        refs["lbl_aqi"].configure(text=str(aqi), text_color=col)
        refs["lbl_status"].configure(text=f"  {lbl}  ", fg_color=col)
        refs["pct"][0] = pct; refs["draw_bar"]()
        adv_bg = LEVEL_LIGHT.get(icol, "#fffff0")
        refs["adv_frame"].configure(fg_color=adv_bg)
        refs["adv_circ"].configure(fg_color=icol)
        refs["adv_icon"].configure(text=icon)
        refs["adv_txt"].configure(text=f"{boldw}  {plainw}")

'''

NEW_SHOW_LIVE = '''    def _show_live(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent"); old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -3:
            self._sensor_row_frame.configure(fg_color="#f1f8e9")
        self._live_row_frame.configure(fg_color="#fff8e1")
        self._selected_row_idx = -2
        if self._live_row:
            self._update_aqi_card(self._top_refs, self._live_row)

'''

NEW_SHOW_SENSOR = '''    def _show_sensor(self):
        if self._selected_row_idx >= 0:
            old_f, old_lbl, _ = self._date_row_widgets[self._selected_row_idx]
            old_f.configure(fg_color="transparent"); old_lbl.configure(text_color="#37474f")
        elif self._selected_row_idx == -2:
            self._live_row_frame.configure(fg_color="#fff3e0")
        self._sensor_row_frame.configure(fg_color="#c8e6c9")
        self._selected_row_idx = -3
        if self._sensor_row:
            self._update_aqi_card(self._top_refs, self._sensor_row)

'''

NEW_SHOW = '''    def _show(self, row):
        # bottom card: forecast/date
        self._update_aqi_card(self._bot_refs, row)
        if not row.get("live") and not row.get("sensor"):
            ci = next((i for i,d in enumerate(DATA) if d["date"]==row["date"]), 0)
            self._chart_days = DATA[ci:ci+6]; self._chart_cur = row["date"]
            self._draw_chart()
        for ri, (_n,_s,key,_u,_i,_ic,_bg) in enumerate(POLL_CARDS):
            self._poll_val_lbls[ri].configure(text=str(row[key]))
        if row.get("live") or row.get("sensor"): return
        new_idx = next((i for i,(rf,dl,dr) in enumerate(self._date_row_widgets) if dr["date"]==row["date"]), -1)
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

'''

# Replace _build_body
import re

# Find and replace _build_body ... _show_sensor block
old_build = re.search(r'    def _build_body\(self\):.*?    # ── _show_sensor', src, re.DOTALL)
if old_build:
    src = src[:old_build.start()] + NEW_BUILD_BODY + '    # ── _show_sensor' + src[old_build.end():]

# Replace _show_sensor method
old_sensor = re.search(r'    # ── _show_sensor.*?def _watch_sensor_file', src, re.DOTALL)
if old_sensor:
    src = src[:old_sensor.start()] + NEW_SHOW_SENSOR + '    # ── _watch_sensor_file\n    def _watch_sensor_file' + src[old_sensor.end():]

# In _watch_sensor_file: replace self._show(srow) with update top card
src = src.replace(
    '                    if self._selected_row_idx == -3:\n                        self._show(srow)',
    '                    if self._selected_row_idx == -3:\n                        self._update_aqi_card(self._top_refs, srow)'
)

# Replace _show_live
old_live = re.search(r'    def _show_live\(self\):.*?\n\n    def _watch_live_file', src, re.DOTALL)
if old_live:
    src = src[:old_live.start()] + NEW_SHOW_LIVE + '    def _watch_live_file' + src[old_live.end():]

# In _watch_live_file: replace self._show(row) with _update_aqi_card for top
src = src.replace(
    '                    self._live_row = row\n                    self._show(row)',
    '                    self._live_row = row\n                    self._update_aqi_card(self._top_refs, row)'
)

# In _fetch_and_refresh: replace self._show(row) with _update_aqi_card for top
src = src.replace(
    '                    if self._selected_row_idx == -2:\n                        self._show(row)',
    '                    if self._selected_row_idx == -2:\n                        self._update_aqi_card(self._top_refs, row)'
)

# Replace _show method (the last one)
old_show = re.search(r'    # ── _show: ch[^\n]*\n    def _show\(self, row\):.*?\n\n\nif __name__', src, re.DOTALL)
if old_show:
    src = src[:old_show.start()] + NEW_SHOW + '\n\nif __name__' + src[old_show.end():]

# Fix startup: after _watch_sensor_file, add after(200) to init both cards
src = src.replace(
    '        self.after(200, lambda: self._show(DATA[0]))',
    '        self.after(200, lambda: [self._show(DATA[0]), self._update_aqi_card(self._top_refs, DATA[0])])'
)

open("air_quality_app.py", "w", encoding="utf-8").write(src)
print("Done patching!")

import ast
try:
    ast.parse(src)
    print("Syntax OK")
except SyntaxError as e:
    print(f"Syntax error: {e}")
