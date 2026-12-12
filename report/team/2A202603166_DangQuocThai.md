# Hồ sơ cá nhân — Đặng Quốc Thái

MSSV 2A202603166. STT 5. Khúc phụ trách 16–24. Vai trò theo TEAM.md là Kiểm hướng và kích thước.

Email: quocthai290103@gmail.com.

| Sản phẩm trong khúc | Kết quả |
|---|---|
| Bản chụp P2 trước khi thống nhất ID | 11 Track và 1 Shape |
| Bản P2 sau QC | 11 Track và 1 Shape |
| P1 tái dựng sau tracking | 85 Shape |

[Bản chụp P2](../../nop_bai/p2/goc/5.json) · [P2 sau QC](../../nop_bai/p2/5.json) · [P1 tái dựng](../../nop_bai/p1/5.json)

## Đóng góp cá nhân

Kiểm hướng và kích thước; đã gán độc lập frame 0, 12, cùng nhóm thống nhất và gán Shape khúc 16–24. Kiểm chéo khúc 0–3 của Nguyễn Hải Đăng; sửa khúc của mình theo góp ý từ Nguyễn Tuấn Hưng.

Đối chiếu frame gối 16 với Nguyễn Tuấn Hưng, nhận gid tại frame 16 và nối Track đến frame 24; rà độ khít, đáy khối, hướng và kích thước ổn định.

Tại frame 16 đã đối chiếu 7 vật với khúc kề trước: gid 19 là Pedestrian, gid 2 và 16 là Car, gid 9 và 17 là Pedestrian, gid 10 là Car; gid 13 cũng là Pedestrian tại frame gối. Các Track thuộc khúc 16–24 gồm gid 2, 9, 10, 13, 15, 16, 17, 19, 20, 21 và 22; gid 23 là Shape tại frame 19 trong bản P2 cá nhân.

## Kết quả và kiểm tra

- P1 tái dựng: 85 Shape trong khúc 16–24.
- P2 trước thống nhất: 11 Track và 1 Shape trong `nop_bai/p2/goc/5.json`.
- P2 sau khi xử lý: 11 Track và 1 Shape trong `nop_bai/p2/5.json`; bản ghép toàn chuỗi hiện có 23 Track sau xử lý QC ở mức ghép.
- Tập trung rà hướng và kích thước tại các vật mới xuất hiện sau frame 16, đặc biệt gid 19, 20, 21, 22 và 23. Dữ liệu kiểm điểm chưa đủ để kết luận tự động rằng mọi cuboid đều đạt.
- Theo phân công, tôi kiểm hướng/kích thước và cùng nhóm rà các frame gối. Hai lần ghép cuối ghi nhận 0 bất đồng hình học/lớp; kết quả này không thay thế việc xác nhận danh tính từng vật trên ảnh và CVAT.

Các cảnh báo cần xác nhận trực quan gồm tâm ngoài phạm vi 40 m, Track thay đổi kích thước và cuboid có ít điểm LiDAR. Chưa tự động thay đổi hình học nếu chưa có đủ bằng chứng từ ảnh hoặc point cloud.

## Bài học rút ra

Ghi rõ frame mốc và khoảng hiện diện khi chỉnh hướng; kiểm tra hình học sau thao tác đồng bộ hàng loạt.

Số liệu trong bảng được tổng hợp từ task của khúc phụ trách. Nhóm dùng chung tài khoản CVAT. P1 trong bảng là bản tái dựng sau tracking. Snapshot P1 trong `goc/` được bổ sung từ bộ local; không phải bản gốc lịch sử trước kiểm chéo. Nhóm chưa có bản gốc lịch sử P1 trước tracking.
