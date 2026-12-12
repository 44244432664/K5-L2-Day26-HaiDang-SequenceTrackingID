# Báo cáo cá nhân — Nguyễn Hải Đăng-2A202603190

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hải Đăng
- MSSV: 2A202603190
- Email: haidang453@gmail.com
- STT trong nhóm (khớp `<số>.json`): 1
- Khúc phụ trách (frame): 0–3 theo phân công; phạm vi QC bổ sung: toàn chuỗi 0–24 của task 53.
- Vai trò trong nhóm: Trưởng nhóm; người thực hiện QC và xác nhận hoàn tất QC task 53.

## 2. Phần việc phụ trách

Thực hiện chỉnh sửa và QC nhãn trên CVAT, đưa ra chỉ định về hướng và khoảng hiện diện của các pedestrian, kiểm tra lại kết quả và xác nhận đã QC xong task 53 ngày 12/12/2026. Sau QC, yêu cầu đồng bộ bản đã kiểm sang task 54 vì hai task sử dụng cùng dữ liệu.

Bản làm việc bắt đầu từ prelabel do mô hình/auto-annotation tạo. Trợ lý có hỗ trợ lọc sơ bộ, áp dụng các thao tác đồng bộ theo chỉ định, kiểm tra dữ liệu và tổng hợp tài liệu. Nguyễn Hải Đăng là người thực hiện QC và xác nhận kết quả cuối; lịch sử nguồn nhãn và thao tác hỗ trợ được giữ trong log.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Chưa có biên bản gán độc lập và thống nhất của cả nhóm; không tính QC một bản chung thành lượt hiệu chỉnh độc lập của các thành viên.
- **Phase 1 (cuboid):** Đã hoàn tất QC bản làm việc task 53 theo xác nhận cá nhân. Bản lưu tại thời điểm đồng bộ có 3 Shape và 25 Track với 330 keyframe. Đây là cấu trúc bản CVAT đã QC, chưa phải bộ Shape xuất riêng cho Phase 1 theo mẫu nộp.
- **Kiểm chéo & sửa lỗi:** Thực hiện QC task 53; chỉ định đồng bộ nhóm ID phiên 7/8/9/10/16 theo hướng ID 9 tại frame 4 trên khoảng 0–24; nhóm 19/24/28 theo hướng riêng tại frame 17 trên khoảng 7–24; ID 21 theo frame 10 trên khoảng 10–24. Trợ lý áp dụng các thay đổi hàng loạt, sau đó Nguyễn Hải Đăng tiếp tục sửa/QC và xác nhận hoàn tất task 53. Các số ID này thuộc phiên chỉ định, có thể đổi sau khi tải lại. Chưa có bằng chứng một lượt kiểm chéo độc lập của thành viên khác.
- **Phase 2 (tracking & `gid`):** Có rà hướng và khoảng hiện diện của pedestrian trên bản Track đang làm việc. Snapshot QC có 25 Track; cả 28 giá trị `gid` ở cấp Shape/Track còn trống. Chưa ghi nhận hoàn tất cấp `gid`, bàn giao ID giữa các khúc hoặc ghép Phase 2.

Số liệu bản QC nguồn và bản task 54 sau đồng bộ:

| Lớp | Shape riêng lẻ | Track | Keyframe trong Track |
|---|---:|---:|---:|
| Car | 3 | 9 | 98 |
| Pedestrian | 0 | 15 | 216 |
| Cyclist | 0 | 1 | 16 |
| **Tổng** | **3** | **25** | **330** |

330 là số keyframe được lưu trong Track, không phải số vật khác nhau hay tổng box hiển thị sau nội suy. Hai task khớp 25 point cloud và 25 ảnh camera; nhãn task 54 khớp nguồn về hình học, lớp, thuộc tính và khoảng hiện diện sau ánh xạ ID nội bộ. Thao tác sao chép không được tính thành lượt QC độc lập thứ hai.

## 4. Bằng chứng

- Bản QC nguồn: [task 53 / job 53](http://localhost:8080/tasks/53/jobs/53?frame=0); bản đồng bộ: [task 54 / job 54](http://localhost:8080/tasks/54/jobs/54?frame=0).
- Nhật ký QC cá nhân: [docs/qc_nguyenhaidang.md](../../docs/qc_nguyenhaidang.md).
- Chỉ định pedestrian và kết quả áp dụng: [docs/pedestrian_sync.md](../../docs/pedestrian_sync.md).
- Kiểm tra đồng bộ và danh sách bản sao lưu: [docs/task53_to54_sync.md](../../docs/task53_to54_sync.md).
- Sổ theo dõi: [QUYET_DINH.md](../../QUYET_DINH.md), [KIEM_CHEO.md](../../KIEM_CHEO.md); [SO_ID.csv](../../SO_ID.csv) hiện chưa có dòng cấp số.
- Bằng chứng local: `qc_local/task53_to_54/task53_before.json`, `task54_before.json`, `task54_after.json`, `receipt.json`; giữ ngoài Git theo cấu hình local.
- Bản gốc cá nhân dự kiến: `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`; bản sau sửa dự kiến: `nop_bai/p1/1.json`, `nop_bai/p2/1.json`. Các tệp này chưa được tạo; snapshot chung không được ghi thành bản gán độc lập cá nhân.

## 5. Tự đánh giá và bài học rút ra

Kết quả đã xác nhận: hoàn tất QC task 53 và dùng bản này làm nguồn đồng bộ task 54. Người thực hiện QC và xác nhận kết quả là Nguyễn Hải Đăng. Chưa có phép đo độc lập về sai số hình học hoặc chất lượng để quy đổi thành điểm hay tỷ lệ chính xác.

Các điểm rút ra từ quá trình xử lý: cần chỉ rõ frame mốc và khoảng hiện diện khi chỉnh hướng; phân biệt ID hiển thị trong phiên với ID Track máy chủ và `gid`; kiểm tra dữ liệu hai task và lưu bản trước sửa trước khi đồng bộ.

Phạm vi hoàn thành của báo cáo là QC và đồng bộ nêu trên. Các bản xuất cá nhân, sổ `gid`, ghép hai phase, kiểm tra bộ nộp và nộp bài chưa được xác nhận hoàn tất. Quy định nguồn nhãn của [RULES.md](../../RULES.md) vẫn áp dụng; xác nhận QC không thay đổi nguồn gốc prelabel.
