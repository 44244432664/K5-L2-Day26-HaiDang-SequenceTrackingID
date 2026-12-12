# Báo cáo cá nhân — Đặng Quốc Thái

## 1. Thông tin thành viên

- Họ tên: Đặng Quốc Thái
- MSSV: 2A202603166
- Email: quocthai290103@gmail.com
- STT: 5
- Khúc phụ trách: frame 16–24; frame 16 gối với Nguyễn Tuấn Hưng
- Vai trò: Kiểm hướng và kích thước

## 2. Phần việc được phân công

Theo [TEAM.md](../../TEAM.md), tôi phụ trách khúc frame 16–24 và vai trò kiểm hướng, kích thước. Phần việc được giao gồm:

- Cùng nhóm gán độc lập frame 0 và frame 12, sau đó đối chiếu để thống nhất cách gán.
- Tự gán cuboid Shape trong khúc ở Phase 1, để trống `gid`, và giữ snapshot trước kiểm chéo.
- Kiểm chéo khúc frame 0–3 của Nguyễn Hải Đăng ở cả hai phase; sửa khúc của mình theo góp ý của Nguyễn Tuấn Hưng.
- Đối chiếu vật tại frame gối 16 với Hưng; nhận `gid`, nối Track trong khúc và kiểm tra ID trước khi bàn giao bộ kết quả.
- Rà các frame gối 3, 7, 11, 16 về độ khít, đáy khối, hướng và kích thước; chú ý khối không co theo phần nhìn thấy, sai lệch kích thước quá 15% hoặc hướng quá 15°.
- Cùng trưởng nhóm rà hướng/kích thước trên bản ghép; chuyển ca còn nghi vấn cho người giữ khúc và Hưng ghi trạng thái kiểm tra.

## 3. Công việc và kết quả

### Hiệu chỉnh frame 0 và frame 12

Tôi cùng nhóm tham gia gán độc lập hai frame mốc, rồi so lớp, hướng và kích thước để thống nhất cách gán trước khi chia khúc. Đây là hoạt động chung của nhóm; hiện không có bảng tách riêng số bất đồng ban đầu hoặc độ chính xác của từng thành viên.

### Phase 1 — cuboid

Khúc 16–24 có **85 Shape** trong tệp Phase 1 hiện tại: **35 Car** và **50 Pedestrian**. Đây là thống kê từ [tệp P1 của khúc](../../nop_bai/p1/5.json), không phải số đo riêng về số lỗi đã sửa.

Snapshot P1 trong `nop_bai/p1/goc/5.json` được bổ sung từ bộ dữ liệu tái dựng sau tracking; không phải bản gốc lịch sử trước kiểm chéo. Vì vậy, 85 Shape không chứng minh số lượng hoặc nội dung gán tay ban đầu của Phase 1.

### Phase 2 — nhận và nối `gid`

Tại frame gối 16, tôi đối chiếu các vật với khúc của Hưng để kế thừa ID đúng vật. Bản P2 sau xử lý theo khúc có **11 Track** — 4 Car và 7 Pedestrian — cùng **1 Shape Car** ở frame 19. Các ID trong tệp gồm:

| `gid` | Lớp | Khoảng hiện diện trong khúc | Ghi chú |
|---:|---|---:|---|
| 2 | Car | 16–24 | Kế thừa |
| 9 | Pedestrian | 16–24 | Kế thừa |
| 10 | Car | 16–24 | Kế thừa |
| 13 | Pedestrian | 16–24 | Kế thừa |
| 16 | Car | 16–24 | Kế thừa |
| 17 | Pedestrian | 16–24 | Kế thừa |
| 19 | Pedestrian | 16–24 | Kế thừa |
| 20 | Pedestrian | 17–24 | Tôi cấp; STT 5 trong `SO_ID.csv` |
| 21 | Car | 18–24 | Tôi cấp; STT 5 trong `SO_ID.csv` |
| 22 | Pedestrian | 18–20 | Tôi cấp; STT 5 trong `SO_ID.csv` |
| 15 | Pedestrian | 22–24 | Tôi cấp; STT 5 trong `SO_ID.csv` |
| 23 | Car | frame 19 | Shape một frame; tôi cấp, STT 5 trong `SO_ID.csv` |

