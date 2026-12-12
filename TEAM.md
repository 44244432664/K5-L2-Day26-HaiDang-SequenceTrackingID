# Team

## Thông tin nhóm

- Tên nhóm: HaiDang (theo tên repo hiện tại)
- Lớp / Level: K5 / L2 (theo tên repo hiện tại)
- Repo nhóm: `K5-L2-Day26-HaiDang-SequenceTrackingID`

## Thành viên

Số thứ tự (`STT`) trong bảng này phải khớp với tên tệp cá nhân `1.json`, `2.json`... và khúc frame theo [PHOI_HOP.md](PHOI_HOP.md).

| STT | Họ tên           | MSSV        | Email                 | Khúc (frame) | Vai trò                    |
| --: | ---------------- | ----------- | --------------------- | ------------ | -------------------------- |
|   1 | Nguyễn Hải Đăng  | 2A202603190 | haidang453@gmail.com  | 0–3          | Trưởng nhóm                |
|   2 | Cao Quang Linh   | 2A202603050 | Chưa cung cấp         | 3–7          | Giữ guideline              |
|   3 | Đặng Minh Quân   | 2A202603171 | Chưa cung cấp         | 7–11         | Giữ sổ ID                  |
|   4 | Nguyễn Tuấn Hưng | 2A202603199 | hungnn91296@gmail.com | 11–16        | QC, kiêm viết báo cáo nhóm |
|   5 | Đặng Quốc Thái   | 2A202603166 | Chưa cung cấp         | 16–24        | Kiểm hướng và kích thước   |

_(Nếu nhóm 5 hoặc 6 người, thêm dòng 5, 6 và cập nhật cột `Khúc (frame)` đúng theo bảng chia khúc trong `PHOI_HOP.md`.)_

## Cá nhân

