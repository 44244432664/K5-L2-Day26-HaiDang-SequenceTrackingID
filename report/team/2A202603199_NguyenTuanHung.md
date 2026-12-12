# Báo cáo cá nhân — Nguyễn Tuấn Hưng

## 1. Thông tin thành viên

- Họ tên: Nguyễn Tuấn Hưng
- MSSV: 2A202603199
- Email: hungnn91296@gmail.com
- STT: 4
- Khúc phụ trách: frame 11–16; frame 11 gối với Đặng Minh Quân, frame 16 gối với Đặng Quốc Thái
- Vai trò: QC, giữ `KIEM_CHEO.md`, kiêm tổng hợp báo cáo nhóm

## 2. Phần việc được phân công

Theo [TEAM.md](../../TEAM.md), tôi phụ trách khúc frame 11–16 trong cả hai phase. Công việc được phân công gồm:

- Tham gia gán độc lập frame 0 và frame 12 cùng nhóm, sau đó đối chiếu kết quả để thống nhất cách gán.
- Làm phần nhãn trong khúc 11–16; đối chiếu frame gối 11 với Đặng Minh Quân và frame gối 16 với Đặng Quốc Thái.
- Kiểm chéo khúc frame 16–24 của Đặng Quốc Thái ở cả Phase 1 và Phase 2; ghi nhận vấn đề, người sửa và trạng thái xử lý trong `KIEM_CHEO.md`.
- Sửa khúc của mình theo góp ý kiểm chéo từ Đặng Minh Quân.
- Trong Phase 2, nhận bàn giao `gid` ở frame 11 từ Đặng Minh Quân, duy trì ID của vật xuyên suốt khúc, ghi các ID mới vào `SO_ID.csv` và bàn giao ID ở frame 16 cho Đặng Quốc Thái.
- Rà trạng thái Track bị che hoàn toàn bằng `Occluded (Q)` và thời điểm vật ra khỏi vùng bằng `Outside (O)`.
- Tổng hợp báo cáo nhóm từ số liệu và xác nhận của các thành viên; phân biệt kết quả thực tế với phần chưa có bằng chứng.

## 3. Công việc và kết quả

### Hiệu chỉnh frame 0 và frame 12

Báo cáo nhóm ghi nhận tôi cùng Cao Quang Linh, Đặng Minh Quân và Đặng Quốc Thái đã tham gia gán độc lập hai frame này, sau đó đối chiếu và thống nhất cách làm. Việc này là bước hiệu chỉnh chung, không phải số liệu về độ chính xác của từng thành viên.

Hiện không có bảng lưu đầy đủ số lượng bất đồng ban đầu theo từng người hoặc từng frame. Vì vậy tôi không ghi một con số bất đồng cho lượt hiệu chỉnh này.

### Phase 1 — cuboid

Trong bản Phase 1 tái dựng, khúc của tôi được tổng hợp là **44 Shape**. Đây là số liệu của bản tái dựng sau tracking, không phải số Shape trong bản gốc Phase 1 trước tracking.

Hiện đã có snapshot tại `nop_bai/p1/goc/4.json`, nhưng theo [ghi chú nguồn P1](../../nop_bai/p1/NGUON_GOC.md), các snapshot trong thư mục `goc/` được tái dựng từ dữ liệu local sau tracking. Vì vậy, chúng không phải bản gốc lịch sử trước kiểm chéo và không chứng minh được số lượng hoặc nội dung gán ban đầu ở Phase 1.

### Kiểm chéo và xử lý

Theo phân công, tôi kiểm chéo khúc frame 16–24 của Đặng Quốc Thái ở hai phase, đồng thời sửa khúc 11–16 theo góp ý của Đặng Minh Quân. Tôi đối chiếu các vật tại frame gối 11 và 16 để giữ liên tục về vật thể, lớp và thông tin tracking.

Biên bản tổng hợp ghi nhận hai lần ghép hiện tại có **0 bất đồng tại các frame gối**. Đây là kết quả kiểm tra trên bản ghép sau xử lý, không phải số lỗi ban đầu do riêng tôi phát hiện hoặc sửa. Số lỗi kiểm chéo riêng của tôi theo từng frame chưa được tách thành thống kê cá nhân.

### Phase 2 — tracking và `gid`

Tệp P2 gốc của khúc tôi (`nop_bai/p2/goc/4.json`) có **8 Track và 2 Shape** theo thống kê đóng góp trong báo cáo nhóm. Bản P2 sau QC (`nop_bai/p2/4.json`) cũng có **8 Track và 2 Shape**. Số liệu này mô tả phần khúc được tổng hợp; do có frame gối và Track nối qua nhiều khúc, không cộng trực tiếp các số của thành viên để suy ra số đối tượng duy nhất của toàn chuỗi.

