# Kiểm tra và xuất dữ liệu tracking

**Trạng thái cuối của lần rà** — Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 24 Track với ID từ 1 đến 24. Hai lần ghép đều có 0 bất đồng tại frame gối. Job 98 trên máy CVAT dùng chung khớp bản P2 đã xuất. [Bàn giao hiện tại](BAN_GIAO_HIEN_TAI.md). Các kết quả 20 hoặc 21 Track phía dưới ghi lại các lần xử lý trước.

**Báo cáo này lưu lần kiểm tra trước khi cấp gid.** Đã xử lý tiếp: 24 gid, 0 lỗi ghép, có bản ghép P2; xem [kết quả CP3–CP4 mới nhất](KET_QUA_CP3_CP4.md). `GID_CAN_DIEN.csv` là danh sách lịch sử trước sửa; danh sách hiện tại nằm trong `GID_DA_GAN.csv`.

Người dùng xác nhận nhóm đã làm tracking và cần xuất bài. Kiểm tra này chỉ đánh giá dữ liệu và cấu trúc; chưa xác nhận chất lượng hình học hay danh tính vật qua camera/point cloud.

## Bản xuất hiện tại

Đã dùng chức năng xuất annotations của CVAT để tạo đúng cấu trúc JSON Backup Task (tên lớp và thuộc tính), không sửa dữ liệu trên CVAT.

| STT | Task / Job | Track | Shape | Đối tượng thiếu gid |
|---|---|---:|---:|---:|
| 1 | 66 / 69 | 10 | 1 | 11 |
| 2 | 67 / 70 | 13 | 1 | 14 |
| 3 | 68 / 71 | 9 | 1 | 10 |
| 4 | 69 / 72 | 8 | 2 | 10 |
| 5 | 70 / 73 | 11 | 1 | 12 |
| Tổng | | 51 | 6 | 57 |

- Bản cá nhân: `nop_bai/p2/1.json`–`5.json`.
- Bản chụp nguyên trạng tại thời điểm xuất: `nop_bai/p2/goc/1.json`–`5.json`, kiểm tra giống hệt từng byte với bản cá nhân. Giữ nguyên từ đây; chưa có bằng chứng đây là trạng thái trước mọi lần kiểm chéo trước đó của nhóm.
- Bản ghép thử: `nhom_p2.zip`, `nhom_p2.json`. Chưa chép vào `nop_bai/p2/nhom.json` vì còn lỗi ID.
- `khac_biet_p2.csv`: 56 dòng, tất cả là **thiếu gid**. Số này khác 57 đối tượng nguồn do công cụ lọc theo khúc và chỉ giữ một phía của frame gối.
- `GID_CAN_DIEN.csv`: 57 dòng đối tượng để nhóm đối chiếu, có STT, task/job, lớp, keyframe, vị trí đầu và cột ID chờ xác nhận. Chỉ số JSON bắt đầu từ 0, **không phải ID hiển thị của CVAT**. Keyframe cuối không nhất thiết là frame cuối Track xuất hiện vì có nội suy.

## Việc cần làm tiếp

1. Đăng cấp `gid` cho từng vật trong khúc 0–3, điền DETAILS của Track/Shape và ghi vào `SO_ID.csv`.
2. Linh đối chiếu vật tại frame 3, kế thừa ID của Đăng trước khi cấp số mới. Tiếp tục Quân tại frame 7, Hưng tại frame 11, Thái tại frame 16.
3. Dùng số nguyên dương, một vật giữ một ID, không lấy ID tự đánh của CVAT làm ID chung. Shape một frame cũng phải có `gid`.
4. Lưu CVAT, xuất lại các bản `nop_bai/p2/<STT>.json`, không ghi đè các bản chụp đã giữ trong `goc/`.
5. Ghép lại với `--track`, xử lý mọi bất đồng, mở bản ghép tua đủ 25 frame rồi mới chốt `nop_bai/p2/nhom.json`.

Chưa có lỗi khác do công cụ ghép báo không có nghĩa là chất lượng đã đạt; công cụ không thay thế kiểm tra trực quan.

## Phần hồ sơ còn thiếu

- Người dùng xác nhận **chưa lưu riêng bản Phase 1**. Không thể phục hồi chính xác bản trước tracking chỉ từ trạng thái hiện tại. Có thể dựng bộ cuboid từ Track để tham khảo khi được yêu cầu, nhưng phải ghi rõ là bản tái dựng, không nhận là bản gốc cá nhân hoặc bằng chứng mốc Phase 1.
- `SO_ID.csv` còn trống; nhóm cần điền ID, mô tả, frame đầu/cuối và người cấp đúng thực tế.
- `QUYET_DINH.md`, `KIEM_CHEO.md` chưa ghi kết quả của nhóm; báo cáo nhóm/cá nhân chưa hoàn thiện.
- Đã thay dòng ví dụ tên báo cáo trong `TEAM.md` bằng tên thật của Linh để tránh công cụ tự kiểm nhận nhầm placeholder.

Chạy bằng `python -X utf8` trên PowerShell để tránh lỗi in tiếng Việt do encoding console. Không commit/push trong lần thực hiện này.
