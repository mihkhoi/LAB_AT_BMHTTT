# 🔐 LAB 3: MÃ HÓA KHÓA CÔNG KHAI
**RSA – ECC (ECIES) – Hệ mã lai RSA + AES – Chữ ký số ECDSA – Microsoft SQL Server**

> **Học phần:** An toàn và Bảo mật Thông tin  
> **Sinh viên thực hiện:** Đinh Ngọc Minh Khôi – **MSSV:** `1150080140` – **Lớp:** `DH_CNPM2`

---

## 🎥 Video Demo Thực Hành

Xem toàn bộ quá trình chạy kiểm thử các thuật toán mật mã, giao diện Java Swing và lưu vết lịch sử trên Microsoft SQL Server tại đây:

👉 **Link YouTube:** [https://youtu.be/vvSP4ZzZN40](https://youtu.be/vvSP4ZzZN40)

---

## 📌 Giới thiệu dự án

Dự án **`LAB3_MaHoaKhoaCongKhai`** được xây dựng bằng ngôn ngữ **Java (JDK 17)** theo chuẩn **Apache Maven**, vận dụng trực tiếp các thư viện bảo mật chuẩn của Java (`java.security`, `javax.crypto`) kết hợp giao diện **Java Swing** và hệ quản trị cơ sở dữ liệu **Microsoft SQL Server** để lưu trữ, tra cứu nhật ký thao tác mật mã.

### Các chức năng chính
1. **Bài 3.1 – Mật mã RSA Console (`RSADemo`):**
   * Tạo cặp khóa RSA **2048 bit** và **3072 bit** với cơ chế đệm **RSA-OAEP (SHA-256)**.
   * Đo thời gian sinh khóa, độ dài bản mã Base64 và kiểm nghiệm giới hạn kích thước bản rõ (`190 byte` với RSA-2048 và `318 byte` với RSA-3072).
2. **Bài 3.2 – Mật mã RSA giao diện Swing (`frm_RSA`):**
   * Mã hóa và giải mã thông điệp trực quan; kiểm chứng tính ngẫu nhiên của đệm OAEP (cùng một bản rõ cho ra các bản mã khác nhau ở mỗi lần mã hóa).
3. **Bài 3.3 – Mật mã đường cong Elliptic (`frm_ECC`):**
   * Triển khai mô hình lai **ECIES** trên đường cong chuẩn **`secp256r1` (P-256)**: sinh khóa tạm (*ephemeral key*), thỏa thuận bí mật chung **ECDH**, dẫn xuất khóa **HKDF-SHA256** và mã hóa xác thực **AES-256-GCM**.
   * Hỗ trợ lưu/nạp cặp khóa (`Save Keys` / `Load Keys`) và phát hiện giải mã sai khóa (`AEADBadTagException`).
4. **Bài 3.4 – Hệ mã lai RSA + AES-256-GCM (`frm_RSA_AES`):**
   * Khắc phục giới hạn độ dài dữ liệu của RSA: dùng **AES-256-GCM** mã hóa văn bản dài (> 1.000 ký tự) và dùng **RSA-OAEP** mã hóa khóa phiên AES 32 byte.
   * Tích hợp nút **Sửa 1 ký tự bản mã** để kiểm chứng khả năng phát hiện xâm phạm tính toàn vẹn dữ liệu của AES-GCM.
5. **Bài 3.5 – Chữ ký số ECDSA (`frm_ECC_Signature`):**
   * Ký số thông điệp bằng khóa riêng và xác minh bằng khóa công khai với thuật toán **`SHA256withECDSA`**.
   * Hiển thị trực quan trạng thái **`VALID`** (hợp lệ) và **`INVALID`** (khi thông điệp hoặc khóa bị thay đổi).
6. **Tích hợp Menu chính & SQL Server (`frm_Menu`, `frm_KetNoiSQL`, `frm_LichSu`):**
   * Điều phối toàn bộ các bài thực hành từ một cửa sổ trung tâm.
   * Kết nối SQL Server qua JDBC, tự động ghi nhận lịch sử các thao tác (`ENCRYPT`, `DECRYPT`, `SIGN`, `VERIFY`) vào bảng `dbo.History`.

---

## 🛠️ Công nghệ & Thư viện sử dụng

* **Ngôn ngữ & JDK:** Java 17 (`maven.compiler.release = 17`)
* **IDE & Quản lý dự án:** Apache NetBeans IDE, Apache Maven (`vn.edu.lab:LAB3_MaHoaKhoaCongKhai:1.0-SNAPSHOT`)
* **Giao diện đồ họa:** Java Swing (`JFrame`)
* **Cơ sở dữ liệu:** Microsoft SQL Server (TCP/IP Port `14333`)
* **Thư viện JDBC:** `com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre11`

---

## 📂 Cấu trúc mã nguồn (`package week_03`)

```text
LAB3_MaHoaKhoaCongKhai/
├── pom.xml                             # Cấu hình Maven & dependency mssql-jdbc
└── src/main/java/week_03/
    ├── CryptoSupport.java              # Tiện ích Base64, UTF-8, AES-256-GCM, HKDF-SHA256, xử lý tệp khóa
    ├── FileTextIO.java                 # Đọc/ghi tệp văn bản & tệp khóa (.txt) qua JFileChooser
    ├── DbConfig.java                   # Quản lý cấu hình & mở kết nối JDBC tới SQL Server
    ├── HistoryDao.java                 # Thao tác INSERT/SELECT lịch sử trên bảng dbo.History
    ├── RSACipher.java                  # Xử lý thuật toán RSA-OAEP (SHA-256)
    ├── RSADemo.java                    # Chương trình Console kiểm thử RSA 2048/3072 bit (Bài 3.1)
    ├── ECCCipher.java                  # Xử lý mã hóa ECIES: ECDH (secp256r1) + HKDF + AES-GCM
    ├── RSA_AES_Cipher.java             # Xử lý hệ mã lai RSA-OAEP + AES-256-GCM
    ├── ECCSignature.java               # Xử lý ký số & xác minh chữ ký SHA256withECDSA
    ├── frm_Menu.java                   # Cửa sổ menu chính của ứng dụng (Main Class)
    ├── frm_RSA.java                    # Giao diện Bài 3.2 - RSA Swing
    ├── frm_ECC.java                    # Giao diện Bài 3.3 - ECC Cipher
    ├── frm_RSA_AES.java                # Giao diện Bài 3.4 - Hệ mã lai RSA + AES
    ├── frm_ECC_Signature.java          # Giao diện Bài 3.5 - Chữ ký số ECDSA
    ├── frm_KetNoiSQL.java              # Giao diện cấu hình & kiểm tra kết nối SQL Server
    └── frm_LichSu.java                 # Giao diện tra cứu lịch sử thao tác từ SQL Server
```

---

## 🚀 Hướng dẫn cài đặt và chạy chương trình

### 1. Thiết lập cơ sở dữ liệu Microsoft SQL Server
1. Mở **SQL Server Configuration Manager**, bật **TCP/IP** cho instance SQL Server và cấu hình cổng tĩnh **`14333`** tại mục *IPAll -> TCP Port*.
2. Bật chế độ xác thực hỗn hợp (**SQL Server and Windows Authentication mode**) và khởi động lại dịch vụ SQL Server.
3. Mở **SSMS**, chạy các script khởi tạo cơ sở dữ liệu `LAB3_MaHoaKhoaCongKhai`, bảng `dbo.History` và tài khoản thực hành `lab3_user` (cấp quyền `SELECT, INSERT` trên `dbo.History`).

### 2. Biên dịch và chạy ứng dụng Java
1. Mở project **`LAB3_MaHoaKhoaCongKhai`** trong **Apache NetBeans IDE**.
2. Nhấp chuột phải vào tên project chọn **Clean and Build** (`Shift + F11`) để Maven tải thư viện `mssql-jdbc` và biên dịch mã nguồn.
3. Chạy chương trình:
   * **Chạy toàn bộ hệ thống (Giao diện chính):** Nhấn **`F6`** (*Run Project*) để mở `frm_Menu`.
   * **Chạy Bài 3.1 (Console):** Nhấp chuột phải vào `RSADemo.java` chọn **Run File** (`Shift + F6`).
4. Trên `frm_Menu`, mở **Kết nối SQL Server**, nhập thông tin kết nối (`127.0.0.1`, port `14333`, database `LAB3_MaHoaKhoaCongKhai`, user `lab3_user`) và nhấn **Test Connection** trước khi thực hiện các thao tác cần ghi nhật ký.

---

## 🔒 Lưu ý bảo mật
* Không lưu cứng mật khẩu kết nối SQL Server vào mã nguồn hoặc tệp cấu hình; mật khẩu chỉ được giữ tạm trong bộ nhớ (`char[]`) trong phiên làm việc của ứng dụng.
* Các tệp khóa xuất ra từ chức năng **Save Keys** (`ecc_keys.txt`, `rsa_aes_keys.txt`, `ecdsa_keys.txt`) chỉ phục vụ mục đích kiểm thử học tập và không được chia sẻ dòng `PRIVATE=` ra môi trường công cộng.