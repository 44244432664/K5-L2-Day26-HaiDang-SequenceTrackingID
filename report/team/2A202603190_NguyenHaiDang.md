# Báo cáo cá nhân — Nguyễn Hải Đăng

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hải Đăng
- MSSV: 2A202603190
- Email: haidang453@gmail.com
- STT: 1
- Khúc phụ trách: frame 0–3; frame 3 gối với Cao Quang Linh
- Vai trò: Trưởng nhóm, điều phối repo và các mốc làm bài; người thực hiện và xác nhận QC task 53

## 2. Phần việc phụ trách

Theo [TEAM.md](../../TEAM.md), tôi phụ trách khúc frame 0–3 và điều phối công việc chung. Phần việc được phân công gồm:

- Chuẩn bị repo, mời thành viên, sao chép các sổ mẫu và nhắc các mốc Phase 1/Phase 2.
- Phối hợp nhóm hiệu chỉnh cách gán tại frame 0 và frame 12 trước khi chia khúc.
- Gán cuboid trong khúc ở Phase 1; giữ bản gốc trước kiểm chéo.
- Kiểm chéo khúc frame 3–7 của Cao Quang Linh ở cả hai phase và sửa khúc của mình theo góp ý của Đặng Quốc Thái.
- Trong Phase 2, nối Track trong khúc 0–3, cấp `gid` đầu tiên, bàn giao vật ở frame 3 cho Cao Quang Linh và ghi số ID vào `SO_ID.csv`.
- Ghép kết quả các khúc, xử lý bất đồng ở frame gối, theo dõi tự kiểm và rà soát bộ nộp.

Ngoài phần việc theo khúc, tôi trực tiếp QC chuỗi task 53 từ frame 0–24 và xác nhận hoàn tất QC nguồn. Trợ lý có hỗ trợ một số thao tác kỹ thuật theo chỉ định; phần hỗ trợ này được tách riêng, không ghi thành thao tác gán tay của tôi.

## 3. Công việc và kết quả

### QC task 53 — frame 0–24

Nguồn ban đầu là gói có nhãn prelabel do mô hình/auto-annotation tạo. Tôi chọn task 53 làm bản làm việc để rà và chỉnh trước khi xác nhận QC. Nhật ký ghi nhận giai đoạn nhập ban đầu có 242 box hiển thị sau nội suy, 35 Track và 4 Shape; đây là số liệu của snapshot ban đầu, không phải số liệu của bản cuối.

Trong quá trình QC pedestrian, tôi chỉ định:

- Năm Track trong phiên làm việc có ID 7, 8, 9, 10 và 16 dùng hướng của ID 9 tại frame 4; khoảng hiện diện 0–24. Trợ lý áp dụng yaw 0,11 rad và kiểm tra 125 trạng thái. Có 91 trạng thái được bổ sung sơ bộ để tôi tiếp tục rà.
- Các ID phiên 19, 24 và 28 lấy hướng riêng tại frame 17, hiện trong khoảng 7–24; ID 21 lấy hướng tại frame 10, hiện trong khoảng 10–24. Trợ lý áp dụng theo chỉ định và kiểm tra 69 trạng thái; có 23 trạng thái được bổ sung sơ bộ.

Các ID trên là số hiển thị trong phiên làm việc và có thể thay đổi sau khi tải lại; log kỹ thuật lưu ID Track máy chủ tương ứng. Các trạng thái được trợ lý bổ sung hoặc chỉnh hàng loạt không được tính thành số box tôi tự vẽ. Tôi tiếp tục kiểm tra/chỉnh trên CVAT và là người xác nhận task 53 đã QC xong.

Snapshot task 53 tại thời điểm đồng bộ có 3 Shape, 25 Track và 330 keyframe. Có 28 giá trị `gid` ở cấp Shape/Track còn trống trong snapshot đó. Đây là trạng thái của task QC trước các bản P2 được ghép và cấp ID về sau; không dùng số này để mô tả bộ P2 hiện tại.

### Đồng bộ task 53 sang task 54

Sau khi tôi xác nhận QC task 53 hoàn tất, tôi yêu cầu dùng kết quả đó đồng bộ sang task 54. Trợ lý thực hiện thao tác sao chép và kiểm tra:

- Đối chiếu SHA-256 của 25 point cloud và 25 ảnh camera; dữ liệu khớp theo thứ tự frame 0–24.
- Lưu bản task 54 trước khi thay đổi, sau đó sao chép nhãn từ task 53 và ánh xạ ID lớp/thuộc tính theo schema của task đích.
- Kiểm tra nội dung nhãn sau ánh xạ: lớp, thuộc tính, tọa độ/kích thước, yaw, trạng thái `outside`/`occluded`, `gid`, group và khoảng hiện diện khớp nguồn.
- Giữ nguyên task 53; không thay đổi trạng thái workflow của hai job.

Đây là thao tác đồng bộ dữ liệu, không phải lượt QC độc lập thứ hai. Trợ lý thực hiện sao chép; tôi là người xác nhận chất lượng nguồn và chỉ định đồng bộ.

### Đóng góp vào bộ Phase 1/Phase 2 hiện tại

