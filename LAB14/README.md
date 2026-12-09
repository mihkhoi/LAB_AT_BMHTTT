# LAB14 – Hàm băm, chứng chỉ số và BCrypt

Bài thực hành học phần **An toàn và bảo mật thông tin**, triển khai nội dung LAB 5 bằng Java Swing và Microsoft SQL Server.

## Thông tin sinh viên

| Nội dung | Thông tin |
| --- | --- |
| Họ và tên | Đinh Ngọc Minh Khôi |
| MSSV | 1150080140 |
| Lớp | DH_CNPM2 |
| Dự án | LAB5_HamBam |
| Package | week_05 |

## Video demo

▶️ **[Xem video demo trên YouTube](https://youtu.be/ly7zWA_YMoM)**

## Chức năng

| Chức năng | Mô tả |
| --- | --- |
| MD5 | Băm văn bản, hiển thị kết quả HEX gồm 32 ký tự. |
| SHA | Tính SHA-1, SHA-256 và SHA-512 với độ dài lần lượt 40, 64 và 128 ký tự HEX. |
| File Hash | Tính SHA-256 của tệp, lưu tệp `.sha256` và kiểm tra toàn vẹn bằng kết quả MATCH/MISMATCH. |
| Chứng chỉ X.509 | Tạo chứng chỉ tự ký với RSA 2048 và SHA256withRSA; hiển thị thông tin và xuất PEM. |
| BCrypt | Băm mật khẩu với salt ngẫu nhiên, cost 12; xác minh mật khẩu và kiểm tra độ dài tối thiểu 8 ký tự khi băm. |
| Đăng ký, đăng nhập SQL | Lưu chuỗi BCrypt vào SQL Server và xác minh thông tin đăng nhập. |
| Lịch sử | Lưu, xem lịch sử băm và thông tin chứng chỉ. |

MD5 và SHA-1 được dùng để minh họa trong bài học. Chức năng lưu mật khẩu sử dụng BCrypt.

## Cấu trúc thư mục

| Đường dẫn | Nội dung |
| --- | --- |
| `LAB5_HamBam/pom.xml` | Cấu hình Maven, Java 17 và các thư viện. |
| `LAB5_HamBam/src/main/java/week_05/` | Mã nguồn xử lý, các form Swing và lớp truy cập dữ liệu. |
| `SQLQuery1.sql` | Tạo cơ sở dữ liệu và ba bảng. |
| `SQLQuery2.sql` | Tạo tài khoản SQL và cấp quyền SELECT, INSERT. |
| `SQLQuery3.sql` | Truy vấn kiểm tra dữ liệu thực hành. |
| `hopdong.txt` | Tệp mẫu kiểm tra toàn vẹn. |
| `hopdong.txt.sha256` | Giá trị SHA-256 đã lưu của tệp mẫu. |
| `lab5_certificate.crt` | Chứng chỉ được xuất trong quá trình thực hành. |
| `Lab14_CNPM2_1150080140_DinhNgocMinhKhoi.docx` | Báo cáo và ảnh minh chứng. |

## Môi trường

- JDK 17 trở lên, biên dịch với mức Java 17.
- Apache NetBeans hoặc IDE hỗ trợ dự án Maven.
- Maven để tải thư viện và biên dịch.
- Microsoft SQL Server và SQL Server Management Studio (SSMS) cho các chức năng dữ liệu.
- Thư viện khai báo trong `pom.xml`: Microsoft JDBC Driver 12.8.1.jre11, Bouncy Castle 1.78.1 và jBCrypt 0.4.

## Hướng dẫn chạy

### 1. Chuẩn bị SQL Server

1. Mở SSMS và kết nối SQL Server bằng tài khoản có quyền tạo database, bảng và login.
2. Chạy `SQLQuery1.sql` để tạo database `LAB5_HamBam` cùng ba bảng `HashHistory`, `PasswordUsers`, `CertificateHistory`.
3. Kiểm tra thông tin tài khoản trong `SQLQuery2.sql`, đặt mật khẩu phù hợp với môi trường của bạn rồi chạy script để tạo `lab5_user` và cấp quyền.
4. Đảm bảo SQL Server cho phép kết nối TCP/IP và đăng nhập bằng tài khoản SQL nếu dùng cấu hình này.

### 2. Mở ứng dụng

**Trong NetBeans:** chọn **File → Open Project**, mở thư mục `LAB5_HamBam`, chờ Maven tải thư viện rồi chạy lớp `week_05.frm_Menu`.

**Bằng terminal:** đứng tại thư mục LAB14 và chạy:

```bash
cd LAB5_HamBam
mvn clean compile
mvn org.codehaus.mojo:exec-maven-plugin:3.6.3:java -Dexec.mainClass=week_05.frm_Menu
```

### 3. Kết nối cơ sở dữ liệu trong ứng dụng

Từ menu chính, chọn **Kết nối SQL Server**, nhập thông tin rồi bấm **Test Connection**.

| Trường | Giá trị mẫu của bài thực hành |
| --- | --- |
| Server | `127.0.0.1` |
| Port | `14333` |
| Database | `LAB5_HamBam` |
| User | `lab5_user` |
| Password | Mật khẩu đã cấu hình trong `SQLQuery2.sql`. |

Thay Server và Port theo SQL Server trên máy của bạn. Cổng `14333` là cấu hình mẫu của bài thực hành. Mở các chức năng từ cùng menu để sử dụng cấu hình kết nối trong cùng lần chạy.

## Các bước kiểm thử

1. **MD5/SHA:** nhập `abc` và kiểm tra kết quả; thay đổi thành `abd` để quan sát giá trị băm thay đổi. Thử thêm văn bản tiếng Việt.
2. **File Hash:** chọn `hopdong.txt`, bấm **File Hash → Save Hash → Verify Hash** để nhận MATCH. Sửa nội dung tệp và lưu, sau đó chỉ bấm **Verify Hash** để nhận MISMATCH. Khôi phục đúng nội dung ban đầu rồi xác minh lại để nhận MATCH.
3. **X.509:** nhập thông tin, bấm **Generate Certificate**, xem Subject/Issuer và PEM rồi bấm **Save Certificate**. Thử để trống CN để kiểm tra thông báo lỗi.
4. **BCrypt:** băm hai lần cùng mật khẩu để quan sát hai chuỗi khác nhau do salt; xác minh mật khẩu đúng/sai và thử mật khẩu dưới 8 ký tự.
5. **SQL:** đăng ký tài khoản mới bằng **Register SQL**, thử **Login SQL** với mật khẩu đúng/sai; mở lịch sử và chạy `SQLQuery3.sql` để đối chiếu dữ liệu.

Khi kiểm thử thay đổi tệp, không bấm **Save Hash** sau khi sửa vì thao tác này sẽ thay giá trị băm dùng làm mốc so sánh.

Để đọc chứng chỉ bằng công cụ Windows, chạy tại thư mục chứa tệp:

```bat
certutil -dump lab5_certificate.crt
```

## Kết quả thực hành

Ứng dụng đã được minh chứng với các tình huống băm văn bản, phát hiện tệp bị sửa, tạo và đọc chứng chỉ X.509, xác minh BCrypt đúng/sai, từ chối mật khẩu quá ngắn, đăng ký/đăng nhập SQL và truy vấn ba bảng dữ liệu. Chi tiết được trình bày trong báo cáo Word và video demo ở trên.
