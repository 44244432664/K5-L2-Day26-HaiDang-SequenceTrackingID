# Báo cáo cá nhân — Nguyễn Hải Đăng

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hải Đăng
- MSSV: 2A202603190
- Email: haidang453@gmail.com
- STT: 1
- Khúc phụ trách: frame 0–3; frame 3 gối với Cao Quang Linh
- Vai trò: Trưởng nhóm, điều phối repo và các mốc làm bài; người QC task 53

## 2. Phần việc được phân công

Theo [TEAM.md](../../TEAM.md), tôi phụ trách khúc frame 0–3 và điều phối công việc chung. Các nhiệm vụ được phân công gồm:

- Chuẩn bị repo, mời thành viên, sao chép bộ sổ mẫu và nhắc các mốc Phase 1/Phase 2.
- Cùng nhóm hiệu chỉnh frame 0 và frame 12 trước khi chia khúc.
- Gán cuboid trong khúc ở Phase 1, giữ bản gốc trước kiểm chéo; trong Phase 2 nối Track, cấp `gid` đầu tiên và bàn giao ở frame 3 cho Cao Quang Linh.
- Kiểm chéo khúc frame 3–7 của Linh ở cả hai phase, sửa khúc của mình theo góp ý của Đặng Quốc Thái.
- Ghép kết quả các khúc, xử lý bất đồng ở frame gối, theo dõi tự kiểm và rà bộ nộp.

Ngoài phần việc theo khúc, tôi trực tiếp rà soát task 53 từ frame 0–24 và xác nhận hoàn tất QC nguồn. Các thao tác kỹ thuật được ghi riêng, không tính là phần gán nhãn thủ công của tôi.

## 3. Công việc và kết quả

### QC task 53 — frame 0–24

Task 53 ban đầu có gói nhãn prelabel được tạo bằng mô hình/auto-annotation. Tôi chọn task này làm bản làm việc, sau đó rà soát và chỉnh sửa trên CVAT trước khi xác nhận QC. Snapshot ở giai đoạn nhập ban đầu có 242 box hiển thị sau nội suy, gồm 35 Track và 4 Shape; đây là số liệu của snapshot ban đầu, không phải kết quả cuối.

Trong quá trình QC pedestrian, tôi chỉ định:

- Năm Track có ID hiển thị 7, 8, 9, 10 và 16 dùng hướng của ID 9 tại frame 4, trong khoảng frame 0–24. Thao tác áp dụng yaw 0,11 rad và kiểm tra 125 trạng thái có hỗ trợ AI; 91 trạng thái được bổ sung sơ bộ để tôi tiếp tục rà.
- Các ID hiển thị 19, 24 và 28 lấy hướng riêng tại frame 17, trong khoảng frame 7–24; ID 21 lấy hướng tại frame 10, trong khoảng frame 10–24. Thao tác áp dụng theo chỉ định và kiểm tra 69 trạng thái có hỗ trợ AI; 23 trạng thái được bổ sung sơ bộ.

ID hiển thị trong Objects có thể thay đổi sau khi tải lại CVAT; log kỹ thuật lưu ID Track máy chủ tương ứng. Các trạng thái được bổ sung hoặc chỉnh hàng loạt được tách khỏi số box tôi trực tiếp vẽ. Tôi tiếp tục kiểm tra, chỉnh sửa và là người xác nhận task 53 đã QC xong.

Snapshot task 53 tại thời điểm đồng bộ có 3 Shape, 25 Track và 330 keyframe. Có 28 giá trị `gid` cấp Shape/Track còn trống trong snapshot đó. Đây là trạng thái của task QC trước khi ghép các bản P2 và chuẩn hóa ID, không dùng để mô tả bộ P2 hiện tại.

### Đồng bộ task 53 sang task 54

Sau khi xác nhận QC task 53 hoàn tất, tôi yêu cầu dùng kết quả đó để đồng bộ nhãn sang task 54. Thao tác kỹ thuật sao chép và kiểm tra có hỗ trợ AI:

- Đối chiếu SHA-256 của 25 point cloud và 25 ảnh camera; dữ liệu khớp theo thứ tự frame 0–24.
- Lưu bản task 54 trước khi thay đổi, rồi sao chép nhãn từ task 53 và ánh xạ ID lớp/thuộc tính theo schema của task đích.
- Kiểm tra lớp, thuộc tính, tọa độ/kích thước, yaw, trạng thái `outside`/`occluded`, `gid`, group và khoảng hiện diện sau ánh xạ.
- Giữ nguyên task 53 và không thay đổi trạng thái workflow của hai job.