Trong quy trình tracking, tôi nhận `gid` tại frame 11 từ Đặng Minh Quân, kiểm tra tính liên tục trong khúc, rồi bàn giao tại frame 16 cho Đặng Quốc Thái. Tôi cũng rà cách đánh dấu `Occluded (Q)` cho frame nội suy khi vật bị che hoàn toàn và `Outside (O)` tại frame đầu tiên vật ra khỏi vùng gán. Không tự điền mã ID cụ thể vào báo cáo này khi không có đối chiếu từng dòng giữa Track và sổ ID.

Ở mức toàn nhóm, lần ghép Phase 2 đầu có **56 lỗi thiếu `gid`**. Biên bản ghi nhận sau khi thống nhất ID, lần ghép hiện tại có **23 Track** và **0 bất đồng tại frame gối**. Đây là số liệu của toàn nhóm, không phải kết quả riêng khúc của tôi.

### Tổng hợp báo cáo nhóm

Tôi chịu trách nhiệm tổng hợp `report/team/group_report.md`, gồm quy trình phối hợp, kết quả ghép, thống kê đóng góp từng khúc, các vấn đề cần giải thích và đề xuất cải thiện quy trình. Khi tổng hợp, tôi giữ riêng:

- Số liệu của khúc cá nhân và số liệu của bản ghép toàn nhóm.
- P1 tái dựng sau tracking và bản gốc P1 trước tracking.
- QC nhãn và thao tác hỗ trợ kỹ thuật như ghép, cấp ID hoặc đồng bộ dữ liệu.

Báo cáo nhóm ghi nhận bản ghép hiện tại có 23 Track, 232 lượt cuboid và 0 bất đồng tại frame gối. Bất đồng Phase 1 ở lần ghép ban đầu chưa có số liệu xác nhận, nên không ghi thành 0.

## 4. Bằng chứng

- Phân công và vai trò: [TEAM.md](../../TEAM.md)
- P2 gốc của khúc 11–16: [nop_bai/p2/goc/4.json](../../nop_bai/p2/goc/4.json)
- P2 sau QC của khúc 11–16: [nop_bai/p2/4.json](../../nop_bai/p2/4.json)
- P1 tái dựng của khúc 11–16: [nop_bai/p1/4.json](../../nop_bai/p1/4.json)
- Snapshot P1 tái dựng trong `goc/`: [nop_bai/p1/goc/4.json](../../nop_bai/p1/goc/4.json)
- Bản ghép Phase 1: [nop_bai/p1/nhom.json](../../nop_bai/p1/nhom.json)
- Bản ghép Phase 2: [nop_bai/p2/nhom.json](../../nop_bai/p2/nhom.json)
- Nhật ký kiểm chéo: [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Sổ ID nhóm: [SO_ID.csv](../../SO_ID.csv)
- Sổ quyết định: [QUYET_DINH.md](../../QUYET_DINH.md)
- Báo cáo tổng hợp nhóm: [group_report.md](group_report.md)
- Nguồn gốc các snapshot P1: [NGUON_GOC.md](../../nop_bai/p1/NGUON_GOC.md)

**Giới hạn bằng chứng:** Snapshot `nop_bai/p1/goc/4.json` hiện có là bản tái dựng, không phải bản gốc lịch sử trước tracking. Thống kê bất đồng Phase 1 ban đầu và số lỗi kiểm chéo riêng của tôi cũng chưa có dữ liệu tách riêng.

## 5. Tự đánh giá và bài học rút ra

Phần việc của tôi bao gồm khúc frame 11–16, kiểm chéo khúc kế tiếp, phối hợp bàn giao `gid` tại hai frame gối và tổng hợp báo cáo nhóm. Bài học chính là cần lưu bản gốc trước khi chỉnh hoặc tái dựng, ghi số liệu bất đồng ngay ở từng lần ghép, và xác định rõ số liệu thuộc cá nhân hay toàn nhóm. Khi dữ liệu không đủ, cần ghi “chưa có số liệu” thay vì suy diễn thành không có lỗi.

Nếu thực hiện lại, tôi sẽ kiểm tra và lưu đủ bản gốc P1 trước tracking, ghi từng lượt kiểm chéo với frame/vật/vấn đề/trạng thái sửa, đồng thời đối chiếu `SO_ID.csv` với các Track trước khi bàn giao tại frame 11 và 16.