Mỗi thành viên đồng thời tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/<MSSV>_<HoTen>.md
```

Ví dụ: `report/team/20241234_NguyenVanAn.md`.

### Nguyễn Hải Đăng-2A202603190

- **STT & khúc phụ trách:** 1; frame 0–3 (gồm frame gối 3 với Cao Quang Linh); tên tệp cá nhân `1.json` ở cả hai phase.
- **Vai trò & phần việc cụ thể:** Trưởng nhóm; quản lý repo chung, mời thành viên, chuẩn bị bộ sổ từ `mau/` và điều phối các mốc lab. Cùng cả nhóm gán độc lập frame 0 và 12, thống nhất trước khi chia việc. Tự gán cuboid Shape trong khúc ở Phase 1 (để trống `gid`), xuất `nop_bai/p1/1.json` và chép nguyên bản vào `nop_bai/p1/goc/1.json` trước kiểm chéo. Kiểm chéo khúc 3–7 của Cao Quang Linh ở cả hai phase; tự sửa khúc của mình theo góp ý của Đặng Quốc Thái. Phase 2 tự nối Track trong khúc, cấp `gid` đầu tiên và bàn giao các vật ở frame 3 cho Linh; ghi mọi số mới vào `SO_ID.csv`, phối hợp Quân quản lý sổ. Xuất `nop_bai/p2/1.json` và bản gốc vào `nop_bai/p2/goc/1.json` trước sửa. Ghép đủ `1.json`–`5.json` bằng `tools/ghep.py` (Phase 2 thêm `--track`), phân xử lý từng dòng bất đồng, tạo `nop_bai/p1/nhom.json` và `nop_bai/p2/nhom.json`; mở bản ghép Phase 2 tua đủ 25 frame, chú ý frame 3, 7, 11, 16. Chạy `python tools/kiem_tra.py --phase 1 --so-nguoi 5`, điều phối commit/push `Phase 1` trước phút 130 và giữ nguyên `nop_bai/p1/` sau mốc này; cuối buổi chạy `python tools/kiem_tra.py --phase 2 --so-nguoi 5`, kiểm tra tệp đưa lên Git, rà báo cáo nhóm cùng Hưng và điều phối push cuối. Tự viết báo cáo cá nhân bằng MSSV thật và tự nộp link repo trên LMS.
- **Bằng chứng:** Các tệp cần tạo tại gốc repo: `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`, bản sau kiểm chéo `nop_bai/p1/1.json`, `nop_bai/p2/1.json`, hai bản `nhom.json`, các dòng do mình ghi trong `SO_ID.csv` / `KIEM_CHEO.md`, kết quả tự kiểm, lịch sử commit/push và báo cáo `report/team/2A202603190_NguyenHaiDang.md`; chưa xác nhận hoàn thành.

### Cao Quang Linh-2A202603050

- **STT & khúc phụ trách:** 2; frame 3–7 (gối frame 3 với Nguyễn Hải Đăng, frame 7 với Đặng Minh Quân); tên tệp cá nhân `2.json` ở cả hai phase.
- **Vai trò & phần việc cụ thể:** Giữ guideline và `QUYET_DINH.md`; điều phối so kết quả gán độc lập frame 0 và 12, ghi ca khó, frame/vật, ý kiến, cách chốt và lý do sau khi cả nhóm đối chiếu camera và point cloud. Nhắc thống nhất 5 lớp, điều kiện nhìn thấy trong ảnh, phạm vi 40 m và ít nhất 10 điểm LiDAR; guideline chưa quy định thì cùng nhóm biểu quyết rồi ghi quyết định. Tự gán cuboid Shape trong khúc ở Phase 1 (để trống `gid`), xuất `nop_bai/p1/2.json` và giữ bản gốc `nop_bai/p1/goc/2.json` trước kiểm chéo. Kiểm chéo khúc 7–11 của Đặng Minh Quân ở cả hai phase; tự sửa khúc của mình theo góp ý của Đăng, đồng thời đối chiếu frame 3 với Đăng và frame 7 với Quân. Phase 2 nhận `gid` tại frame 3 từ Đăng trước khi cấp số mới, ghi số mới vào `SO_ID.csv`, nối Track đúng vật và bàn giao `gid` tại frame 7 cho Quân; vật chỉ có một frame vẫn điền `gid`. Xuất `nop_bai/p2/2.json`, giữ nguyên bản `nop_bai/p2/goc/2.json` trước sửa; xử lý bất đồng thuộc khúc mình và bổ sung quyết định khi cần. Tự viết báo cáo cá nhân bằng MSSV thật và tự nộp link repo trên LMS.
- **Bằng chứng:** Các tệp cần tạo tại gốc repo: `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`, bản sau kiểm chéo `nop_bai/p1/2.json`, `nop_bai/p2/2.json`, các dòng đã ghi trong `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv` và báo cáo `report/team/2A202603050_CaoQuangLinh.md`; chưa xác nhận hoàn thành.

### Đặng Minh Quân-2A202603171

- **STT & khúc phụ trách:** 3; frame 7–11 (gối frame 7 với Cao Quang Linh, frame 11 với Nguyễn Tuấn Hưng); tên tệp cá nhân `3.json` ở cả hai phase.
- **Vai trò & phần việc cụ thể:** Giữ `SO_ID.csv`; thống nhất sổ gồm `gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap`, tổng hợp thông tin từ từng người và rà sổ khớp Track thực tế. Cùng cả nhóm gán độc lập frame 0 và 12. Tự gán cuboid Shape trong khúc ở Phase 1 (để trống `gid`), xuất `nop_bai/p1/3.json` và giữ bản gốc `nop_bai/p1/goc/3.json` trước kiểm chéo. Kiểm chéo khúc 11–16 của Nguyễn Tuấn Hưng ở cả hai phase; tự sửa khúc của mình theo góp ý của Linh, đối chiếu các vật ở frame 7 và 11 với hai người kề bên. Phase 2 nhận `gid` tại frame 7 từ Linh trước khi cấp số mới, nối Track trong khúc và bàn giao `gid` tại frame 11 cho Hưng. Điều phối chuỗi cấp số Đăng → Linh → Quân → Hưng → Thái: dùng số nguyên dương liên tiếp, kế thừa ID ở frame gối trước khi cấp tiếp, ghi người cấp đúng STT; kiểm không trùng số cho hai vật, không đổi lớp và không thiếu `gid`, kể cả cuboid một frame. Xuất `nop_bai/p2/3.json`, giữ bản gốc `nop_bai/p2/goc/3.json` trước sửa và cùng Đăng xử lý lỗi ID trong `khac_biet_p2.csv`. Tự viết báo cáo cá nhân bằng MSSV thật và tự nộp link repo trên LMS.
- **Bằng chứng:** Các tệp cần tạo tại gốc repo: `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`, bản sau kiểm chéo `nop_bai/p1/3.json`, `nop_bai/p2/3.json`, sổ `SO_ID.csv`, các dòng đã ghi trong `KIEM_CHEO.md` / `QUYET_DINH.md` và báo cáo `report/team/2A202603171_DangMinhQuan.md`; chưa xác nhận hoàn thành.

### Nguyễn Tuấn Hưng-2A202603199

- **STT & khúc phụ trách:** 4; frame 11–16 (gối frame 11 với Đặng Minh Quân, frame 16 với Đặng Quốc Thái); tên tệp cá nhân `4.json` ở cả hai phase.
- **Vai trò & phần việc cụ thể:** QC, giữ `KIEM_CHEO.md` và kiêm tổng hợp `report/team/group_report.md` để nhóm 5 người có đủ đầu việc. Cùng cả nhóm gán độc lập frame 0 và 12. Tự gán cuboid Shape trong khúc ở Phase 1 (để trống `gid`), xuất `nop_bai/p1/4.json` và giữ bản gốc `nop_bai/p1/goc/4.json` trước kiểm chéo. Điều phối vòng kiểm chéo Đăng → Linh → Quân → Hưng → Thái → Đăng; bản thân kiểm khúc 16–24 của Thái ở cả hai phase, ghi phase, người kiểm/chủ khúc, frame, vật, lỗi và trạng thái sửa; chủ khúc tự sửa, người kiểm xác nhận lại. Tự sửa khúc của mình theo góp ý của Quân và đối chiếu frame gối 11, 16. Phase 2 nhận `gid` tại frame 11 từ Quân trước khi cấp số mới, nối Track trong khúc, ghi số mới vào `SO_ID.csv` và bàn giao `gid` tại frame 16 cho Thái; rà đúng cách dùng `Occluded (Q)` khi khuất hoàn toàn và `Outside (O)` khi ra khỏi vùng. Xuất `nop_bai/p2/4.json`, giữ bản gốc `nop_bai/p2/goc/4.json` trước sửa. Lưu số dòng bất đồng lần ghép đầu và sau xử lý của từng phase; dựa trên số liệu thực tế và bộ sổ để tổng hợp hiệu chỉnh, bất đồng trước/sau, ba ca khó, đóng góp và đề xuất guideline trong báo cáo nhóm; nhờ các thành viên xác nhận phần của mình. Tự viết báo cáo cá nhân bằng MSSV thật và tự nộp link repo trên LMS.
- **Bằng chứng:** Các tệp cần tạo tại gốc repo: `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`, bản sau kiểm chéo `nop_bai/p1/4.json`, `nop_bai/p2/4.json`, các dòng trong `KIEM_CHEO.md` / `SO_ID.csv` / `QUYET_DINH.md`, số liệu từ `khac_biet_p1.csv` / `khac_biet_p2.csv`, báo cáo nhóm `report/team/group_report.md` và báo cáo cá nhân `report/team/2A202603199_NguyenTuanHung.md`; chưa xác nhận hoàn thành.

### Đặng Quốc Thái-2A202603166

- **STT & khúc phụ trách:** 5; frame 16–24 (gối frame 16 với Nguyễn Tuấn Hưng); tên tệp cá nhân `5.json` ở cả hai phase.
- **Vai trò & phần việc cụ thể:** Kiểm hướng và kích thước; cùng cả nhóm gán độc lập frame 0 và 12. Tự gán cuboid Shape trong khúc ở Phase 1 (để trống `gid`), xuất `nop_bai/p1/5.json` và giữ bản gốc `nop_bai/p1/goc/5.json` trước kiểm chéo. Kiểm chéo khúc 0–3 của Nguyễn Hải Đăng ở cả hai phase; tự sửa khúc của mình theo góp ý của Hưng và đối chiếu frame 16 với Hưng. Rà chuyên sâu hình học ở các frame gối 3, 7, 11, 16 và các dòng trong `khac_biet_p1.csv` / `khac_biet_p2.csv`: khối ôm sát thân, đáy chạm mặt đường, không co theo phần nhìn thấy, phát hiện lệch kích thước quá 15% hoặc hướng quá 15°; báo chủ khúc tự sửa và phối hợp Hưng ghi trạng thái vào `KIEM_CHEO.md`. Phase 2 nhận `gid` tại frame 16 từ Hưng trước khi cấp số mới, ghi số mới vào `SO_ID.csv`, nối Track đến frame 24; rà kích thước ổn định qua các frame, người đi bộ chỉ cho phép lệch dài/rộng theo bước chân tối đa 0,2 m. Xuất `nop_bai/p2/5.json`, giữ bản gốc `nop_bai/p2/goc/5.json` trước sửa; cùng Đăng rà hướng/kích thước trên bản ghép và cung cấp ca khó, kết quả sửa thực tế cho báo cáo nhóm. Tự viết báo cáo cá nhân bằng MSSV thật và tự nộp link repo trên LMS.
- **Bằng chứng:** Các tệp cần tạo tại gốc repo: `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`, bản sau kiểm chéo `nop_bai/p1/5.json`, `nop_bai/p2/5.json`, các dòng đã ghi trong `KIEM_CHEO.md` / `QUYET_DINH.md` / `SO_ID.csv`, các lỗi hướng/kích thước được xử lý trong hai tệp bất đồng và báo cáo `report/team/2A202603166_DangQuocThai.md`; chưa xác nhận hoàn thành.
