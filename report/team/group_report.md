# Báo cáo nhóm HaiDang — K5/L2

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.

Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 23 Track với ID từ 1 đến 23. Hai lần ghép đều có 0 bất đồng tại frame gối. Bản cập nhật dùng job 99.

## Kết quả phối hợp

Năm khúc của nhóm gặp nhau ở frame 3, 7, 11 và 16. Lần ghép P2 đầu báo 56 lỗi thiếu gid. Theo phân công trong TEAM.md, Nguyễn Hải Đăng điều phối ghép, Đặng Minh Quân quản lý sổ ID, Nguyễn Tuấn Hưng phụ trách QC và biên bản, Đặng Quốc Thái kiểm hướng/kích thước, Cao Quang Linh ghi quyết định. Nhóm đối chiếu 57 đối tượng của năm khúc; kết quả ghép có 33 cặp trùng lớp và hình học tại frame gối, tạo 24 ID. Bất đồng P1 ở mốc ban đầu chưa xác định được.

Theo báo cáo cá nhân, Linh, Quân, Hưng và Thái đã gán độc lập frame 0, 12, cùng nhóm thống nhất cách gán và thực hiện phần việc trong khúc phụ trách. Vòng kiểm chéo là Đăng → Linh → Quân → Hưng → Thái → Đăng; các thành viên sửa theo góp ý và đối chiếu frame gối với người liền kề. Đăng hoàn tất QC task 53 trên chuỗi 0–24, chốt hướng/khoảng hiện diện của pedestrian và điều phối sao chép bản đã QC sang task 54. Đây là giai đoạn trước bản P2 job 99 hiện tại.

## Tổng hợp đóng góp cá nhân

| Thành viên                                                      | Gmail                     | Khúc frame | P2 trước thống nhất ID | P2 sau QC         | P1 tái dựng |
| --------------------------------------------------------------- | ------------------------- | ---------- | ---------------------- | ----------------- | ----------- |
| [Nguyễn Hải Đăng — 2A202603190](2A202603190_NguyenHaiDang.md)   | haidang453@gmail.com      | 0–3        | 10 Track, 1 Shape      | 10 Track, 1 Shape | 41 Shape    |
| [Cao Quang Linh — 2A202603050](2A202603050_CaoQuangLinh.md)     | caolinhcao12345@gmail.com | 3–7        | 13 Track, 1 Shape      | 13 Track, 0 Shape | 54 Shape    |
| [Đặng Minh Quân — 2A202603171](2A202603171_DangMinhQuan.md)     | minhquandl13@gmail.com    | 7–11       | 9 Track, 1 Shape       | 9 Track, 1 Shape  | 41 Shape    |
| [Nguyễn Tuấn Hưng — 2A202603199](2A202603199_NguyenTuanHung.md) | hungnn91296@gmail.com     | 11–16      | 8 Track, 2 Shape       | 8 Track, 2 Shape  | 44 Shape    |
| [Đặng Quốc Thái — 2A202603166](2A202603166_DangQuocThai.md)     | quocthai290103@gmail.com  | 16–24      | 11 Track, 1 Shape      | 11 Track, 1 Shape | 85 Shape    |

Các số liệu trong bảng lấy từ năm báo cáo cá nhân và bản xuất từng khúc. Các khúc có frame gối và Track chung, nên không cộng trực tiếp thành số đối tượng hoặc cuboid của bản ghép 25 frame.

- **Nguyễn Hải Đăng:** Trưởng nhóm, chỉnh sửa và QC toàn chuỗi task 53; chỉ định hướng theo frame mốc 4, 17, 10 cho các nhóm pedestrian, kiểm tra kết quả và điều phối đồng bộ task 54.
- **Cao Quang Linh:** Giữ guideline và sổ quyết định, gán Shape khúc 3–7; kiểm chéo khúc Quân, sửa theo góp ý từ Đăng; đối chiếu vật và nhận/bàn giao gid tại frame 3, 7.
- **Đặng Minh Quân:** Giữ sổ ID, gán Shape khúc 7–11; kiểm chéo khúc Hưng, sửa theo góp ý từ Linh; đối chiếu Track/gid và nhận/bàn giao tại frame 7, 11, tổng hợp lớp, mô tả, frame đầu/cuối và người cấp.
- **Nguyễn Tuấn Hưng:** QC, giữ KIEM_CHEO.md và tổng hợp báo cáo nhóm, gán Shape khúc 11–16; kiểm chéo khúc Thái, sửa theo góp ý từ Quân; nhận/bàn giao gid tại frame 11, 16 và rà Occluded/Outside.
- **Đặng Quốc Thái:** Kiểm hướng, kích thước và độ khít, gán Shape khúc 16–24; kiểm chéo khúc Đăng, sửa theo góp ý từ Hưng; nhận gid tại frame 16, nối Track đến frame 24 và rà đáy khối, kích thước ổn định.

