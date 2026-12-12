# CP1–CP2 — Phiếu thực hiện của nhóm HaiDang

Người điều phối hiệu chỉnh và giữ sổ: **Cao Quang Linh**. Đã chuẩn bị kỹ thuật CP1 cho cả nhóm; phần CP2 vẫn để trống để ghi kết quả thực tế, chưa phải bằng chứng đã gán hoặc đã đồng thuận.

## 1. CP1: từng thành viên mở task riêng trên máy dùng chung

Theo lựa chọn của nhóm, cả 5 người dùng chung CVAT trên máy này, tài khoản `linhcao`, mỗi người một task độc lập. **Đã import xong, không cần tạo lại các task bên dưới.** Các bước import sau chỉ để tham khảo nếu chuyển sang máy riêng:

1. Mở `http://localhost:8080`, đăng nhập.
2. Vào **Tasks → + → Create from backup**, chọn `cvat/d26_nhom_backup.zip` trong repo. Không dùng Create new task để tải trực tiếp ZIP backup.
3. Chờ import xong; task mặc định có tên `d26v2-nhom-25`, đổi thành **P1**.
4. Mở job, xác nhận point cloud và camera hiển thị, frame từ **0 đến 24**, chưa có cuboid.
5. Xác nhận 5 lớp: `Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`; các thuộc tính `occlusion`, `truncated`, `uncertain`, `gid`.
6. Ghi link task/job và đánh dấu ở bảng dưới. Link localhost chỉ mở được trên máy đang chạy CVAT tương ứng.

Máy được kiểm tra ngày 12/12/2026 chạy CVAT **2.83.0**, đã import backup thành công bằng chức năng import của CVAT qua Docker. Tên task dùng `D26-P1-<STT>-<HoTen>` thay vì cùng tên P1 để tránh nhầm trên máy dùng chung. Cả 5 task đã kiểm tra phía server: dimension 3D, 25 frame (0–24), 25 PCD, 25 ảnh camera, đủ 5 lớp, 0 Shape/Track/Tag. Chưa kiểm tra hiển thị trên trình duyệt.

