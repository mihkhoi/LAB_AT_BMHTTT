# LAB 2: MÃ HÓA ĐỐI XỨNG HIỆN ĐẠI

Bài thực hành học phần **An toàn và Bảo mật Thông tin** – Triển khai ứng dụng mã hóa, giải mã dữ liệu bằng các thuật toán đối xứng hiện đại (DES, TripleDES, AES-GCM, RC4, Twofish, AES-CTR, AES-CBC) kết hợp quản lý tài khoản và lưu lịch sử thao tác trên Microsoft SQL Server.

## 👤 Thông tin sinh viên

* **Họ và tên:** Đinh Ngọc Minh Khôi

* **MSSV:** `1150080140`

* **Lớp:** `DH_CNPM2`

* **Repository:** `LAB2_1150080140_DinhNgocMinhKhoi`

## 🎬 Video Demo thực hành

👉 **Link YouTube Demo:** [Xem Video Demo LAB 2 - Mã hóa đối xứng hiện đại](https://youtu.be/OmUyZPYjwCk)

## 📂 Cấu trúc thư mục dự án

```
LAB2_1150080140_DinhNgocMinhKhoi/
├── LAB2_MaHoaHienDai/           # Project Java Maven (Apache NetBeans)
│   ├── pom.xml                  # Khai báo thư viện mssql-jdbc & BouncyCastle
│   └── src/main/java/week_02/   # Mã nguồn các lớp thuật toán và giao diện Swing (.java, .form)
├── LAB2_Python/                 # Bài nâng cao 02 bằng Python
│   └── aes_cbc_gui.py           # Giao diện Tkinter mã hóa/giải mã AES-256-CBC
├── SQL_Scripts/                 # Các tệp kịch bản khởi tạo & kiểm tra CSDL SQL Server
│   ├── 01_Tao_CSDL.sql
│   ├── 02_Tao_Tai_Khoan_SQL.sql
│   └── 03_Kiem_Tra_Du_Lieu.sql
├── Screenshots/                 # Hình ảnh kết quả kiểm thử các chức năng
└── README.md                    # Tài liệu hướng dẫn

```

## 🛠️ Yêu cầu môi trường

* **Java Development Kit (JDK):** Phiên bản 17 hoặc 21

* **IDE:** Apache NetBeans 20 trở lên (hỗ trợ Maven)

* **Hệ quản trị CSDL:** Microsoft SQL Server Express + SSMS (cấu hình cổng TCP/IP cố định `14333`)

* **Python:** Phiên bản 3.10 trở lên (kèm thư viện `cryptography`)

## 🚀 Hướng dẫn cài đặt và chạy chương trình

### 1. Khởi tạo Cơ sở dữ liệu (SQL Server)

1. Mở **SQL Server Configuration Manager**, bật giao thức **TCP/IP = Enabled** cho `SQLEXPRESS`, đặt **TCP Port = `14333`** ở mục `IPAll` và khởi động lại dịch vụ SQL Server.

2. Mở **SQL Server Management Studio (SSMS)** bằng quyền quản trị, chạy lần lượt tệp `01_Tao_CSDL.sql` (tạo CSDL `LAB2_MaHoaHienDai`, bảng `dbo.app_users` và `dbo.crypto_history`) và tệp `02_Tao_Tai_Khoan_SQL.sql` (tạo tài khoản thực hành `lab2_user`).

### 2. Chạy ứng dụng Java Swing (NetBeans)

1. Mở **Apache NetBeans** $\rightarrow$ chọn **File** $\rightarrow$ **Open Project...** $\rightarrow$ trỏ đến thư mục `LAB2_MaHoaHienDai`.

2. Nhấp chuột phải vào project $\rightarrow$ chọn **Clean and Build** (`Shift + F11`) để Maven tải đầy đủ thư viện `mssql-jdbc` và `bcprov-jdk18on`.

3. Nhấn **`F6`** (**Run Project**) để khởi chạy cửa sổ điều hướng chính `frm_Menu`.

4. Chọn **Kết nối SQL Server**, nhập thông tin kết nối (`Server: 127.0.0.1`, `Port: 14333`, `Database: LAB2_MaHoaHienDai`, `User: lab2_user`, nhập mật khẩu đã cấu hình trên máy) và bấm **Test Connection** trước khi sử dụng các chức năng lưu lịch sử và đăng ký/đăng nhập.

### 3. Chạy bài nâng cao 02 bằng Python (`aes_cbc_gui.py`)

Mở Terminal / PowerShell tại thư mục `LAB2_Python` và chạy các lệnh sau:

```
# Cài đặt thư viện mã hóa
py -m pip install cryptography

# Chạy bộ kiểm thử tự động (Self-test)
py aes_cbc_gui.py --self-test

# Khởi chạy giao diện đồ họa AES-256-CBC
py aes_cbc_gui.py

```

## ✨ Các chức năng chính đã hoàn thiện

* **2.1 DES:** Mã hóa/giải mã khối 64-bit chế độ CBC, đệm PKCS5, IV ngẫu nhiên 8 byte, lưu/mở tệp `.txt`.

* **2.2 TripleDES (3DES):** Mã hóa/giải mã 3 vòng DES với khóa 24 byte, kiểm tra chặt chẽ độ dài khóa.

* **2.3 AES-256-GCM + SQL Server:** Đăng ký, đăng nhập tài khoản lưu mật khẩu băm `PBKDF2-HMAC-SHA256` (120.000 vòng + Salt); cấp phiên làm việc `Ticket` 128-bit và ghi nhật ký thao tác vào SQL Server.

* **2.4 RC4:** Mã dòng KSA + PRGA xuất kết quả định dạng thập lục phân (HEX).

* **2.5 Twofish:** Mã hóa khối sử dụng thư viện BouncyCastle, sinh IV ngẫu nhiên 16 byte, lưu và khôi phục kèm IV từ tệp.

* **2.6 Bài tập nâng cao:** Triển khai chế độ **AES-256-CTR** (Java) và **AES-256-CBC** (Python Tkinter).