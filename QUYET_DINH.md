# Sổ quyết định

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.


**Trạng thái cuối của lần rà** — Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 23 Track với ID từ 1 đến 23. Hai lần ghép đều có 0 bất đồng tại frame gối. Job 98 trên máy CVAT dùng chung khớp bản P2 đã xuất. Các kết quả 20 hoặc 21 Track phía dưới ghi lại các lần xử lý trước.


| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| KT1 | Frame gối 3, 7, 11, 16 | Cách thống nhất gid của 5 khúc | Ở lần ghép này, trợ lý đối chiếu lớp và hình học tại bốn frame gối. Có 33 cặp khớp chính xác, cho 24 gid sau ghép. Nhóm cần kiểm tra danh tính từng vật trên ảnh trước khi xác nhận. | Trợ lý — xử lý kỹ thuật |
| KT2 | Phase 1 | Không có bản lưu trước tracking | Tái dựng Shape từ dữ liệu tracking; ghi rõ đây là snapshot tái dựng, không phải bản gốc lịch sử trước kiểm chéo. | Trợ lý — theo xác nhận thiếu backup của người dùng |
| KT3 | Gid cũ 19, 22, 24; 15 cuboid-frame | Khối ngoài phạm vi 40 m | Dùng cận dưới khoảng cách tâm XY trừ nửa đường chéo 3D của khối: toàn khối vẫn xa hơn 40 m. Loại khỏi bản làm việc, giữ snapshot trước sửa và đánh lại 21 gid liên tiếp; cập nhật sổ ID hiện hành. | Trợ lý — kiểm tra số học, không phải biểu quyết nhóm |
| KT4 | 8 cuboid-frame dưới 10 điểm; 17 cảnh báo hình học còn lại | Có tự xóa hoặc sửa khối không? | Chưa đủ căn cứ phân biệt che khuất, lệch khối, điểm nền hoặc giao vùng 40 m; giữ nguyên để rà trực quan. | Trợ lý — giới hạn kết luận |