| STT | Thành viên | Vai trò | Khúc Phase 1 sau hiệu chỉnh | Task/job P1 | Import và kiểm tra xong | Đã đọc guideline/phối hợp | Quyền collaborator |
|---|---|---|---|---|---|---|---|
| 1 | Nguyễn Hải Đăng | Trưởng nhóm | 0–3 | [Task 66 / Job 69](http://localhost:8080/tasks/66/jobs/69) | Server đạt; chờ xác nhận UI | Chưa xác nhận | Xem danh sách bên dưới |
| 2 | Cao Quang Linh | Giữ guideline / sổ quyết định | 3–7 | [Task 67 / Job 70](http://localhost:8080/tasks/67/jobs/70) | Server đạt; chờ xác nhận UI | Chưa xác nhận | Xem danh sách bên dưới |
| 3 | Đặng Minh Quân | Giữ sổ ID | 7–11 | [Task 68 / Job 71](http://localhost:8080/tasks/68/jobs/71) | Server đạt; chờ xác nhận UI | Chưa xác nhận | Xem danh sách bên dưới |
| 4 | Nguyễn Tuấn Hưng | QC / báo cáo nhóm | 11–16 | [Task 69 / Job 72](http://localhost:8080/tasks/69/jobs/72) | Server đạt; chờ xác nhận UI | Chưa xác nhận | Xem danh sách bên dưới |
| 5 | Đặng Quốc Thái | Kiểm hướng / kích thước | 16–24 | [Task 70 / Job 73](http://localhost:8080/tasks/70/jobs/73) | Server đạt; chờ xác nhận UI | Chưa xác nhận | Xem danh sách bên dưới |

Các link `localhost` chỉ dùng trên máy đã tạo task. Mỗi thành viên mở đúng job của mình; không cùng chỉnh một job. Phương án dùng máy chung do nhóm lựa chọn, khác với hướng dẫn đề là mỗi người có CVAT local riêng.

Đã kiểm tra qua GitHub API: `44244432664` có quyền admin; `minhquandl13`, `ThaiCoder2003`, `Rin111124`, `hungnguyen67` có quyền write. Nhóm xác nhận ánh xạ tài khoản với từng thành viên ở bảng trên; không cần gửi lại lời mời cho các tài khoản này.

## 2. CP2: cả 5 người gán độc lập frame 0 và 12

Hai frame này dành cho **mọi thành viên**, dù nằm ngoài khúc Phase 1 của một số người.

1. Trong task P1 riêng, chuyển đến frame **0**.
2. Dựa vào camera và point cloud, tự xác định vật đủ điều kiện theo `GUIDELINE.md`: nhìn thấy trong camera, tối đa 40 m, ít nhất 10 điểm LiDAR.
3. Vẽ **Cuboid → Shape**, chọn lớp; chỉnh Top/Side/Front, đáy chạm đường, khối ôm thân và đúng hướng.
4. Điền `occlusion`, `truncated`, `uncertain` theo quan sát; **để trống `gid`**. Chưa Merge/Track ở bước này.
5. Bấm **Ctrl+S**, đếm số khối theo lớp và ghi bảng dưới.
6. Làm tương tự tại frame **12**. Mỗi người hoàn thành độc lập trước khi so với người khác.

### Kết quả độc lập — chỉ điền sau khi gán

`Chưa ghi` không có nghĩa là 0 vật. Tổng = Car + Van + Truck + Pedestrian + Cyclist.

| Frame | Người gán | Car | Van | Truck | Pedestrian | Cyclist | Tổng | Đã lưu / bằng chứng |
|---|---|---|---|---|---|---|---|---|
| 0 | Nguyễn Hải Đăng | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 0 | Cao Quang Linh | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 0 | Đặng Minh Quân | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 0 | Nguyễn Tuấn Hưng | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 0 | Đặng Quốc Thái | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 12 | Nguyễn Hải Đăng | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 12 | Cao Quang Linh | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 12 | Đặng Minh Quân | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 12 | Nguyễn Tuấn Hưng | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 12 | Đặng Quốc Thái | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |

## 3. So sánh và chốt với cả nhóm

- **Đăng:** điều phối mở kết quả cùng frame, bảo đảm đủ 5 người đã làm độc lập.
- **Linh:** so lớp và điều kiện gán, ghi các câu hỏi, kết luận và lý do thực tế vào `QUYET_DINH.md`.
- **Quân:** hỗ trợ đối chiếu cùng vật bằng vị trí/mô tả; chưa cấp `gid` ở CP2, `SO_ID.csv` để trống dữ liệu đến Phase 2.
- **Hưng:** ghi số bất đồng trước/sau để dùng trong báo cáo, theo dõi mục còn chưa thống nhất.
- **Thái:** đối chiếu độ khít, đáy, kích thước và hướng trên ba hình chiếu; chú ý sai khác kích thước quá 15% và hướng quá 15°.

Với mỗi chỗ khác nhau, nhóm xem lại camera và point cloud; theo guideline, nếu chưa có quy định thì biểu quyết và ghi quyết định. Số vật giống nhau chưa đủ: cần kiểm tra các thành viên đang gán đúng cùng những vật đó.

| Frame | Số bất đồng ban đầu | Số còn lại sau xử lý | Số lượng / lớp đã thống nhất | Dòng quyết định liên quan | Cả nhóm xác nhận |
|---|---|---|---|---|---|
| 0 | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |
| 12 | Chưa ghi | Chưa ghi | Chưa ghi | Chưa ghi | Chưa xác nhận |

### Điều kiện kết thúc CP2

- [ ] Đủ 10 kết quả gán độc lập (5 người × 2 frame).
- [ ] Đã so vật, lớp, kích thước và hướng ở cả hai frame.
- [ ] Cả nhóm đã thống nhất số lượng và lớp; các ca khó có kết luận và lý do trong `QUYET_DINH.md`.
- [ ] Mọi người hiểu và áp dụng các quy ước đã chốt trước khi làm khúc riêng.

Sau CP2, chuyển về khúc trong `TEAM.md`. Các khối hiệu chỉnh ngoài khúc có thể xóa cho gọn; nếu giữ thì công cụ ghép sẽ lọc theo khúc. Đừng xóa khối nằm trong khúc mình phụ trách. Các bản ở `goc/` được lưu khi xuất bài Phase 1 trước kiểm chéo, không tạo dữ liệu giả ở bước chuẩn bị này.
