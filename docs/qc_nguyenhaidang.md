# Nhật ký QC — Nguyễn Hải Đăng

Ngày ghi: 12/12/2026 (GMT+7). Người thực hiện QC, đưa ra quyết định chỉnh sửa và xác nhận kết quả: **Nguyễn Hải Đăng — 2A202603190**.

Trạng thái cuối được ghi theo xác nhận trực tiếp của Nguyễn Hải Đăng: **đã QC xong task 53**. Task 54 nhận bản sao nhãn đã QC từ task 53. Việc đồng bộ không phải một lượt kiểm chéo độc lập mới.

| Mốc | Công việc và quyết định của người QC | Thao tác hỗ trợ / bằng chứng | Kết quả ghi nhận |
|---|---|---|---|
| Chuẩn bị | Chọn dùng gói job 80 làm bản sơ bộ để tự kiểm tra; xác nhận nguồn là mô hình/auto-annotation. | Trợ lý nhập task 53, lọc sơ bộ và lập hàng chờ local. | Bản ban đầu có 35 Track, 4 Shape; 242 box hiển thị sau nội suy. Các số này thuộc giai đoạn đầu. |
| Bản job 74 | Yêu cầu bổ sung frame trống và phân loại QC trên cùng chuỗi dữ liệu. | Trợ lý chuẩn bị bản task 54 và ghi các nghi vấn local. | Bản đích trước đồng bộ có 229 Shape; đã được thay bằng bản task 53 sau khi người dùng QC xong. |
| Pedestrian — lần 1 | Chỉ định ID phiên 7/8/9/10/16 cùng hướng ID 9 tại frame 4, hiện 0–24, không occluded/outside; tiếp tục chỉnh và QC. | Trợ lý áp dụng yaw 0,11 rad và kiểm 125 trạng thái, trong đó 91 trạng thái bổ sung sơ bộ. Log: `qc_local/ped_sync/`. | Kết quả bước hỗ trợ được bàn giao cho Nguyễn Hải Đăng tiếp tục QC. |
| Pedestrian — lần 2 | Chỉ định 19/24/28 lấy hướng riêng tại frame 17, hiện 7–24; ID 21 lấy hướng tại frame 10, hiện 10–24; tiếp tục chỉnh và QC. | Trợ lý áp dụng và kiểm 69 trạng thái, trong đó 23 trạng thái bổ sung sơ bộ. Log: `qc_local/ped_sync_2/`. | Không tính số trạng thái hỗ trợ thành số box người dùng tự vẽ hoặc số lỗi người dùng đã sửa. |
| Chốt QC nguồn | Nguyễn Hải Đăng xác nhận: “Tôi đã QC xong task 53”; yêu cầu sync sang task 54. | Lưu snapshot nguồn tại `qc_local/task53_to_54/task53_before.json`. | QC nguồn hoàn tất theo xác nhận người thực hiện. Snapshot có 3 Shape, 25 Track, 330 keyframe. |
| Đồng bộ | Chọn task 53 làm nguồn nhãn đã QC cho task 54. | Trợ lý đối chiếu hash 50 tệp dữ liệu, sao lưu đích, sao chép và kiểm tra nhãn sau ánh xạ ID. Biên nhận: `qc_local/task53_to_54/receipt.json`. | Nguồn không đổi; nhãn đích khớp nguồn. Không thay đổi trạng thái workflow CVAT. |
| Tổng hợp hồ sơ | Yêu cầu ghi log và báo cáo cá nhân dựa trên các lượt QC đã thực hiện. | Trợ lý tổng hợp từ chỉ định, xác nhận của người dùng và snapshot đã kiểm tra. | Báo cáo ghi Nguyễn Hải Đăng là người thực hiện QC; giữ đúng lịch sử nguồn nhãn và thao tác hỗ trợ. |

Snapshot tại thời điểm đồng bộ gồm 3 Shape Car; 9 Track Car / 98 keyframe, 15 Track Pedestrian / 216 keyframe, 1 Track Cyclist / 16 keyframe. Keyframe không đồng nghĩa với tổng box hiển thị sau nội suy. Cả 28 giá trị `gid` cấp Shape/Track còn trống.

Các hàng chờ QC trước đó chỉ phản ánh lịch sử. Không dùng số ID phiên hoặc số lượng sơ bộ làm số liệu của bản cuối. Chưa có bảng đối chiếu để xác định chính xác tổng số thao tác sửa tay, thời gian QC hoặc số lỗi do người dùng sửa; không suy diễn các số này từ chênh lệch số Track/Shape.

Đây là ghi nhận QC bản làm việc, không xác nhận đã hoàn tất các bản xuất cá nhân, ghép hai phase hoặc điều kiện nguồn nhãn của `RULES.md`. Không thay đổi log kỹ thuật cũ thành thao tác thủ công của người QC.

Tham chiếu: [báo cáo cá nhân](../report/team/2A202603190_NguyenHaiDang.md), [đồng bộ pedestrian](pedestrian_sync.md), [đồng bộ task 53 → 54](task53_to54_sync.md), [sổ quyết định](../QUYET_DINH.md), [biên bản QC](../KIEM_CHEO.md).
