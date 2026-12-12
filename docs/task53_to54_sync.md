# Đồng bộ nhãn QC task 53 sang task 54

Ngày 12/12/2026, **Nguyễn Hải Đăng xác nhận qua chat đã QC xong task 53** và yêu cầu đồng bộ sang task 54. Trợ lý thực hiện thao tác sao chép và kiểm tra dữ liệu; không ghi thành một lượt QC độc lập mới.

Người thực hiện QC và xác nhận kết quả nguồn: **Nguyễn Hải Đăng — 2A202603190**. Công việc QC được tổng hợp trong [nhật ký cá nhân](qc_nguyenhaidang.md) và [báo cáo cá nhân](../report/team/2A202603190_NguyenHaiDang.md).

- Nguồn: [task 53 / job 53](http://localhost:8080/tasks/53/jobs/53?frame=0).
- Đích: [task 54 / job 54](http://localhost:8080/tasks/54/jobs/54?frame=0).
- Đã đối chiếu SHA-256 của toàn bộ 25 point cloud và 25 ảnh camera: dữ liệu khớp từng tệp và cùng thứ tự frame 0–24.
- Bản QC nguồn có 3 Shape, 25 Track và 330 keyframe của Track. Đã thay nhãn task 54 bằng đúng nội dung nguồn, gồm lớp, thuộc tính, tọa độ/kích thước, yaw, `outside`, `occluded`, `gid`, group và khoảng hiện diện.
- Ánh xạ ID lớp và ID thuộc tính theo schema của task 54; ID annotation nội bộ được CVAT tạo mới. Sau khi bỏ khác biệt ID nội bộ, toàn bộ nội dung nhãn đích được kiểm tra khớp nguồn.
- Task 53 không bị thay đổi. Không đổi ảnh, tên task hoặc trạng thái workflow: job 53 vẫn `annotation / in progress`, job 54 vẫn `annotation / new`.
- Không push Git, ghép/nộp bài hoặc tự đánh dấu job hoàn tất trong thao tác đồng bộ này.

Đã lưu bản trước sửa của cả hai task, bản task 54 sau sửa và biên nhận kiểm tra tại `qc_local/task53_to_54/`:

- `task53_before.json`: bản nguồn do người dùng xác nhận QC xong.
- `task54_before.json`: bản đích trước đồng bộ, dùng đối chiếu/khôi phục khi cần.
- `task54_after.json`, `receipt.json`: bản đích sau đồng bộ và kết quả kiểm tra.
- `payload.json`, `manifest.json`: dữ liệu sao chép và ánh xạ schema.

Các hàng chờ QC local tạo trước lần đồng bộ là **tài liệu lịch sử**, không phản ánh nhãn task 54 hiện tại. Tải lại trang CVAT trước khi xem hoặc chỉnh tiếp để tránh dùng trạng thái cũ trong trình duyệt.
