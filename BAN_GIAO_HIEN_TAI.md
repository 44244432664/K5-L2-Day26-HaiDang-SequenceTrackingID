# Bàn giao Day 26

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.

Ở frame 6–7, tâm khối dịch 0,34 m. Sai lệch so với ngoại suy từ frame 4–6 khoảng 0,10 m. Camera cho thấy nhóm người đi bộ phía sau xe đạp dựng. Ba frame 4–6 giữ đủ 39, 37 và 42 điểm khi dùng kích thước Pedestrian của đoạn kế tiếp. Kết luận danh tính dựa trên quỹ đạo và ảnh, chưa có phép chiếu camera–LiDAR đã hiệu chuẩn.

Kiểm tra mở rộng khối theo XY thêm 0,20 m mỗi phía vẫn chỉ có 4 và 3 điểm cho gid 9 ở frame 4 và 9, 2 điểm cho gid 16 ở frame 17, 4 điểm cho gid 19 ở frame 19. Khi mở tới 0,40 m, chỉ trường hợp cuối tăng lên 11 điểm. Cần phân biệt điểm của các vật kề nhau trước khi sửa vị trí hoặc bề rộng.

Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 23 Track với ID từ 1 đến 23. Hai lần ghép đều có 0 bất đồng tại frame gối. Bản cập nhật dùng job 99.

Dữ liệu dùng hệ tọa độ cố định. Phải có vị trí xe theo từng frame để kết luận phạm vi 40 m. Bản hiện tại đã khôi phục các gid ban đầu 19, 22, 23, 24 từng bị loại theo khoảng cách tới gốc tọa độ. Đã ổn định kích thước ở 100 lượt cuboid. Năm lượt 0 điểm được đánh dấu Occluded theo diễn biến ở các frame liền kề. Bốn lượt còn 2–4 điểm cần xem lại: gid 9 ở frame 4 và 9, gid 16 ở frame 17, gid 19 ở frame 19. Ở frame 6–7, tâm khối dịch 0,34 m. Sai lệch so với ngoại suy từ frame 4–6 khoảng 0,10 m. Camera cho thấy nhóm người đi bộ phía sau xe đạp dựng. Ba frame 4–6 giữ đủ 39, 37 và 42 điểm khi dùng kích thước Pedestrian của đoạn kế tiếp. Kết luận danh tính dựa trên quỹ đạo và ảnh, chưa có phép chiếu camera–LiDAR đã hiệu chuẩn.

Chưa có năm tệp Phase 1 gốc trước tracking. Nhóm cần Coach xác nhận cách xử lý phần thiếu này. Hiệu chỉnh độc lập frame 0/12, kiểm chéo vòng tròn và đóng góp cá nhân vẫn cần xác nhận của người thực hiện.

[Bản P2 trên CVAT](http://localhost:8080/tasks/96/jobs/99) · [Sổ ID](SO_ID.csv) · [Kiểm tra từng cuboid](QC_POINTCLOUD.csv) · [Báo cáo nhóm](report/team/group_report.md)
