# Báo cáo nhóm HaiDang — K5/L2

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.


Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 23 Track với ID từ 1 đến 23. Hai lần ghép đều có 0 bất đồng tại frame gối. Bản cập nhật dùng job 99.

## Kết quả phối hợp

Nhóm có 5 thành viên, dùng 5 khúc gối tại frame 3, 7, 11 và 16. Lần ghép P2 đầu có 56 lỗi thiếu gid. Trợ lý đã nối 33 cặp cùng lớp và trùng hình học tại frame gối, cho 24 ID từ 57 đối tượng cá nhân. Bất đồng P1 ở mốc ban đầu chưa xác định được.

## Ba ca cần giải thích

Dữ liệu dùng hệ tọa độ cố định. Phải có vị trí xe theo từng frame để kết luận phạm vi 40 m. Bản hiện tại đã khôi phục các gid ban đầu 19, 22, 23, 24 từng bị loại theo khoảng cách tới gốc tọa độ. Đã ổn định kích thước ở 100 lượt cuboid. Năm lượt 0 điểm được đánh dấu Occluded theo diễn biến ở các frame liền kề. Bốn lượt còn 2–4 điểm cần xem lại: gid 9 ở frame 4 và 9, gid 16 ở frame 17, gid 19 ở frame 19. Ở frame 6–7, tâm khối dịch 0,34 m. Sai lệch so với ngoại suy từ frame 4–6 khoảng 0,10 m. Camera cho thấy nhóm người đi bộ phía sau xe đạp dựng. Ba frame 4–6 giữ đủ 39, 37 và 42 điểm khi dùng kích thước Pedestrian của đoạn kế tiếp. Kết luận danh tính dựa trên quỹ đạo và ảnh, chưa có phép chiếu camera–LiDAR đã hiệu chuẩn.

## Bằng chứng và giới hạn

Chưa có năm tệp Phase 1 gốc trước tracking. Nhóm cần Coach xác nhận cách xử lý phần thiếu này. Hiệu chỉnh độc lập frame 0/12, kiểm chéo vòng tròn và đóng góp cá nhân vẫn cần xác nhận của người thực hiện. Trợ lý hỗ trợ xuất, ghép, rà nhãn và tổng hợp số liệu. Các thành viên xác nhận phần mình trực tiếp làm trong hồ sơ cá nhân.

[Phân công](../../TEAM.md) · [Bằng chứng QC](../../QC_POINTCLOUD.csv)