Ở frame 16, các ID được đối chiếu giữa hai khúc gồm `gid` 2 và 16 (Car), 9, 17, 19 và 13 (Pedestrian), cùng `gid` 10 (Car). Tệp P2 trước khi thống nhất ID có 11 Track và 1 Shape nhưng chưa có `gid` chuẩn trong các đối tượng; tệp sau xử lý ghi ID trong thuộc tính. Trường `source` trong snapshot P2 trước xử lý là `auto`, còn ở bản sau xử lý là `manual`; hai tệp thể hiện hai trạng thái khác nhau. [P2 trước thống nhất](../../nop_bai/p2/goc/5.json) · [P2 sau xử lý](../../nop_bai/p2/5.json) · [Sổ ID](../../SO_ID.csv)

### Kiểm hướng, kích thước và kiểm chéo

Theo vai trò, tôi rà độ khít của khối, vị trí đáy, hướng và độ ổn định kích thước qua các frame. Tôi kiểm chéo khúc 0–3 của Đăng ở hai phase, đồng thời sửa khúc 16–24 theo góp ý của Hưng. Tại frame gối 16, việc đối chiếu lớp và `gid` giúp duy trì liên tục giữa hai khúc.

Biên bản nhóm còn ghi các cảnh báo về số điểm LiDAR, khoảng cách và kích thước cần xác nhận trực quan. Đây là thống kê toàn chuỗi, không phải số lỗi riêng do tôi phát hiện hoặc sửa. Không tự kết luận một khối sai chỉ từ số điểm thấp; cần xem ảnh, point cloud và các frame liền kề trước khi quyết định chỉnh.

## 4. Bằng chứng

- Phân công: [TEAM.md](../../TEAM.md)
- P1 khúc 16–24: [bản hiện tại](../../nop_bai/p1/5.json) · [snapshot trong `goc/`](../../nop_bai/p1/goc/5.json)
- P2 khúc 16–24: [trước thống nhất ID](../../nop_bai/p2/goc/5.json) · [sau xử lý](../../nop_bai/p2/5.json)
- Sổ cấp ID: [SO_ID.csv](../../SO_ID.csv)
- Kiểm chéo và cảnh báo toàn chuỗi: [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Quyết định và tổng hợp nhóm: [QUYET_DINH.md](../../QUYET_DINH.md) · [group_report.md](group_report.md)

## 5. Tự đánh giá và giới hạn

Phần việc chính của tôi là gán và rà khúc 16–24, kiểm hướng/kích thước, kiểm chéo khúc của Đăng, phối hợp đối chiếu tại frame 16 và ghi các `gid` mới vào sổ ID. Các khúc có frame gối, nên không cộng số Shape hoặc Track từng người để suy ra số vật duy nhất của toàn chuỗi.

P1 trong `goc/` là snapshot tái dựng sau tracking, không thay thế bản gốc lịch sử trước kiểm chéo. Bản P2 `goc/5.json` cũng là snapshot trước khi chuẩn hóa `gid`; các thống kê và ID nêu trên mô tả những tệp đang lưu, không phải phép đo độc lập độ chính xác cá nhân. Báo cáo không quy các cảnh báo toàn nhóm thành số lỗi riêng của tôi khi chưa có bảng tách theo người và frame.

Bài học rút ra là cần ghi rõ frame nhận/bàn giao ID, kiểm tra sổ `SO_ID.csv` cùng dữ liệu P2 tại frame gối, và rà hình học qua nhiều frame trước khi sửa hướng hoặc kích thước. Khi bằng chứng chưa đủ, cần ghi rõ phần còn chờ kiểm tra thay vì suy diễn kết quả.
