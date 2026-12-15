# Lab 6: An toàn mạng và Giám sát hệ thống (Network Security & System Monitoring)

* **Họ và tên sinh viên:** Đinh Ngọc Minh Khôi
* **MSSV:** `1150080140`
* **Lớp:** CNPM2
* **Ngày thực hành:** 15/12/2026
* **Video Demo thực hành:** [Xem video hướng dẫn & demo trên YouTube](https://youtu.be/ssVcJJJo_vQ)

---

## 1. Giới thiệu

Dự án này tổng hợp các bài thực hành thuộc **Lab 6 – Học phần Thực hành Bảo mật thông tin nâng cao**, tập trung vào việc xây dựng máy chủ HTTP cơ bản, phân tích giao thức mạng tầng thấp (ARP, TCP, ICMP) bằng thư viện `Scapy`, quét cổng TCP cục bộ bằng `socket`, và giám sát tài nguyên hệ thống với `psutil`.

---

## 2. Cấu trúc thư mục

```text
Lab06_1150080140/
├── icmp/
│   ├── icmp_listen.py           # Bắt gói tin ICMP Echo Request/Reply trên Loopback
│   └── icmp_change.py           # Đọc gói gốc, sửa payload và tính lại checksum ngoại tuyến
├── mo_rong/                     # Thư mục bài tập mở rộng
├── monitor/
│   ├── monitor_b1.py            # Đo nhanh thông số CPU và RAM tức thời
│   ├── monitor.py               # Ghi nhật ký tài nguyên hệ thống (3 mẫu, mỗi mẫu cách 10s)
│   ├── get_chat_id.py           # Lấy Chat ID từ Telegram Bot API
│   ├── send_test.py             # Gửi tin nhắn kiểm thử qua Telegram Bot
│   ├── monitor-bot.py           # Gửi báo cáo CPU/RAM định kỳ qua Telegram Bot
│   └── monitor-bot-offline.py   # Tạo bản tin giám sát CPU/RAM cục bộ (nhánh ngoại tuyến)
├── netcapture/
│   └── network_capture.py       # Bắt gói TCP và quan sát bắt tay 3 bước trên Loopback
├── netscanner/
│   └── network_scanner.py       # Gửi ARP Request tìm địa chỉ MAC của Default Gateway
├── portscanner/
│   └── port_scanner.py          # Quét trạng thái các cổng TCP (80, 443, 8080) trên localhost
├── webserver/
│   ├── webserver_b1.py          # Web Server bậc 1: Trả về văn bản thuần túy (HTTP 200)
│   ├── webserver.py             # Web Server bậc 2: Phân nhánh đường dẫn (200 / 404)
│   ├── webserver-html.py        # Web Server bậc 3: Phục vụ trang HTML tĩnh
│   ├── index.html               # Giao diện trang chủ
│   └── admin.html               # Giao diện trang quản trị thử nghiệm
├── hello.py                     # Kiểm tra chạy Python cơ bản
├── python_co_ban.py             # Ôn tập cú pháp Python cơ bản
├── kiem_tra_moi_truong.py       # Kiểm tra phiên bản Python, thư viện, Npcap và card mạng
├── requirements.txt             # Danh sách các gói thư viện cần thiết
└── README.md                    # Tài liệu hướng dẫn dự án
```

---

## 3. Yêu cầu hệ thống & Cài đặt

### Yêu cầu môi trường
* **Hệ điều hành:** Windows 10 / Windows 11
* **Ngôn ngữ:** Python `3.12.10`
* **Driver mạng:** [Npcap](https://npcap.com/) (đã bật tùy chọn hỗ trợ giao diện Loopback)

### Các bước cài đặt
1. Mở PowerShell tại thư mục gốc của dự án và tạo môi trường ảo `.venv`:
   ```powershell
   py -3.12 -m venv .venv
   ```
2. Cài đặt đầy đủ các thư viện phụ thuộc (`scapy`, `requests`, `psutil`, `python-telegram-bot`):
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
3. Kiểm tra tính sẵn sàng của môi trường:
   ```powershell
   .\.venv\Scripts\python.exe .\kiem_tra_moi_truong.py
   ```

---

## 4. Hướng dẫn chạy các bài thực hành

### Bài 01: Tạo Web Server (3 bậc)
* **Chạy Web Server bậc 3 (phục vụ HTML):**
  ```powershell
  .\.venv\Scripts\python.exe .\webserver\webserver-html.py
  ```
* Truy cập trình duyệt tại `http://127.0.0.1:8080/` (trang chủ), `http://127.0.0.1:8080/admin` (trang quản trị) hoặc `http://127.0.0.1:8080/missing` (kiểm tra mã lỗi `404`).

### Bài 02: Đối chiếu IP và MAC của Gateway
* Quét địa chỉ MAC của Default Gateway trên mạng nội bộ và đối chiếu với bộ nhớ đệm ARP của Windows:
  ```powershell
  .\.venv\Scripts\python.exe .\netscanner\network_scanner.py
  arp -a
  ```

### Bài 03: Bắt gói TCP trên Loopback
* Khởi chạy trình lắng nghe gói tin TCP trên cổng `8080` (trong khi Web Server đang bật) và tải trang web để quan sát quá trình bắt tay 3 bước (`Flags=S`, `Flags=SA`, `Flags=A`):
  ```powershell
  .\.venv\Scripts\python.exe .\netcapture\network_capture.py
  ```

### Bài 04: Kiểm tra cổng trước và sau khi dừng server
* Quét trạng thái mở/đóng của các cổng `80`, `443`, `8080` trên `127.0.0.1`:
  ```powershell
  .\.venv\Scripts\python.exe .\portscanner\port_scanner.py
  ```

### Bài 05: Quan sát ping và chỉnh sửa bản sao ICMP
1. **Bắt gói ICMP trên Loopback** (mở 2 cửa sổ Terminal chạy song song):
   ```powershell
   # Terminal A
   .\.venv\Scripts\python.exe .\icmp\icmp_listen.py

   # Terminal B
   ping -n 3 127.0.0.1
   ```
2. **Chỉnh sửa payload và tính lại checksum ngoại tuyến:**
   ```powershell
   .\.venv\Scripts\python.exe .\icmp\icmp_change.py
   ```

### Bài 06: Giám sát hệ thống và tạo thông báo định kỳ
1. **Ghi nhật ký tài nguyên hệ thống (CPU, RAM, Disk, Network, Processes):**
   ```powershell
   .\.venv\Scripts\python.exe .\monitor\monitor.py
   ```
2. **Tạo thông báo giám sát định kỳ (Nhánh ngoại tuyến – Phần E):**
   ```powershell
   .\.venv\Scripts\python.exe .\monitor\monitor-bot-offline.py
   ```
   *(Lưu ý: Do tài khoản Telegram mới đăng ký đang trong thời gian chờ xét duyệt tạo bot qua `@BotFather`, bài thực hành sử dụng nhánh ngoại tuyến `monitor-bot-offline.py` để tạo 3 mẫu bản tin cục bộ theo chu kỳ 60 giây).*

---

## 5. Tài liệu & Video minh chứng

* **Video Demo đầy đủ các bước thực hành:** https://youtu.be/ssVcJJJo_vQ
* **Báo cáo chi tiết:** `Lab15_CNPM2_1150080140_DinhNgocMinhKhoi_HoanChinh.docx`