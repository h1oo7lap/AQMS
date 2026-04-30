# 📦 Backup v2 - Quan Trắc Chất Lượng Không Khí
## Ngày lưu: 30/03/2026 - 00:57

---

## ✅ Cách chạy

### 1. Lần đầu / Mở giao diện
Double-click **`SETUP_AND_RUN.bat`** → tự cài đặt + mở app

### 2. Cập nhật dữ liệu thực tế (chạy bất cứ lúc nào)
```
venv\Scripts\python.exe fetch_aqi.py
```
→ Giao diện tự động cập nhật sau **10 giây**

---

## 📁 Các file

| File | Mô tả |
|------|-------|
| `air_quality_app.py` | Giao diện chính |
| `fetch_aqi.py` | **[MỚI]** Lấy dữ liệu AQI thực tế từ API |
| `mock_data.py` | Dữ liệu mẫu dự báo |
| `requirements.txt` | Thư viện: customtkinter, Pillow, requests |
| `bg.png`, `sky_bg.png` | Ảnh nền |
| `sensor_data.json` | Dữ liệu cảm biến |
| `SETUP_AND_RUN.bat` | Script cài đặt & chạy 1-click |

---

## 🔄 Luồng hoạt động
```
fetch_aqi.py  →  live_data.json  →  air_quality_app.py (tự cập nhật)
```
