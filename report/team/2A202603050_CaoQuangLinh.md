# Báo cáo cá nhân — Cao Quang Linh-2A202603050

## 1. Thông tin thành viên

- Họ tên: Cao Quang Linh
- MSSV: 2A202603050
- Email: caolinhcao12345@gmail.com
- STT trong nhóm (khớp `<số>.json`): 2 (`2.json`)
- Khúc phụ trách (frame): 3–7
- Vai trò trong nhóm: Giữ guideline và sổ quyết định.

## 2. Phần việc phụ trách

Em phụ trách năm frame từ 3 đến 7. Với vai trò giữ guideline, em cùng nhóm đối chiếu cách chọn vật, phân lớp và đặt cuboid khi hiệu chỉnh. Trong khúc của mình, em gán Shape ở Phase 1 và theo dõi cùng một vật qua các frame ở Phase 2. Hai frame gối là nơi em phối hợp với Nguyễn Hải Đăng (frame 3) và Đặng Minh Quân (frame 7). [Phân công của nhóm](../../TEAM.md)

Trong phần giữ guideline, nhiệm vụ của em là giúp nhóm trả lời hai câu hỏi cho từng vật: vật có đủ điều kiện gán hay không và thuộc lớp nào. Điều kiện chung gồm nhìn thấy vật trên ảnh camera, cách xe ghi hình tối đa 40 m và có ít nhất 10 điểm LiDAR. Chẳng hạn, người dắt xe đạp thuộc lớp Pedestrian, còn người đang ngồi trên xe đạp thuộc lớp Cyclist, với một khối bao cả người và xe. Khi có hai cách hiểu, phần việc của em là ghi frame, vật, các ý kiến, quyết định chung và căn cứ vào sổ để người làm khúc kế tiếp áp dụng cùng quy ước. [Guideline](../../GUIDELINE.md) · [Sổ quyết định](../../QUYET_DINH.md)

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Em đã gán độc lập hai frame rồi cùng nhóm thống nhất cách gán trước khi làm khúc riêng. Phiếu hiệu chỉnh chưa ghi số vật hoặc số bất đồng của em ở từng frame. [Phiếu hiệu chỉnh](../../CP2_HIEU_CHINH.md)
- **Phase 1 (cuboid):** Em đã gán Shape cho khúc 3–7. Tệp Phase 1 hiện lưu 54 Shape trên năm frame. Số đếm này lấy từ bản tái dựng sau tracking. [Dữ liệu Phase 1](../../nop_bai/p1/2.json)
- **Kiểm chéo & sửa lỗi:** Em kiểm chéo khúc 7–11 của Quân và sửa khúc 3–7 theo góp ý của Đăng. Ở hai đầu khúc, em cùng người phụ trách khúc liền kề đối chiếu các vật xuất hiện trên cùng một frame. Bảng đối chiếu ghi 10 cặp vật ở frame 3 và 9 cặp ở frame 7. [Bảng đối chiếu frame gối](../../DOI_CHIEU_FRAME_GOI.csv)
- **Phase 2 (tracking & `gid`):** Em nhận `gid` từ Đăng tại frame 3 và bàn giao cho Quân tại frame 7 để một vật giữ cùng mã khi chuyển khúc. Bản chụp khúc của em trước khi thống nhất ID có 13 Track và 1 Shape rời. Bản sau kiểm tra chất lượng (QC) có 13 Track và 0 Shape rời. [Bản chụp Phase 2](../../nop_bai/p2/goc/2.json) · [Bản sau QC](../../nop_bai/p2/2.json)

**Kết quả Phase 1 theo từng frame.** Mỗi Shape là một lần xuất hiện của vật ở một frame. Một vật còn xuất hiện ở frame kế tiếp được tính thêm một lần trong bảng. [Tệp Shape của khúc 3–7](../../nop_bai/p1/2.json)

