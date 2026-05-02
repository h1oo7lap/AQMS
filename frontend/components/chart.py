# -*- coding: utf-8 -*-
import tkinter as tk
import customtkinter as ctk
from datetime import datetime, timedelta
from backend.aqi_calculator import aqi_info

_VN_DAYS = ["Th\u1ee9 2", "Th\u1ee9 3", "Th\u1ee9 4", "Th\u1ee9 5", "Th\u1ee9 6", "Th\u1ee9 7", "CN"]

def _parse_date(date_str):
    """Parse 'dd-Mon' -> datetime (nam hien tai)."""
    try:
        year = datetime.now().year
        dt = datetime.strptime(date_str + f"-{year}", "%d-%b-%Y")
        return dt
    except Exception:
        return None


def build_chart(parent):
    chart_card = ctk.CTkFrame(parent, fg_color="white", corner_radius=16,
                              border_width=1, border_color="#dde4f0")
    chart_card.grid(row=2, column=0, sticky="nsew")
    chart_card.columnconfigure(0, weight=1)
    chart_card.rowconfigure(1, weight=1)

    ch_hdr = ctk.CTkFrame(chart_card, fg_color="transparent")
    ch_hdr.pack(fill="x", padx=16, pady=(10, 0))
    ctk.CTkLabel(ch_hdr,
                 text="\U0001f4c8  D\u1ef0 B\u00c1O AQI THEO TU\u1ea6N",
                 font=ctk.CTkFont(size=12, weight="bold"),
                 text_color="#5c7a9a").pack(expand=True)

    chart_cv = tk.Canvas(chart_card, bg="white", highlightthickness=0, bd=0)
    chart_cv.pack(fill="both", expand=True, padx=12, pady=(6, 10))

    state = {"days": [], "cur": ""}

    def draw_chart(e=None):
        cv   = chart_cv
        days = state["days"]
        cur  = state["cur"]
        cv.delete("all")
        cw = cv.winfo_width()  or 400
        ch = cv.winfo_height() or 160

        N  = 7
        pl, pr, pt, pb = 8, 8, 22, 44
        slot = (cw - pl - pr) / N
        bw2  = max(10, slot * 0.62)

        # ----- Xac dinh tuan (Thu 2 -> CN) chua ngay dau tien -----
        monday = None
        if days:
            first_dt = _parse_date(days[0].get("date", ""))
            if first_dt:
                # lui ve Thu 2 cua tuan chua ngay nay
                monday = first_dt - timedelta(days=first_dt.weekday())

        # Tao luoi 7 o (index 0 = Thu 2 ... 6 = CN)
        grid_data  = [None] * 7   # du lieu ngay tuong ung
        grid_label = [""] * 7     # chuoi ngay (dd-Mon) cho moi o

        if monday:
            for i in range(7):
                grid_label[i] = (monday + timedelta(days=i)).strftime("%d-%b")

        # Map du lieu vao dung o weekday
        for d in days:
            dt = _parse_date(d.get("date", ""))
            if dt:
                wd = dt.weekday()   # 0=Mon, 6=Sun
                if 0 <= wd <= 6:
                    grid_data[wd] = d

        # Max AQI de tinh chieu cao cot
        real_aqis = [
            gd["AQI"] for gd in grid_data
            if gd and isinstance(gd.get("AQI"), (int, float))
        ]
        mxq = max(10, max(real_aqis)) * 1.18 if real_aqis else 100

        for i in range(N):
            cx2      = pl + (i + 0.5) * slot
            d        = grid_data[i]
            date_str = grid_label[i]
            wday     = _VN_DAYS[i]

            if d is not None:
                aqi = d.get("AQI", 0)
                if isinstance(aqi, (int, float)):
                    _, bc = aqi_info(aqi)
                    bh  = max(6, int((aqi / mxq) * (ch - pt - pb)))
                    by0 = ch - pb - bh
                    by1 = ch - pb

                    cv.create_rectangle(cx2 - bw2/2, by0, cx2 + bw2/2, by1,
                                        fill=bc, outline="")
                    cv.create_text(cx2, by0 - 3, text=str(aqi),
                                   fill="#333", font=("Segoe UI", 9, "bold"), anchor="s")
                    # Vien xanh khi la ngay dang chon
                    if d.get("date", "") == cur:
                        cv.create_rectangle(cx2 - bw2/2 - 2, by0 - 2,
                                            cx2 + bw2/2 + 2, by1 + 2,
                                            outline="#1565c0", width=2)
                else:
                    # Du lieu chua co (chua du bao)
                    by0 = ch - pb - max(6, int((ch - pt - pb) * 0.25))
                    by1 = ch - pb
                    cv.create_rectangle(cx2 - bw2/2, by0, cx2 + bw2/2, by1,
                                        fill="#e0e0e0", outline="")
                    cv.create_text(cx2, by0 - 3, text="",
                                   fill="#aaa", font=("Segoe UI", 9, "bold"), anchor="s")
            else:
                # O trong (ngay ngoai pham vi du bao)
                by0 = ch - pb - max(6, int((ch - pt - pb) * 0.12))
                by1 = ch - pb
                cv.create_rectangle(cx2 - bw2/2, by0, cx2 + bw2/2, by1,
                                    fill="#f0f0f0", outline="")

            # Dong 1: ten thu co dinh (Thu 2 ... CN)
            cv.create_text(cx2, ch - pb + 10, text=wday,
                           fill="#1565c0", font=("Segoe UI", 10, "bold"), anchor="n")
            # Dong 2: ngay (dd-Mon)
            cv.create_text(cx2, ch - pb + 27, text=date_str,
                           fill="#555", font=("Segoe UI", 10), anchor="n")

    chart_cv.bind("<Configure>", draw_chart)

    return chart_cv, state, draw_chart
