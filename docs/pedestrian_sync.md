# Đồng bộ nhóm pedestrian trong job 53

**Cập nhật sau các thao tác bên dưới — 12/12/2026:** Nguyễn Hải Đăng đã tiếp tục chỉnh/QC và xác nhận QC xong task 53. Bản đã QC được dùng đồng bộ sang task 54. Các mô tả “chưa chốt QC” dưới đây là trạng thái tại thời điểm hỗ trợ, được giữ làm lịch sử. Xem [nhật ký QC cá nhân](qc_nguyenhaidang.md).

Ngày 12/12/2026. Người chỉ định và tiếp tục sửa/QC: **Nguyễn Hải Đăng**. Phần đồng bộ dưới đây do trợ lý áp dụng theo chỉ định của người dùng; chưa ghi nhận người dùng chốt chất lượng sau thao tác.

Job: [task 53 / job 53, frame mốc 4](http://localhost:8080/tasks/53/jobs/53?frame=4).

| ID trong Objects | ID Track máy chủ | Phạm vi |
|---:|---:|---|
| 7 | 98 | Frame 0–24 |
| 8 | 99 | Frame 0–24 |
| 9 | 100 | Frame 0–24 |
| 10 | 101 | Frame 0–24 |
| 16 | 108 | Frame 0–24 |

Người dùng chọn **cả 5 cùng hướng ID 9 tại `pointcloud/000004.pcd`**, thay vì giữ hướng riêng từng ID ở frame mốc. Yaw đã áp dụng là **0,11 rad ≈ 6,3025°**.

- Mỗi Track có 25 keyframe, tổng 125 trạng thái: 5 box được chọn cùng hiện ở mọi frame 0–24.
- Tất cả 125 trạng thái có `outside=false`, `occluded=false` và thuộc tính `occlusion=0`.
- Vị trí và kích thước của các trạng thái đã hiện trong bản trước sửa được giữ nguyên; chỉ đồng bộ yaw và cờ hiển thị theo yêu cầu.
- Bổ sung 91 trạng thái trước đó chưa hiện: ước lượng vị trí từ chuyển động chung của nhóm và độ dịch mặt đường trong point cloud; kích thước lấy từ box mốc của từng người. Đây là vị trí sơ bộ để người dùng tiếp tục sửa, chưa phải xác nhận độ khít.
- Các Track/Shape khác trong job 53 và toàn bộ task 54 được kiểm tra không đổi. Không xóa các pedestrian ngoài nhóm 5 ID nêu trên.
- `gid` và thuộc tính cấp Track được giữ nguyên. Job vẫn `annotation / in progress`, chưa đánh dấu hoàn tất.

Trước khi tiếp tục sửa, **tải lại trang job CVAT** để nhận dữ liệu mới, tránh lưu đè từ trạng thái cũ còn trong trình duyệt.

Log local trong `qc_local/ped_sync/`: `before.json`, `after.json`, `patch.json`, `changes.json`, `manifest.json`. Bản trước sửa lưu cả các chỉnh sửa đã có của người dùng, phục vụ đối chiếu hoặc hoàn tác có phạm vi.

Các hàng chờ và hình chiếu local lập trước lần đồng bộ này không phản ánh thay đổi mới của 5 Track trên; dùng dữ liệu CVAT hiện tại và log trước/sau khi tiếp tục QC.

## Lần 2 — bốn pedestrian theo mốc frame 17 và 10

Tiếp tục trên **task/job 53** theo yêu cầu của Nguyễn Hải Đăng. Số ID trong bảng là số ở phiên người dùng chỉ định; do người dùng đã xóa bớt đối tượng, số hiển thị có thể đổi sau khi tải lại. Thao tác bám các ID Track máy chủ cố định dưới đây.

| ID trong phiên người dùng | ID Track máy chủ | Frame lấy hướng | Khoảng hiện diện | Yaw áp dụng |
|---:|---:|---:|---|---|
| 19 | 111 | 17 | 7–24 | -3,061933617 rad, tương đương 184,56° |
| 24 | 116 | 17 | 7–24 | 2,840219418 rad, khoảng 162,73° |
| 28 | 120 | 17 | 7–24 | 3,065727091 rad, khoảng 175,65° |
| 21 | 113 | 10 | 10–24 | 0,047307887 rad, khoảng 2,71° |

- Mỗi pedestrian lấy **hướng riêng của mình tại frame mốc**. Không thay bằng một yaw chung cho cả nhóm.
- Đã kiểm tra 69 trạng thái: 3 × 18 frame cho ID 19/24/28 và 15 frame cho ID 21. Mọi trạng thái có `outside=false`, `occluded=false`, `occlusion=0`.
- Giữ nguyên vị trí/kích thước đã hiện trong snapshot mới nhất của người dùng. Bổ sung 23 trạng thái chưa hiện bằng chuyển động ước lượng và độ dịch mặt đường; kích thước lấy từ box mốc tương ứng.
- Giữ nguyên toàn bộ đối tượng ngoài 4 Track được chọn, bao gồm nhóm đã đồng bộ lần trước. Task 54 và `gid` không đổi; job vẫn `annotation / in progress`.
- Người chỉ định và tiếp tục chỉnh/QC: Nguyễn Hải Đăng. Trợ lý áp dụng phần đồng bộ theo chỉ định; chưa ghi nhận người dùng chốt chất lượng sau thao tác.

Log local lần này: `qc_local/ped_sync_2/before.json`, `after.json`, `patch.json`, `changes.json`, `manifest.json`. **Tải lại job CVAT trước khi sửa tiếp** để tránh lưu đè trạng thái cũ.