Trong bảng tổng hợp đóng góp của nhóm, khúc 0–3 của tôi được thống kê:

| Bộ dữ liệu khúc 0–3 | Kết quả tổng hợp |
|---|---:|
| P2 trước khi thống nhất ID | 10 Track, 1 Shape |
| P2 sau QC | 10 Track, 1 Shape |
| P1 tái dựng sau tracking | 41 Shape |

Đây là thống kê theo khúc trong báo cáo nhóm, không phải tổng số vật duy nhất của toàn chuỗi; các khúc có frame gối và có thể cùng liên quan đến một Track.

Các file trong `nop_bai/p1/goc/` hiện là snapshot P1 tái dựng từ dữ liệu local sau tracking. Theo [ghi chú nguồn P1](../../nop_bai/p1/NGUON_GOC.md), chúng không phải bản gốc lịch sử trước kiểm chéo. Vì vậy, 41 Shape của khúc tôi không chứng minh số lượng hoặc nội dung gán tay ban đầu của Phase 1.

Ở mức toàn nhóm, bản ghép hiện tại có 23 Track, 232 lượt cuboid và 0 bất đồng tại các frame gối. Đây là kết quả sau xử lý của nhóm; không quy toàn bộ thao tác ghép, kiểm tra hoặc cấp ID thành đóng góp riêng của tôi.

### Hiệu chỉnh và kiểm chéo giữa các thành viên

TEAM.md phân công nhóm cùng hiệu chỉnh frame 0 và frame 12, đồng thời phân công tôi kiểm khúc frame 3–7 của Cao Quang Linh ở hai phase. Báo cáo nhóm ghi nhận Linh, Quân, Hưng và Thái đã gán độc lập frame 0/12. Nhật ký hiện có của tôi tập trung vào QC task 53; không có bảng tách riêng kết quả gán độc lập của tôi hoặc số lỗi tôi phát hiện/sửa trong lượt kiểm chéo Linh. Do đó, tôi không tự ghi số liệu chi tiết cho các lượt này.

## 4. Bằng chứng

- Phân công: [TEAM.md](../../TEAM.md)
- Nhật ký QC cá nhân: [docs/qc_nguyenhaidang.md](../../docs/qc_nguyenhaidang.md)
- Chi tiết đồng bộ pedestrian: [docs/pedestrian_sync.md](../../docs/pedestrian_sync.md)
- Kiểm tra đồng bộ task 53 → task 54: [docs/task53_to54_sync.md](../../docs/task53_to54_sync.md)
- P2 gốc theo khúc 0–3: [nop_bai/p2/goc/1.json](../../nop_bai/p2/goc/1.json)
- P2 sau QC theo khúc 0–3: [nop_bai/p2/1.json](../../nop_bai/p2/1.json)
- P1 tái dựng theo khúc 0–3: [nop_bai/p1/1.json](../../nop_bai/p1/1.json)
- Snapshot P1 tái dựng trong `goc/`: [nop_bai/p1/goc/1.json](../../nop_bai/p1/goc/1.json)
- Bản ghép P1 / P2: [nop_bai/p1/nhom.json](../../nop_bai/p1/nhom.json), [nop_bai/p2/nhom.json](../../nop_bai/p2/nhom.json)
- Nguồn gốc các snapshot P1: [nop_bai/p1/NGUON_GOC.md](../../nop_bai/p1/NGUON_GOC.md)
- Sổ ID, quyết định và kiểm chéo: [SO_ID.csv](../../SO_ID.csv), [QUYET_DINH.md](../../QUYET_DINH.md), [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Tổng hợp đóng góp nhóm: [group_report.md](group_report.md)

## 5. Tự đánh giá và giới hạn

Phần đã được xác nhận trực tiếp là tôi QC task 53 đến khi xác nhận hoàn tất và yêu cầu đồng bộ nhãn sang task 54. Các thao tác nhập, chỉnh hàng loạt, sao lưu, ánh xạ schema và sao chép được ghi nhận là hỗ trợ kỹ thuật; không ghi chúng thành thao tác gán tay cá nhân.

Nguồn nhãn ban đầu của task 53 là prelabel do mô hình/auto-annotation tạo. [RULES.md](../../RULES.md) không cho phép dùng mô hình để tạo hoặc sửa cuboid/Track thay cho gán tay; vì vậy việc QC task 53 và đồng bộ sang task 54 không tự nó chứng minh bộ nhãn đáp ứng quy định nguồn nhãn. Nhóm cần theo hướng dẫn của Coach về cách xử lý phần này.

Bài học rút ra là phải ghi rõ frame mốc, hướng riêng hay hướng chung và khoảng hiện diện trước khi sửa hàng loạt; tải lại CVAT trước khi tiếp tục chỉnh; lưu snapshot trước/sau; đối chiếu dữ liệu ảnh và point cloud trước khi đồng bộ; và phân biệt số liệu của snapshot lịch sử với bộ P2 hiện tại. Các snapshot P1 trong `goc/` được tái dựng sau tracking, không thay thế bản gốc lịch sử trước kiểm chéo.
