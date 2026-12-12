# Báo cáo cá nhân — Đặng Quốc Thái

## 1. Thông tin thành viên

- Họ tên: Đặng Quốc Thái
- MSSV: 2A202603166
- Email: quocthai290103@gmail.com
- STT: 5
- Khúc phụ trách: frame 16–24; frame 16 gối với khúc của Nguyễn Tuấn Hưng
- Vai trò: Kiểm hướng và kích thước

Theo [TEAM.md](../../TEAM.md), tôi phụ trách rà hướng, kích thước và độ khít của cuboid; phối hợp kiểm tra các frame gối và bàn giao `gid` giữa hai khúc liền kề.

## 2. Phần việc được phân công

- Tham gia hiệu chỉnh chung tại frame 0 và frame 12 trước khi nhóm chia khúc.
- Gán cuboid trong khúc frame 16–24 ở Phase 1; lưu bản theo khúc trước khi kiểm chéo.
- Kiểm chéo khúc frame 0–3 của Nguyễn Hải Đăng ở hai phase và sửa khúc của mình theo góp ý từ Nguyễn Tuấn Hưng.
- Đối chiếu vật tại frame gối 16 với Hưng; nhận các `gid` đã có trước khi nối Track đến frame 24 và cấp mã mới cho vật phát sinh trong khúc.
- Rà độ khít, đáy cuboid, hướng và độ ổn định kích thước; báo lại những trường hợp cần kiểm tra thêm thay vì tự kết luận khi dữ liệu chưa đủ.

## 3. Công việc và kết quả

### Hiệu chỉnh frame 0 và frame 12

Báo cáo nhóm ghi nhận tôi cùng các thành viên đã tham gia gán độc lập frame 0 và frame 12, sau đó đối chiếu để thống nhất cách gán. Đây là hoạt động hiệu chỉnh chung. Bộ hồ sơ hiện không lưu riêng kết quả từng frame hoặc số bất đồng của cá nhân tôi, nên tôi không đưa ra số liệu riêng cho phần này.

### Phase 1 — cuboid

Theo thống kê của nhóm, khúc frame 16–24 có **85 Shape** trong bộ P1 tái dựng. Con số này là số Shape của bản tái dựng sau tracking, không phải số đo xác nhận số lượng tôi đã gán độc lập trong Phase 1.

Các tệp `nop_bai/p1/goc/` được bổ sung từ bộ P1 local sau tracking. Chúng không phải bản gốc lịch sử trước tracking hoặc trước kiểm chéo, nên không thể dùng để xác nhận chính xác nội dung gán ban đầu của cá nhân. [Nguồn gốc P1](../../nop_bai/p1/NGUON_GOC.md)

### Kiểm chéo và đối chiếu frame gối

Theo phân công, tôi kiểm chéo khúc frame 0–3 của Nguyễn Hải Đăng ở hai phase và sửa khúc của mình theo góp ý từ Hưng. Tại frame 16, tôi đối chiếu với khúc liền trước để giữ cùng vật, lớp và `gid` qua điểm nối.

Bảng đối chiếu ghi **7 cặp vật** tại frame 16, gồm Car `gid` 2, 16 và 10; Pedestrian `gid` 19, 9, 13 và 17. Cả 7 cặp có giá trị sai lệch bằng 0 trong bảng. Đây là kết quả đối chiếu trên bản dữ liệu được tổng hợp, không phải thống kê số lỗi cá nhân tôi phát hiện hoặc sửa. [Đối chiếu frame gối](../../DOI_CHIEU_FRAME_GOI.csv)

### Phase 2 — tracking và `gid`

| Bộ dữ liệu khúc 16–24 | Kết quả tổng hợp |
|---|---:|
| P2 trước khi thống nhất ID | 11 Track, 1 Shape |
| P2 sau QC | 11 Track, 1 Shape |
| P1 tái dựng sau tracking | 85 Shape |

