# Biên bản kiểm chéo

## Đối chiếu bản xuất với lịch sử Git

- **Phase 1.** [Ghi chú tại lần lưu đầu](https://github.com/44244432664/K5-L2-Day26-HaiDang-SequenceTrackingID/blob/18f96b4/nop_bai/p1/NGUON_GOC.md) xác nhận các Shape được tái dựng sau tracking. Các tệp P1 hiện hành ở `nop_bai/p1/1.json` đến `5.json` và `nhom.json` khớp với commit `4eca175`. Năm bản sao trong `p1/goc/` được bổ sung tại `5c279c0`. Lịch sử đã kiểm tra đến `98aad62` chưa xác nhận được lần push đúng mốc với thông điệp `Phase 1`.
- **Phase 2.** Tại cùng commit `18f96b4`, năm [bản xuất trước khi cấp mã](https://github.com/44244432664/K5-L2-Day26-HaiDang-SequenceTrackingID/tree/18f96b4/nop_bai/p2/goc) có lần lượt 11, 14, 10, 10 và 12 đối tượng. Cả 57 trường `gid` đều trống. Năm [bản sau khi cấp mã](https://github.com/44244432664/K5-L2-Day26-HaiDang-SequenceTrackingID/tree/18f96b4/nop_bai/p2) có đủ 57 giá trị `gid`. Khi bỏ qua giá trị `gid`, nội dung JSON của từng cặp khớp hoàn toàn. [Biên bản cùng thời điểm](https://github.com/44244432664/K5-L2-Day26-HaiDang-SequenceTrackingID/blob/18f96b4/KIEM_CHEO.md) ghi nhận bước cấp mã theo hình học. Số đối tượng trống mã và số lỗi công cụ ghép báo là hai phép đếm khác nhau.

## Các lượt kiểm tra dữ liệu

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.

Ở frame 6–7, tâm khối dịch 0,34 m. Sai lệch so với ngoại suy từ frame 4–6 khoảng 0,10 m. Camera cho thấy nhóm người đi bộ phía sau xe đạp dựng. Ba frame 4–6 giữ đủ 39, 37 và 42 điểm khi dùng kích thước Pedestrian của đoạn kế tiếp. Kết luận danh tính dựa trên quỹ đạo và ảnh, chưa có phép chiếu camera–LiDAR đã hiệu chuẩn.

Kiểm tra mở rộng khối theo XY thêm 0,20 m mỗi phía vẫn chỉ có 4 và 3 điểm cho gid 9 ở frame 4 và 9, 2 điểm cho gid 16 ở frame 17, 4 điểm cho gid 19 ở frame 19. Khi mở tới 0,40 m, chỉ trường hợp cuối tăng lên 11 điểm. Cần phân biệt điểm của các vật kề nhau trước khi sửa vị trí hoặc bề rộng.

**Trạng thái cuối của lần rà** — Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 23 Track với ID từ 1 đến 23. Hai lần ghép đều có 0 bất đồng tại frame gối. Job 98 trên máy CVAT dùng chung khớp bản P2 đã xuất. Các kết quả 20 hoặc 21 Track phía dưới ghi lại các lần xử lý trước.

| Phase                          | Người kiểm → chủ khúc                                              | Frame        | Vật                       | Vấn đề                                                                             | Đã sửa                                                                                          |
| ------------------------------ | ------------------------------------------------------------------ | ------------ | ------------------------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| P2 — rà soát kỹ thuật          | Nguyễn Hải Đăng (ghép), Đặng Minh Quân (sổ ID) → cả 5 khúc         | 0–24         | 57 đối tượng cá nhân      | Thiếu gid; lần ghép đầu có 56 lỗi thiếu gid                                        | Sau ghép có 24 gid và 0 lỗi theo tiêu chí hình học.                                             |
| P1 — rà soát bản tái dựng      | Cao Quang Linh (quyết định), Đặng Quốc Thái (hình học) → cả 5 khúc | 3, 7, 11, 16 | Cuboid ở frame gối        | Đối chiếu hình học và lớp tại các frame gối                                        | 0 bất đồng; đây là bản tái dựng, không chứng minh gán độc lập.                                  |
| P2 — rà soát cảnh báo          | Đặng Quốc Thái (hình học) → cả 5 khúc                              | 0–24         | Gid trong bản ghép        | 23 trường hợp tâm xa hơn 40 m và 12 Track có kích thước biến thiên                 | Chưa rà trực quan; chưa chỉnh hình học.                                                         |
| P2 — rà point cloud toàn chuỗi | Đặng Quốc Thái (hình học), Nguyễn Tuấn Hưng (QC) → cả 5 khúc       | 0–24         | 232 cuboid-frame trước QC | Kiểm tra điểm nằm trong khối và cận dưới khoảng cách toàn khối                     | Đã loại 15 cuboid-frame của gid cũ 19, 22, 24; còn 217. Giữ nguyên nguồn và snapshot trước sửa. |
| P2 — cảnh báo sau QC           | Đặng Quốc Thái (hình học), Nguyễn Tuấn Hưng (QC) → cả 5 khúc       | 0–24         | Gid hiện tại              | Còn 8 cuboid-frame dưới 10 điểm, 8 tâm ngoài 40 m và 9 Track biến thiên kích thước | Chưa đủ căn cứ để chỉnh; 17 cảnh báo hình học vẫn cần rà trực quan.                             |

| P2 — khoảng cách tới mép khối | Đặng Quốc Thái (hình học) → khúc 5 | 19 | gid 21 trước sửa | Khoảng cách XY nhỏ nhất 40,155 m | Loại khỏi bản sau QC. |
