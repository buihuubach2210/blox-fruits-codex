# Blox Fruits Codex — Bản Tự Động Cập Nhật Value Hằng Ngày

## Bộ file gồm:
- `index.html`: Trang web Blox Fruits Codex (đã nối tự động đọc `values.json`).
- `values.json`: Dữ liệu bảng giá 43 Trái (Thường & Perm), 46 Skin & Limited, 9 Gamepass.
- `scripts/update_values.py`: Script tự động kéo giá mới mỗi ngày.
- `.github/workflows/update-values.yml`: Lịch tự chạy 07:00 sáng giờ Việt Nam hằng ngày trên GitHub Actions.

## Cách bật tự động cập nhật (2 phút, 100% miễn phí):
1. Tạo 1 repository mới (Public) trên **GitHub** (ví dụ `blox-fruits-codex`), giải nén file ZIP này và tải toàn bộ file/thư mục bên trong lên repo (giữ nguyên thư mục `.github/workflows/`).
2. Vào tab **Actions** trên GitHub → bật workflow **Cap Nhat Value Blox Fruits Hang Ngay** (có thể bấm **Run workflow** để thử chạy ngay).
3. Vào **Netlify** → **Add new site → Import an existing project → GitHub** → chọn repo `blox-fruits-codex` → bấm **Deploy** (hoặc bật **Settings → Pages** ngay trên GitHub).

Từ lúc đó, mỗi sáng 7h GitHub Actions tự cập nhật `values.json` và Netlify tự đẩy bản mới lên web của bạn!