Đây là thao tác đồng bộ dữ liệu, không phải lượt QC độc lập thứ hai. Tôi xác nhận chất lượng nguồn và chỉ định đồng bộ; phần sao chép kỹ thuật được ghi riêng.

### Đóng góp vào bộ Phase 1/Phase 2 hiện tại

Theo bảng tổng hợp nhóm, khúc frame 0–3 của tôi có:

| Bộ dữ liệu khúc 0–3        |  Kết quả tổng hợp |
| -------------------------- | ----------------: |
| P2 trước khi thống nhất ID | 10 Track, 1 Shape |
| P2 sau QC                  | 10 Track, 1 Shape |
| P1 tái dựng sau tracking   |          41 Shape |

Đây là số liệu theo khúc, không phải số vật duy nhất của toàn chuỗi; các khúc có frame gối và có thể cùng liên quan đến một Track.

Các snapshot P1 trong `nop_bai/p1/goc/` được tái dựng từ dữ liệu local sau tracking, không phải bản gốc lịch sử trước kiểm chéo. Vì vậy, 41 Shape của khúc tôi không chứng minh số lượng hoặc nội dung gán tay ban đầu của Phase 1.

Ở mức toàn nhóm, bản ghép hiện có 23 Track, 232 lượt cuboid và 0 bất đồng tại các frame gối. Đây là kết quả chung sau xử lý; tôi không quy toàn bộ thao tác ghép, kiểm tra hoặc cấp ID thành đóng góp riêng của mình.

### Hiệu chỉnh và kiểm chéo

Theo TEAM.md, cả nhóm cùng hiệu chỉnh frame 0 và frame 12; tôi kiểm chéo khúc frame 3–7 của Linh ở hai phase. Báo cáo nhóm ghi nhận Linh, Quân, Hưng và Thái đã gán độc lập hai frame mốc. Hiện không có bảng tách riêng kết quả gán độc lập của tôi hoặc số lỗi tôi phát hiện/sửa trong lượt kiểm chéo Linh, nên tôi không tự ghi số liệu cá nhân cho các phần này.

## 4. Bằng chứng

- Phân công: [TEAM.md](../../TEAM.md)
- P2 khúc 0–3: [snapshot trước QC](../../nop_bai/p2/goc/1.json) · [bản sau QC](../../nop_bai/p2/1.json)
- P1 khúc 0–3: [bản hiện tại](../../nop_bai/p1/1.json) · [snapshot trong `goc/`](../../nop_bai/p1/goc/1.json)
- Bản ghép: [P1](../../nop_bai/p1/nhom.json) · [P2](../../nop_bai/p2/nhom.json)
- Sổ ID, quyết định và kiểm chéo: [SO_ID.csv](../../SO_ID.csv), [QUYET_DINH.md](../../QUYET_DINH.md), [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Tổng hợp nhóm: [group_report.md](group_report.md)

Nhật ký thao tác kỹ thuật phụ trợ không nằm trong bộ nộp; các số liệu QC nêu trên được phân biệt với số liệu của bản xuất cuối.

## 5. Tự đánh giá và giới hạn

Phần việc được xác nhận trực tiếp là tôi rà soát task 53 đến khi xác nhận QC xong và yêu cầu đồng bộ sang task 54. Việc gán nhãn thủ công, quyết định QC và thao tác kỹ thuật hỗ trợ được tách riêng trong báo cáo; các thao tác kỹ thuật không được tính thành box tôi tự vẽ.

Nguồn ban đầu của task 53 là prelabel do mô hình/auto-annotation tạo. [RULES.md](../../RULES.md) không cho phép dùng nhãn mô hình để tạo hoặc sửa cuboid/Track thay cho việc gán tay trên CVAT. Vì vậy, việc QC task 53 và đồng bộ sang task 54 chưa tự chứng minh bộ nhãn đáp ứng quy định về nguồn nhãn; nhóm cần xin hướng dẫn của Coach.

Bài học rút ra là cần ghi rõ frame mốc, hướng dùng chung hay hướng riêng và khoảng hiện diện trước khi chỉnh hàng loạt; tải lại CVAT trước khi tiếp tục sửa; lưu snapshot trước/sau; đối chiếu ảnh và point cloud trước khi đồng bộ; đồng thời phân biệt snapshot lịch sử với dữ liệu tái dựng.
