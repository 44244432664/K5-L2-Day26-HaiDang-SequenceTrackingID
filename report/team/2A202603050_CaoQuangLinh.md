# Báo cáo cá nhân — Cao Quang Linh

## 1. Thông tin thành viên

- Họ tên: Cao Quang Linh
- MSSV: 2A202603050
- Email: caolinhcao12345@gmail.com
- STT trong nhóm (khớp `<số>.json`): 2 (`2.json`)
- Khúc phụ trách (frame): 3–7
- Vai trò trong nhóm: Giữ guideline và sổ quyết định.

## 2. Phần việc được phân công

Em phụ trách năm frame từ 3 đến 7. Với vai trò giữ guideline, em cùng nhóm đối chiếu cách chọn vật, phân lớp và đặt cuboid khi hiệu chỉnh. Trong khúc của mình, em gán Shape ở Phase 1 và theo dõi cùng một vật qua các frame ở Phase 2. Hai frame gối là nơi em phối hợp với Nguyễn Hải Đăng (frame 3) và Đặng Minh Quân (frame 7). [Phân công của nhóm](../../TEAM.md)

Trong phần giữ guideline, nhiệm vụ của em là giúp nhóm trả lời hai câu hỏi cho từng vật: vật có đủ điều kiện gán hay không và thuộc lớp nào. Điều kiện chung gồm nhìn thấy vật trên ảnh camera, cách xe ghi hình tối đa 40 m và có ít nhất 10 điểm LiDAR. Chẳng hạn, người dắt xe đạp thuộc lớp Pedestrian, còn người đang ngồi trên xe đạp thuộc lớp Cyclist, với một khối bao cả người và xe. Khi có hai cách hiểu, phần việc của em là ghi frame, vật, các ý kiến, quyết định chung và căn cứ vào sổ để người làm khúc kế tiếp áp dụng cùng quy ước. [Guideline](../../GUIDELINE.md) · [Sổ quyết định](../../QUYET_DINH.md)

## 3. Công việc và kết quả

### Hiệu chỉnh frame 0 và frame 12

Theo báo cáo nhóm, em đã gán độc lập hai frame mốc rồi cùng nhóm thống nhất cách gán trước khi chia khúc. Hồ sơ hiện tại chưa có số vật hoặc số bất đồng riêng của em ở từng frame. [Kết quả phối hợp của nhóm](group_report.md)

### Phase 1 — cuboid

Em đã gán Shape cho khúc 3–7. Tệp Phase 1 hiện lưu 54 Shape trên năm frame. Số đếm này lấy từ bản tái dựng sau tracking. [Dữ liệu Phase 1](../../nop_bai/p1/2.json)

**Kết quả Phase 1 theo từng frame.** Mỗi Shape là một lần xuất hiện của vật ở một frame. Một vật còn xuất hiện ở frame kế tiếp được tính thêm một lần trong bảng. [Tệp Shape của khúc 3–7](../../nop_bai/p1/2.json)

| Frame | Car | Pedestrian | Cyclist | Tổng Shape |
|---:|---:|---:|---:|---:|
| 3 | 4 | 5 | 1 | 10 |
| 4 | 5 | 7 | 1 | 13 |
| 5 | 5 | 6 | 1 | 12 |
| 6 | 4 | 5 | 1 | 10 |
| 7 | 4 | 4 | 1 | 9 |
| **Cả khúc** | **22** | **27** | **5** | **54** |

### Kiểm chéo và sửa lỗi

Em kiểm chéo khúc 7–11 của Quân và sửa khúc 3–7 theo góp ý của Đăng. Ở hai đầu khúc, em cùng người phụ trách khúc liền kề đối chiếu các vật xuất hiện trên cùng một frame. Biên bản kiểm chéo hiện tại ghi nhận 0 bất đồng tại các frame gối sau xử lý. [Biên bản kiểm chéo](../../KIEM_CHEO.md)

### Phase 2 — tracking và bàn giao ID

