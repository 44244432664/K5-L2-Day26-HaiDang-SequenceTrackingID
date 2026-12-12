# Kết quả xử lý CP3–CP4

**Trạng thái cuối của lần rà** — Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 24 Track với ID từ 1 đến 24. Hai lần ghép đều có 0 bất đồng tại frame gối. Job 98 trên máy CVAT dùng chung khớp bản P2 đã xuất. [Bàn giao hiện tại](BAN_GIAO_HIEN_TAI.md). Các kết quả 20 hoặc 21 Track phía dưới ghi lại các lần xử lý trước.

**Bản hiện tại sau kiểm tra mép khối:** 216 Shape, 20 Track, 0 bất đồng ghép. Đã loại thêm gid 21 của bản 21 ID tại frame 19 (gid ban đầu 23). Mép gần nhất cách xe 40,155 m. Còn 7 tâm vượt ngưỡng có phần khối trong vùng, 9 Track biến thiên kích thước và 8 lượt dưới 10 điểm. Bốn job cá nhân đầu vẫn là 88–91. Thái dùng [job 96](http://localhost:8080/tasks/93/jobs/96), nhóm dùng [P1 tái dựng job 95](http://localhost:8080/tasks/92/jobs/95) và [P2 job 97](http://localhost:8080/tasks/94/jobs/97). Các số liệu 217 Shape / 21 Track bên dưới thuộc lần kiểm trước.

**Bản ghi giai đoạn trước QC phạm vi.** Kết quả hiện tại sau loại 3 ID ngoài vùng: 217 Shape, 21 Track, 0 lỗi ghép; còn 17 cảnh báo hình học và 8 cuboid-frame dưới 10 điểm. Xem `BAN_GIAO_HIEN_TAI.md`; các link task bên dưới giữ bản trước QC để đối chiếu, không phải task làm tiếp mới nhất.

## Đã xử lý

- Xác minh 5 task nguồn 66–70 trên CVAT vẫn khớp bản chụp P2 trong `goc/` trước khi xử lý.
- Giữ nguyên 5 task nguồn và toàn bộ tệp `nop_bai/p2/goc/`. Kiểm tra SHA-256 trước/sau không đổi.
- Phân tích 57 đối tượng nguồn (51 Track, 6 Shape); 33 cặp ở frame gối 3, 7, 11, 16 khớp hoàn toàn tên lớp và 9 giá trị hình học, một-một không mơ hồ.
- Cấp 24 gid liên tiếp, kế thừa qua những cặp khớp chính xác. Không suy đoán nối các Track tách rời ngoài frame gối. Mọi tọa độ, frame và lớp trong bản P2 cá nhân không đổi.
- Ghi `SO_ID.csv`, `GID_DA_GAN.csv`, `DOI_CHIEU_FRAME_GOI.csv`. Cột `nguoi_cap` là STT khúc xuất hiện đầu tiên theo cách cấp số tự động, không phải bằng chứng thành viên tự cấp ID.
- Xuất `nop_bai/p2/1.json`–`5.json`, ghép thành `nop_bai/p2/nhom.json`: **24 Track, 0 lỗi ghép**. Các bản trước sửa gid vẫn ở `goc/`.
- Tái dựng `nop_bai/p1/1.json`–`5.json`, ghép thành `nop_bai/p1/nhom.json`: **232 Shape, 0 bất đồng ghép**. Xem `nop_bai/p1/NGUON_GOC.md`.
- `nhom_p1.zip` và `nhom_p2.zip` là backup để mở trên CVAT, không đưa lên Git.

## Kết quả kiểm tra không đồng nghĩa với hoàn thành toàn bộ

- Phase 1 còn **5 lỗi** tự kiểm: thiếu 5 bản gốc lịch sử `nop_bai/p1/goc/`. Không tạo giả các bản này để làm công cụ báo đạt.
- Tự kiểm Phase 2 còn **7 lỗi**: 5 bản gốc Phase 1 và 2 mục báo cáo (báo cáo nhóm còn mẫu, thiếu báo cáo cá nhân).
- Chưa có bằng chứng kiểm chéo vòng tròn, hiệu chỉnh độc lập frame 0/12 hoặc push Phase 1 đúng mốc.
- Chưa xác nhận chất lượng trực quan, đủ vật, ít nhất 10 điểm LiDAR, hướng mũi, đáy chạm đường, xử lý Occluded/Outside hoặc vật ra rồi quay lại.

## Cảnh báo cần rà trên CVAT

Đã import bản kiểm tra vào CVAT dùng chung, tài khoản `linhcao`. Task nguồn 66–70 giữ nguyên:

| Thành viên / bản ghép | Link job |
|---|---|
| Nguyễn Hải Đăng | [P2 task 78 / job 81](http://localhost:8080/tasks/78/jobs/81) |
| Cao Quang Linh | [P2 task 79 / job 82](http://localhost:8080/tasks/79/jobs/82) |
| Đặng Minh Quân | [P2 task 80 / job 83](http://localhost:8080/tasks/80/jobs/83) |
| Nguyễn Tuấn Hưng | [P2 task 81 / job 84](http://localhost:8080/tasks/81/jobs/84) |
| Đặng Quốc Thái | [P2 task 82 / job 85](http://localhost:8080/tasks/82/jobs/85) |
| Nhóm Phase 2 | [Task 83 / job 86](http://localhost:8080/tasks/83/jobs/86) |
| Nhóm Phase 1 tái dựng | [Task 84 / job 87](http://localhost:8080/tasks/84/jobs/87) |

`CANH_BAO_HINH_HOC.csv` có **35 dòng** để kiểm tra:

- 23 trường hợp tâm cuboid cách gốc tọa độ theo mặt phẳng XY hơn 40 m; liên quan gid 10, 11, 12, 19, 22, 23, 24. Đây là kiểm tra số học sơ bộ, chưa tự xóa khối hoặc thay đổi điều kiện vùng gán.
- 12 Track có kích thước thay đổi giữa các frame (ngưỡng phát hiện 0,001 m), cần rà mức sai lệch theo lớp và guideline; không phải tất cả đều đã được kết luận là lỗi.

`0 lỗi ghép` chỉ thể hiện kiểm tra ID và chỗ nối theo công cụ đề, không chứng minh các cảnh báo hình học đã được xử lý.

## Thứ tự nhóm thực hiện tiếp

1. Mở các task P2 mới có gid, mỗi người rà khúc của mình và các cảnh báo liên quan.
2. Kiểm chéo Đăng → Linh → Quân → Hưng → Thái → Đăng. Ghi phát hiện thực tế và người xác nhận vào `KIEM_CHEO.md`.
3. Mở bản ghép nhóm P2, bật Color by → Instance, tua đủ 25 frame, tập trung frame gối 3, 7, 11, 16.
4. Sau khi sửa trên CVAT, xuất lại bản ngoài `goc/`, ghép lại; giữ nguyên các bản chụp nguồn.
5. Xin hướng xử lý bản gốc Phase 1 đã thiếu; hoàn thiện báo cáo thực tế. Không commit/push khi chưa được người dùng cho phép.

Các bảng tổng hợp và quyết định kỹ thuật do trợ lý tạo, chưa thay thế xác nhận của các thành viên.