| Frame | Car | Pedestrian | Cyclist | Tổng Shape |
|---:|---:|---:|---:|---:|
| 3 | 4 | 5 | 1 | 10 |
| 4 | 5 | 7 | 1 | 13 |
| 5 | 5 | 6 | 1 | 12 |
| 6 | 4 | 5 | 1 | 10 |
| 7 | 4 | 4 | 1 | 9 |
| **Cả khúc** | **22** | **27** | **5** | **54** |

**Nhận, cấp và bàn giao ID trong Phase 2.**

- **Frame 3, nhận từ Đăng.** Có 10 vật chung giữa hai khúc. Bốn xe Car mang mã 1, 2, 8, 10. Năm người đi bộ mang mã 3, 4, 5, 6, 9. Vật lớp Cyclist mang mã 7. Cả 10 cặp đều có giá trị 0 ở cột sai lệch của bảng đối chiếu. [Đối chiếu frame 3](../../DOI_CHIEU_FRAME_GOI.csv)
- **Frame 4–6, theo dõi các vật mới.** Sổ ID ghi STT 2 ở cột người cấp cho ba mã cùng bắt đầu tại frame 4. Mã 12 là Car, xuất hiện đến frame 7. Hai mã còn lại là Pedestrian: mã 13 tiếp tục sang khúc của Quân và kéo dài đến frame 24, còn mã 14 kết thúc tại frame 6. Vì vậy, trong ba mã mới của khúc em, chỉ mã 12 và 13 có mặt ở điểm bàn giao. [Sổ ID](../../SO_ID.csv)
- **Frame 7, bàn giao cho Quân.** Chín vật chung gồm bốn Car (1, 2, 10, 12), bốn Pedestrian (3, 4, 9, 13) và một Cyclist (7). Cả chín cặp có giá trị 0 ở cột sai lệch. Một ví dụ cụ thể là Car mã 12: bảng đối chiếu ghép Track ở khúc em với Shape ở đầu khúc của Quân và ghi cùng mã 12 cho cặp này. [Đối chiếu frame 7](../../DOI_CHIEU_FRAME_GOI.csv)

## 4. Bằng chứng

- Bản gốc cá nhân: [Phase 2 trước khi thống nhất ID](../../nop_bai/p2/goc/2.json). Với Phase 1, [tệp trong thư mục goc](../../nop_bai/p1/goc/2.json) là bản sao bổ sung từ dữ liệu tái dựng sau tracking. Bản xuất lịch sử trước kiểm chéo còn thiếu. [Ghi chú nguồn Phase 1](../../nop_bai/p1/NGUON_GOC.md)
- Bản sau sửa: [Phase 1 tái dựng của khúc 3–7](../../nop_bai/p1/2.json) và [Phase 2 sau QC của khúc 3–7](../../nop_bai/p2/2.json).
- Ghi nhận khác (nếu có): [Sổ quyết định](../../QUYET_DINH.md), [sổ ID](../../SO_ID.csv), [biên bản kiểm chéo](../../KIEM_CHEO.md) và [báo cáo nhóm](group_report.md).

## 5. Tự đánh giá và bài học rút ra

Bài học em rút ra khi giữ guideline là mỗi quy ước bổ sung cần gắn với một vật ở một frame cụ thể. Khi ghi vào sổ quyết định, em cần nêu rõ nhóm đã chốt cách gán nào và vì sao. Như vậy, người kiểm chéo có thể mở đúng frame để đối chiếu, còn người nhận khúc tiếp theo có thể áp dụng cùng quy ước.

Với việc bàn giao ID, trường hợp mã 12 và 14 cho thấy vì sao cần ghi cả frame đầu và frame cuối. Cả hai xuất hiện từ frame 4 nhưng chỉ mã 12 còn ở frame 7. Thông tin này giúp người nhận khúc phân biệt vật cần đối chiếu ở frame gối với vật đã kết thúc trước đó.