## Phân công rà soát trước khi nộp

| Người phụ trách                           | Việc cần rà                                                                                                                                      | Kết quả cần ghi                                                                                           |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| Nguyễn Hải Đăng — trưởng nhóm             | Đối chiếu bản task 53 đã QC với biên nhận đồng bộ sang task 54. Chốt cách xử lý các điểm còn mở sau khi nhận kết quả của nhóm.                   | Ghi phiên bản dùng để nộp và các mục còn chờ xác nhận, gồm cách tính bản P1 tái dựng.                     |
| Cao Quang Linh — giữ guideline            | Cùng Quân đối chiếu ca người đi bộ ở frame 6–7. Linh phụ trách căn cứ phân lớp trên ảnh và đám mây điểm.                                         | Ghi frame, vật, quy tắc phân lớp và lý do chốt vào `QUYET_DINH.md`.                                       |
| Đặng Minh Quân — giữ sổ ID                | Đối chiếu cùng vật ở hai phía của các frame gối 3, 7, 11 và 16 với `SO_ID.csv`. Với ca Linh rà ở frame 6–7, kiểm tra mã tiếp tục sang khúc 7–11. | Ghi các mã khớp, mã cần sửa và khúc liên quan để người giữ khúc xác nhận.                                 |
| Đặng Quốc Thái — kiểm hướng và kích thước | Xem lại bốn lượt còn ít điểm: gid 9 ở frame 4 và 9, gid 16 ở frame 17, gid 19 ở frame 19. So ảnh, điểm trong khối và hình học ở frame liền kề.   | Gửi Hưng nhận xét theo từng lượt, nêu rõ có cần chỉnh hướng, kích thước hoặc vị trí hay còn thiếu căn cứ. |
| Nguyễn Tuấn Hưng — QC và báo cáo nhóm     | Tổng hợp các lượt kiểm chéo vào `KIEM_CHEO.md`, chuyển từng lỗi cho người giữ khúc và đối chiếu lại sau sửa.                                     | Ghi người kiểm, frame, vật, lỗi và trạng thái. Cập nhật báo cáo nhóm theo kết quả đã xác nhận.            |

## Ba ca cần giải thích

Dữ liệu dùng hệ tọa độ cố định. Phải có vị trí xe theo từng frame để kết luận phạm vi 40 m. Bản hiện tại đã khôi phục các gid ban đầu 19, 22, 23, 24 từng bị loại theo khoảng cách tới gốc tọa độ. Đã ổn định kích thước ở 100 lượt cuboid. Năm lượt 0 điểm được đánh dấu Occluded theo diễn biến ở các frame liền kề. Bốn lượt còn 2–4 điểm cần xem lại: gid 9 ở frame 4 và 9, gid 16 ở frame 17, gid 19 ở frame 19. Ở frame 6–7, tâm khối dịch 0,34 m. Sai lệch so với ngoại suy từ frame 4–6 khoảng 0,10 m. Camera cho thấy nhóm người đi bộ phía sau xe đạp dựng. Ba frame 4–6 giữ đủ 39, 37 và 42 điểm khi dùng kích thước Pedestrian của đoạn kế tiếp. Kết luận danh tính dựa trên quỹ đạo và ảnh, chưa có phép chiếu camera–LiDAR đã hiệu chuẩn.

## Bằng chứng và giới hạn

Đã bổ sung năm snapshot P1 vào `nop_bai/p1/goc/` từ bộ P1 local. P1 trong các báo cáo là bản tái dựng sau tracking, không phải bản gốc lịch sử trước kiểm chéo; nhóm cần Coach hướng dẫn cách tính phần bổ sung này. Phần hiệu chỉnh, kiểm chéo và đóng góp được tổng hợp từ các báo cáo cá nhân ở trên. Nhóm dùng chung tài khoản CVAT. Chưa có số đếm bất đồng P1 ban đầu để bổ sung, không quy đổi phần chưa thống kê thành 0 lỗi.

## Bài học và đề xuất quy trình

- Ghi rõ frame mốc, khoảng hiện diện và dùng hướng riêng hay hướng chung trước khi chỉnh hàng loạt; kiểm tra lại hình học sau đồng bộ.
- Phân biệt ID hiển thị, ID Track máy chủ và gid chung của nhóm; đối chiếu sổ ID với nhãn thực tế trước bàn giao.
- Gắn quy ước bổ sung với frame, vật, cách chốt và lý do trong QUYET_DINH.md.
- Lưu số liệu bất đồng trước/sau từng phase và giữ bản gốc trước tracking; phân biệt QC nhãn với kiểm tra thao tác sao chép.
- Sao lưu bản trước sửa và đối chiếu dữ liệu hai task trước khi đồng bộ.

[Phân công](../../TEAM.md)