Tại frame 16, tôi nhận các `gid` tiếp nối từ khúc trước, sau đó duy trì Track trong phần frame phụ trách. Theo bản P2 cá nhân, 11 Track trong khúc mang `gid` 2, 9, 10, 13, 15, 16, 17, 19, 20, 21 và 22; ngoài ra có một Shape mang `gid` 23 tại frame 19. Sổ ID ghi STT 5 là người cấp các mã 15, 20, 21, 22 và 23. [Sổ ID](../../SO_ID.csv) · [P2 theo khúc](../../nop_bai/p2/5.json)

Ở mức toàn nhóm, bản P2 hiện có **23 Track và 232 lượt cuboid**; báo cáo nhóm ghi nhận **0 bất đồng tại các frame gối** sau khi xử lý. Lần ghép P2 đầu từng có 56 lỗi thiếu `gid`. Đây là số liệu của toàn nhóm, không phải số lỗi riêng của khúc tôi hoặc số lỗi do cá nhân tôi sửa. [Báo cáo nhóm](group_report.md)

### Rà hướng và kích thước

Phần việc chuyên môn của tôi là kiểm tra cuboid có ôm sát vật, đáy có phù hợp mặt đường, hướng có nhất quán và kích thước có ổn định qua các frame hay không. Báo cáo nhóm và biên bản kiểm tra nêu một số trường hợp cần chú ý, gồm ít điểm nằm trong khối ở gid 9 (frame 4 và 9), gid 16 (frame 17) và gid 19 (frame 19), cùng biến thiên tâm ở frame 6–7. Đây là các phát hiện trong rà soát chung; hồ sơ không tách riêng trường hợp nào do cá nhân tôi phát hiện hoặc đã sửa. Khi chưa đủ căn cứ từ ảnh và point cloud, tôi không xem cảnh báo tự động là kết luận lỗi và không tự ý thay đổi hình học.

## 4. Bằng chứng

- Phân công và vai trò: [TEAM.md](../../TEAM.md)
- P2 trước thống nhất ID: [nop_bai/p2/goc/5.json](../../nop_bai/p2/goc/5.json)
- P2 sau QC theo khúc 16–24: [nop_bai/p2/5.json](../../nop_bai/p2/5.json)
- P1 tái dựng theo khúc 16–24: [nop_bai/p1/5.json](../../nop_bai/p1/5.json)
- Snapshot P1 trong `goc/`: [nop_bai/p1/goc/5.json](../../nop_bai/p1/goc/5.json)
- Nguồn gốc và giới hạn của snapshot P1: [nop_bai/p1/NGUON_GOC.md](../../nop_bai/p1/NGUON_GOC.md)
- Sổ ID: [SO_ID.csv](../../SO_ID.csv)
- Đối chiếu frame gối: [DOI_CHIEU_FRAME_GOI.csv](../../DOI_CHIEU_FRAME_GOI.csv)
- Biên bản kiểm chéo: [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Báo cáo tổng hợp: [group_report.md](group_report.md)

## 5. Tự đánh giá và bài học rút ra

Phần việc của tôi tập trung vào kiểm tra hướng, kích thước và độ khít; đồng thời giữ liên tục `gid` ở frame gối 16 và trong Track của khúc 16–24. Bài học chính là cần ghi rõ frame mốc và khoảng hiện diện trước khi chỉnh hướng, kiểm tra lại hình học sau khi đồng bộ, và đối chiếu sổ ID với nhãn thực tế trước khi bàn giao.

Nếu thực hiện lại, tôi sẽ ghi cụ thể từng phát hiện kiểm chéo theo frame, vật, vấn đề và trạng thái sửa; đồng thời lưu bản gốc Phase 1 trước tracking. Khi chỉ có cảnh báo hoặc số liệu tổng hợp mà chưa đủ bằng chứng trực quan, cần ghi rõ giới hạn đó thay vì khẳng định đã xác nhận hoặc đã sửa lỗi.
