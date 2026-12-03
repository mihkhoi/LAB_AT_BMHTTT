# LAB 4 – TRAO ĐỔI KHÓA DIFFIE–HELLMAN VÀ TCP SOCKET

> **Học phần:** An toàn và Bảo mật Thông tin  
> **Sinh viên thực hiện:** Đinh Ngọc Minh Khôi  
> **MSSV:** 1150080140 | **Lớp:** DH_CNPM2  
> **Giảng viên hướng dẫn:** ThS. Huỳnh Kòm  

---

## 🎥 Video Demo

Xem video chạy thử đầy đủ các chức năng của chương trình tại đây:  
👉 **[Video Demo LAB 4 – Diffie-Hellman & TCP Socket (YouTube)](https://youtu.be/pWfUMP_qWuQ)**

---

## 📌 Tổng quan dự án

Project Maven **`LAB4_DHSocket`** (package `week_04`) triển khai giao thức trao đổi khóa công khai **Diffie–Hellman (2048-bit)** kết hợp mã hóa đối xứng (**DES** và **AES-GCM**) trên hai mô hình:
1. **Bài 4.1 (Trao đổi khóa qua tệp cục bộ):** Alice – Bob trao đổi khóa công khai (`A.pub`, `B.pub`), đối chiếu vân tay SHA-256, dẫn xuất khóa DES 8-byte (`A.txt`, `B.txt`) và mã hóa/giải mã văn bản trên form `frm_DESCS`.
2. **Bài 4.2 (Truyền thông bảo mật qua TCP Socket):** Tự động bắt tay Diffie–Hellman qua cổng `12345`, dẫn xuất khóa phiên AES 128-bit và mã hóa toàn bộ thông điệp bằng **AES/GCM/NoPadding** (hỗ trợ cả chế độ dòng lệnh CLI và giao diện Java Swing đa luồng).
3. **Tích hợp Microsoft SQL Server:** Ghi nhận siêu dữ liệu lịch sử thao tác (`actor`, `action_name`, `result_status`) vào bảng `dbo.EventHistory` (tuyệt đối không lưu bản rõ, khóa riêng hay bí mật chung).

---

## 🛠️ Công nghệ & Yêu cầu môi trường

- **Ngôn ngữ:** Java 17 (JDK 17+)
- **Build tool:** Apache Maven
- **Giao diện:** Java Swing (NetBeans GUI Builder)
- **Bảo mật:** Java Cryptography Architecture (DH 2048-bit, SHA-256, DES/CBC/PKCS5Padding, AES/GCM/NoPadding)
- **Cơ sở dữ liệu:** Microsoft SQL Server (driver `com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre11`)

---

## 📂 Cấu trúc mã nguồn (`src/main/java/week_04`)

| Tệp tin | Mô tả chức năng |
| :--- | :--- |
| `CryptoUtil.java` | Tiện ích Diffie–Hellman, SHA-256 fingerprint, dẫn xuất khóa DES/AES, mã hóa/giải mã DES-CBC và AES-GCM. |
| `LocalExchange.java` | Đọc/ghi khóa công khai (`A.pub`, `B.pub`) và khóa DES (`A.txt`, `B.txt`) trong thư mục `data_lab4/`. |
| `FileTextIO.java` | Hộp thoại mở/lưu tệp văn bản `.txt` (UTF-8) cho các form. |
| `DbConfig.java` | Quản lý cấu hình kết nối JDBC tới SQL Server trong bộ nhớ phiên chạy. |
| `HistoryDao.java` | Thao tác `INSERT`/`SELECT` bảng `dbo.EventHistory` bằng `PreparedStatement`. |
| `SocketProtocol.java` | Giao thức bắt tay Diffie–Hellman và kênh truyền mã hóa AES-GCM qua TCP Socket. |
| `ServerWorker.java` | Luồng nền (background thread) chạy TCP Server để không làm treo giao diện Swing. |
| `socket_Server.java` & `socket_Client.java` | Phiên bản TCP Socket chạy dòng lệnh (CLI). |
| `frm_Menu.java` | **Cửa sổ chính (`mainClass`)** điều phối mở toàn bộ 7 form chức năng. |
| `frm_Alice.java` & `frm_Bob.java` | Giao diện trao đổi khóa Diffie–Hellman giữa Alice và Bob. |
| `frm_DESCS.java` | Giao diện mã hóa/giải mã DES bằng khóa chung từ `A.txt` / `B.txt`. |
| `frm_socket_Server.java` & `frm_socket_Client.java` | Giao diện TCP Socket Server và Client (DH + AES-GCM). |
| `frm_KetNoiSQL.java` & `frm_LichSu.java` | Giao diện kiểm thử kết nối SQL Server và xem lịch sử thao tác. |

---

## 🚀 Hướng dẫn cài đặt và chạy chương trình

### 1. Thiết lập SQL Server (Tùy chọn nếu muốn lưu lịch sử)
Chạy các script tạo CSDL `LAB4_DHSocket`, bảng `dbo.EventHistory` và tài khoản `lab4_user` (mật khẩu lab: `LabUser@2026`, cổng TCP: `14333`) trong **SSMS**.

### 2. Build & Chạy ứng dụng trên NetBeans
1. Mở project **`LAB4_DHSocket`** bằng Apache NetBeans IDE.
2. Nhấn **`Shift + F11`** (*Clean and Build*) để tải thư viện `mssql-jdbc` và biên dịch project.
3. Nhấn **`F6`** (*Run Project*) để khởi chạy cửa sổ chính **`frm_Menu`**.

### 3. Thứ tự kiểm thử nhanh từ `frm_Menu`
- **Kết nối SQL Server:** Nhập mật khẩu `LabUser@2026` → bấm **Test Connection**.
- **Bài 4.1 (Alice – Bob – DESCS):**
  1. Mở **4.1 Alice** → bấm `Alice's Key Generate`.
  2. Mở **4.1 Bob** → bấm `Bob's Key Generate`.
  3. Cả hai bên bấm `Display` → `Make Secret Key` (đối chiếu **Vân tay SHA-256** khớp nhau) → `Encrypt Secret Key`.
  4. Mở **4.1 DESCS** → `Open Alice's Key` → nhập Plaintext → `Encrypt` → xóa Plaintext → `Open Bob's Key` → `Decrypt`.
- **Bài 4.2 (TCP Socket):**
  1. Mở **4.2 Socket Server** → bấm `Start` (cổng `12345`).
  2. Mở **4.2 Socket Client** → bấm `Connect` → nhập thông điệp tiếng Việt → `Send to Server`.
- **Xem lịch sử:** Bấm **Xem lịch sử** trên `frm_Menu` để kiểm tra các sự kiện đã ghi vào `dbo.EventHistory`.