Em nhận `gid` từ Đăng tại frame 3 và bàn giao cho Quân tại frame 7 để một vật giữ cùng mã khi chuyển khúc. Bản chụp khúc của em trước khi thống nhất ID có 13 Track và 1 Shape rời. Bản sau kiểm tra chất lượng (QC) có 13 Track và 0 Shape rời. [Bản chụp Phase 2](../../nop_bai/p2/goc/2.json) · [Bản sau QC](../../nop_bai/p2/2.json)

- **Frame 3, nhận từ Đăng.** Em kế thừa các mã của xe Car 1, 2, 8, 10; Pedestrian 3, 4, 5, 6, 9; và Cyclist 7. Các mã được đối chiếu với sổ ID và dữ liệu Phase 2. [Sổ ID](../../SO_ID.csv) · [Phase 2 của khúc](../../nop_bai/p2/2.json)
- **Frame 4–6, theo dõi các vật mới.** Sổ ID ghi STT 2 ở cột người cấp cho ba mã cùng bắt đầu tại frame 4. Mã 12 là Car, xuất hiện đến frame 7. Hai mã còn lại là Pedestrian: mã 13 tiếp tục sang khúc của Quân và kéo dài đến frame 24, còn mã 14 kết thúc tại frame 6. Vì vậy, trong ba mã mới của khúc em, chỉ mã 12 và 13 có mặt ở điểm bàn giao. [Sổ ID](../../SO_ID.csv)
- **Frame 7, bàn giao cho Quân.** Các mã tại điểm bàn giao gồm Car 1, 2, 10, 12; Pedestrian 3, 4, 9, 13; và Cyclist 7. Car mã 12 tiếp tục sang khúc của Quân. Các mã được kiểm tra theo sổ ID và dữ liệu Phase 2. [Sổ ID](../../SO_ID.csv) · [Phase 2 của khúc](../../nop_bai/p2/2.json)

### Giữ guideline và sổ quyết định

Trong lượt rà trước khi nộp, nhóm phân công em cùng Quân đối chiếu người đi bộ ở frame 6–7. Em phụ trách căn cứ phân lớp trên ảnh và đám mây điểm. Quân đối chiếu mã của vật khi chuyển sang khúc 7–11. Phần em cần ghi vào sổ quyết định gồm frame, vật, quy tắc phân lớp và lý do chốt. [Phân công rà soát của nhóm](group_report.md) · [Sổ quyết định](../../QUYET_DINH.md)

## 4. Bằng chứng

- Bản gốc cá nhân: [Phase 2 trước khi thống nhất ID](../../nop_bai/p2/goc/2.json). Với Phase 1, [tệp trong thư mục goc](../../nop_bai/p1/goc/2.json) là snapshot bổ sung từ dữ liệu tái dựng sau tracking, không phải bản lịch sử trước kiểm chéo; bản xuất lịch sử còn thiếu.
- Bản sau sửa: [Phase 1 tái dựng của khúc 3–7](../../nop_bai/p1/2.json) và [Phase 2 sau QC của khúc 3–7](../../nop_bai/p2/2.json).
- Ghi nhận khác (nếu có): [Sổ quyết định](../../QUYET_DINH.md), [sổ ID](../../SO_ID.csv), [biên bản kiểm chéo](../../KIEM_CHEO.md) và [báo cáo nhóm](group_report.md).

## 5. Tự đánh giá và bài học rút ra

Bài học em rút ra khi giữ guideline là mỗi quy ước bổ sung cần gắn với một vật ở một frame cụ thể. Khi ghi vào sổ quyết định, em cần nêu rõ nhóm đã chốt cách gán nào và vì sao. Như vậy, người kiểm chéo có thể mở đúng frame để đối chiếu, còn người nhận khúc tiếp theo có thể áp dụng cùng quy ước.

Với việc bàn giao ID, trường hợp mã 12 và 14 cho thấy vì sao cần ghi cả frame đầu và frame cuối. Cả hai xuất hiện từ frame 4 nhưng chỉ mã 12 còn ở frame 7. Thông tin này giúp người nhận khúc phân biệt vật cần đối chiếu ở frame gối với vật đã kết thúc trước đó.
