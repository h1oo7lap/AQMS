# -*- coding: utf-8 -*-
"""
aqi_calculator.py – Tính toán AQI, phân loại mức ô nhiễm.
Tầng này thuần logic, KHÔNG phụ thuộc UI.
"""

# ─── Bảng phân loại AQI ────────────────────────────────────────────────────
LEVELS = [
    (50, "Tốt", "#27ae60"),
    (100, "Trung bình", "#f9a825"),
    (150, "Kém", "#e67e22"),
    (200, "Xấu", "#e74c3c"),
    (300, "Rất xấu", "#8e44ad"),
    (500, "Nguy hại", "#6b2d3e"),
]

# ─── Lời khuyên theo mức AQI ───────────────────────────────────────────────
ADVICE = {
    "Tốt": (
        "✔", "#27ae60",
        "Không khí trong lành.",
        "Thích hợp cho mọi hoạt động ngoài trời.",
    ),
    "Trung bình": (
        "✔", "#f9a825",
        "Không khí ở mức trung bình.",
        "Nên đeo khẩu trang khi ra ngoài.",
    ),
    "Kém": (
        "⚠", "#e67e22",
        "Không khí kém.",
        "Hạn chế ở ngoài, đặc biệt khi có bệnh hô hấp.",
    ),
    "Xấu": (
        "⚠", "#e74c3c",
        "Không khí ô nhiễm!",
        "Hạn chế ra ngoài, dùng máy lọc không khí.",
    ),
    "Rất xấu": ("⚠", "#8e44ad", "Không khí cực tệ.", "Không nên ra ngoài."),
    "Nguy hại": ("🚨", "#c62828", "NGUY HIỂM!", "Ở trong nhà tuyệt đối."),
}

# ─── Gradient cho thanh AQI ─────────────────────────────────────────────────
GRADIENT = [
    ("#27ae60", 0.17),
    ("#f9a825", 0.17),
    ("#e67e22", 0.17),
    ("#e74c3c", 0.17),
    ("#8e44ad", 0.16),
    ("#6b2d3e", 0.16),
]

AQI_RANGES = [(0, 50), (50, 100), (100, 150), (150, 200), (200, 300), (300, 500)]

# ─── Ngưỡng từng chất ô nhiễm ──────────────────────────────────────────────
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

# ─── Thông tin card chất ô nhiễm ───────────────────────────────────────────
# (tên hiển thị, mô tả, key trong data, đơn vị, icon, màu icon, màu nền)
POLL_CARDS = [
    ("PM2.5", "Bụi mịn", "PM25", "µg/m³", "💧", "#1565c0", "#e8f3fd"),
    ("PM10", "Bụi thô", "PM10", "µg/m³", "🌫", "#e65100", "#fff3e0"),
    ("NO2", "Khí NO₂", "NO2", "ppb", "🚗", "#c62828", "#fce4ec"),
    ("SO2", "Khí SO₂", "SO2", "ppb", "🏭", "#f57f17", "#fff8e1"),
    ("CO", "Khí CO", "CO", "ppb", "💨", "#2e7d32", "#e8f5e9"),
]

# ─── Ánh xạ màu mức → màu nền nhạt ────────────────────────────────────────
LEVEL_LIGHT = {
    "#27ae60": "#e8f5e9",
    "#f9a825": "#fffde7",
    "#e67e22": "#fff3e0",
    "#e74c3c": "#ffebee",
    "#8e44ad": "#f3e5f5",
    "#6b2d3e": "#fce4ec",
}


# ─── Hàm tính toán ─────────────────────────────────────────────────────────
def aqi_to_pct(aqi):
    """Chuyển giá trị AQI thành phần trăm (0.0 – 1.0) trên thanh gradient."""
    for i, (lo, hi) in enumerate(AQI_RANGES):
        if aqi <= hi:
            return (i + max(0.0, min(1.0, (aqi - lo) / (hi - lo)))) / len(AQI_RANGES)
    return 1.0


def aqi_info(aqi):
    """Trả về (nhãn, màu) tương ứng với giá trị AQI."""
    if isinstance(aqi, str):
        return "Đang tính...", "#9e9e9e"
    for lim, lbl, col in LEVELS:
        if aqi <= lim:
            return lbl, col
    return "Nguy hại", "#6b2d3e"


def poll_level(key, val):
    """Trả về (nhãn, màu) của chất ô nhiễm key ở giá trị val."""
    for lim, lbl, col in POLL_LEVELS.get(key, []):
        if val <= lim:
            return lbl, col
    return "Rất xấu", "#8e44ad"


def top_pollutant(row):
    """Tìm chất ô nhiễm chính (normalized cao nhất) trong 1 bản ghi."""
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


# ─── Công thức AQI theo EPA (dùng cho cảm biến) ───────────────────────────
def calc_aqi(C, Clow, Chigh, Ilow, Ihigh):
    """Công thức tính AQI chuẩn EPA."""
    return (Ihigh - Ilow) / (Chigh - Clow) * (C - Clow) + Ilow


def aqi_pm25(c):
    if c <= 12:
        return calc_aqi(c, 0, 12, 0, 50)
    elif c <= 35.4:
        return calc_aqi(c, 12.1, 35.4, 51, 100)
    elif c <= 55.4:
        return calc_aqi(c, 35.5, 55.4, 101, 150)
    elif c <= 150.4:
        return calc_aqi(c, 55.5, 150.4, 151, 200)
    else:
        return 300


def aqi_pm10(c):
    if c <= 54:
        return calc_aqi(c, 0, 54, 0, 50)
    elif c <= 154:
        return calc_aqi(c, 55, 154, 51, 100)
    elif c <= 254:
        return calc_aqi(c, 155, 254, 101, 150)
    else:
        return 300


def aqi_co(c):
    if c <= 4.4:
        return calc_aqi(c, 0, 4.4, 0, 50)
    elif c <= 9.4:
        return calc_aqi(c, 4.5, 9.4, 51, 100)
    else:
        return 150


def aqi_no2(c):
    if c <= 53:
        return calc_aqi(c, 0, 53, 0, 50)
    elif c <= 100:
        return calc_aqi(c, 54, 100, 51, 100)
    elif c <= 360:
        return calc_aqi(c, 101, 360, 101, 150)
    elif c <= 649:
        return calc_aqi(c, 361, 649, 151, 200)
    elif c <= 1249:
        return calc_aqi(c, 650, 1249, 201, 300)
    else:
        return 300


def aqi_so2(c):
    if c <= 35:
        return calc_aqi(c, 0, 35, 0, 50)
    elif c <= 75:
        return calc_aqi(c, 36, 75, 51, 100)
    elif c <= 185:
        return calc_aqi(c, 76, 185, 101, 150)
    elif c <= 304:
        return calc_aqi(c, 186, 304, 151, 200)
    elif c <= 604:
        return calc_aqi(c, 305, 604, 201, 300)
    else:
        return 300
