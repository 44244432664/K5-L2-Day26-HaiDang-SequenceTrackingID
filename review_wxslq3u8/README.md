# Rà nhãn toàn chuỗi

Bản ghép P2 dùng [task 95, job 98](http://localhost:8080/tasks/95/jobs/98). JSON của năm khúc nằm trong nop_bai/p2. ID theo thứ tự ban đầu 1–24. Bản Shape trong nop_bai/p1 là bản tái dựng.

Đã xem ảnh camera ở đủ 25 frame theo trình tự và đếm điểm trong từng cuboid. Đối với Track có kích thước dao động, chọn một kích thước đã quan sát gần trung vị của Track, ưu tiên tránh làm các khối đang đủ 10 điểm rơi xuống dưới ngưỡng. Giữ cao độ đáy. Có 100 lượt thay đổi kích thước. Ghi Occluded cho gid 2 tại frame 21–22 và gid 16 tại frame 18–20, dựa trên điểm biến mất rồi xuất hiện lại cùng quỹ đạo, đồng thời xe đi ngang trong chuỗi ảnh. Đây là suy luận về che khuất, chưa xác nhận bằng phép chiếu từng vật lên camera.

QC_232.csv ghi số điểm trước/sau. Bốn lượt có 2–4 điểm cần phân biệt lệch khối với khuất một phần: gid 9 frame 4,9; gid 16 frame 17; gid 19 frame 19. Năm lượt 0 điểm đã được đánh dấu Occluded. Gid 13 (Cyclist, frame 4–6) và gid 15 (Pedestrian, frame 7 trở đi) có quỹ đạo gần nối nhau: cần xác định lại lớp và danh tính trước khi nối ID. Cần kiểm tra xe lớn ở giữa đường và xe xanh chạy ngược chiều theo quy ước lớp. Không có pose từng frame hoặc calibration camera–LiDAR trong ZIP để khẳng định phép đo 40 m hay chiếu nhãn lên ảnh.

Đã kiểm tra 24 Track có kích thước ổn định, không trùng gid trong một frame, hình học P1/P2 khớp đủ 232 lượt. Hai CSV ghép không có dòng bất đồng. Chất lượng ngữ nghĩa, đủ vật và hướng mũi vẫn chưa được xác nhận cho toàn bộ chuỗi.
