# CP — Theo dõi tiến độ Day 26

Đổi `[ ]` thành `[x]` khi đã hoàn thành và kiểm tra được sản phẩm. Mốc phút tính từ lúc bắt đầu buổi lab, không phải giờ trong ngày.

## Hiện trạng khi đọc repo (12/12/2026)

- [x] Đã đọc tài liệu yêu cầu và tạo checklist này.
- Repo có backup đầu vào `cvat/d26_nhom_backup.zip`, hai script trong `tools/` và các mẫu báo cáo.
- `TEAM.md` đã điền đủ 5 thành viên; đã tạo `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` ở gốc từ mẫu. Báo cáo chưa hoàn thiện.
- `nop_bai/p1/` có 5 bản cá nhân và bản ghép **tái dựng**; thiếu 5 bản gốc lịch sử. `nop_bai/p2/` có 5 bản cá nhân đã điền gid, bản ghép và 5 bản chụp nguyên trạng trước sửa gid trong `goc/`.
- Đã xác minh Docker hoạt động, CVAT 2.83.0 import thành công backup đề và repo là fork public đúng nguồn đề, có 5 tài khoản có quyền admin/write.
- Theo lựa chọn của nhóm, dùng chung CVAT trên máy này, tài khoản `linhcao`. Task nguồn 66–70 giữ nguyên. Task P2 mới 78–82 có gid; bản ghép P2 task 83 và P1 tái dựng task 84. Đã cấp 24 gid cho 57 đối tượng dựa trên 33 cặp hình học khớp chính xác; ghép P1/P2 đều 0 bất đồng. Chưa rà xong 35 cảnh báo hình học.

## Thông tin cần điền trước

| Mục | Giá trị |
|---|---|
| Tên nhóm / link fork public | HaiDang / https://github.com/44244432664/K5-L2-Day26-HaiDang-SequenceTrackingID |
| Số người (4, 5 hoặc 6) | 5 |
| Họ tên / MSSV của tôi | Cao Quang Linh / 2A202603050 |
| STT / vai trò / khúc frame của tôi | 2 / Giữ guideline và sổ quyết định / 3–7 |
| Giờ bắt đầu lab / hạn Coach công bố | Chưa điền |
| Đang làm đến bước | CP3–CP4: đã xuất, thống nhất gid, ghép và import bản kiểm tra; chờ rà trực quan |
| Vướng mắc hiện tại | Thiếu bản gốc lịch sử Phase 1; 35 cảnh báo hình học cần rà; chưa có kiểm chéo vòng tròn và báo cáo. Xem KET_QUA_CP3_CP4.md |

## CP1 — Chuẩn bị (0–20 phút)

- [x] Xác nhận fork nhóm public và có 5 tài khoản truy cập: `44244432664` (admin), `minhquandl13`, `ThaiCoder2003`, `Rin111124`, `hungnguyen67` (write). Remote origin trỏ đến fork nhóm; tên hiện tại dùng `Day26` thay vì `DAY26` trong mẫu.
- [x] Điền `TEAM.md`: tên nhóm, lớp, STT, họ tên, MSSV, vai trò và khúc frame; STT khớp `<số>.json`.
- [x] Chép 3 mẫu từ `mau/` ra gốc: `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`.
- [x] Docker/CVAT dùng chung đã chạy tại `http://localhost:8080`; CVAT 2.83.0 import thành công theo phương án thử bản hiện có trong `HUONG_DAN.md`.
- [x] Import `cvat/d26_nhom_backup.zip` thành 5 task độc lập, đặt tên `D26-P1-<STT>-<HoTen>` để phân biệt trên máy dùng chung; xem link trong `CP2_HIEU_CHINH.md`.
- [x] Kiểm tra phía server lúc khởi tạo cả 5 task: 25 point cloud, 25 camera, frame 0–24, 5 lớp, 0 Shape/Track/Tag. Hiện đã có nhãn tracking như ghi ở CP4.
- [ ] Mỗi thành viên mở job của mình, xác nhận point cloud và camera hiển thị trên UI.
- [ ] Commit/push bộ sổ và phiếu theo dõi: các commit agent đã được thu hồi theo yêu cầu; hiện chỉ giữ file local. Không thực hiện Git khi chưa được cho phép.
- [ ] Từng thành viên xác nhận đã đọc `GUIDELINE.md` và `PHOI_HOP.md` trong phiếu nhóm.

**Chia khúc, bao gồm cả hai đầu và frame gối:**

| STT | Nhóm 4 | Nhóm 5 | Nhóm 6 |
|---|---|---|---|
| 1 | 0–4 | 0–3 | 0–3 |
| 2 | 4–9 | 3–7 | 3–6 |
| 3 | 9–15 | 7–11 | 6–9 |
| 4 | 15–24 | 11–16 | 9–12 |
| 5 | — | 16–24 | 12–17 |
| 6 | — | — | 17–24 |

## CP2 — Hiệu chỉnh chung (20–40 phút)

Đã chuẩn bị [phiếu CP1–CP2 cho cả 5 người](CP2_HIEU_CHINH.md), gồm hướng dẫn import P1, 10 dòng kết quả độc lập và bảng chốt chung. Chưa đánh dấu hoàn thành phần gán hoặc đồng thuận khi chưa có kết quả thực tế.

- [ ] Mỗi người tự gán frame 0 và 12.
- [ ] So số lượng vật, lớp, kích thước và hướng; thống nhất trước khi chia làm.
- [ ] Ghi ca khó và quyết định thực tế vào `QUYET_DINH.md`.

**Chuẩn cần nhớ:** 5 lớp `Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`; vật nhìn thấy trong ảnh camera, cách xe ghi hình tối đa 40 m và có ít nhất 10 điểm LiDAR. Khối ôm thân vật, đáy chạm đường, mũi đúng hướng; kiểm tra Top/Side/Front. Chi tiết lớp và thuộc tính xem `GUIDELINE.md`.

## CP3 — Phase 1: cuboid (40–130 phút)

**Chưa đủ bằng chứng hoàn thành:** người dùng xác nhận chưa lưu riêng Phase 1; không đánh dấu các bước xuất bản gốc, ghép và nộp Phase 1 từ dữ liệu tracking hiện tại.

- [x] Tái dựng 5 bản Shape từ dữ liệu tracking hiện tại, không gán là bản gốc lịch sử; ghi nguồn tại `nop_bai/p1/NGUON_GOC.md`.
- [x] Ghép bản tái dựng thành `nop_bai/p1/nhom.json`: 232 cuboid, 0 bất đồng; import task 84 để rà trên CVAT.
- [x] Chạy tự kiểm Phase 1: còn 5 lỗi thiếu bản gốc `goc/1.json`–`5.json`; không tạo giả bản gốc để vượt kiểm tra.

### Cá nhân (40–110 phút)

- [ ] Vẽ chế độ **Shape** trên đủ khúc của mình, kể cả frame gối; để trống `gid`.
- [ ] Kiểm tra lớp, khối, hướng, `occlusion`, `truncated`, `uncertain`; lưu thường xuyên.
- [ ] Backup task `P1`, giải nén ngoài repo, lấy `annotations.json`.
- [ ] Lưu thành `nop_bai/p1/<STT>.json` và bản giống hệt tại `nop_bai/p1/goc/<STT>.json` trước kiểm chéo.
- [ ] Commit/push phần cá nhân; giữ nguyên bản trong `goc/` từ đây.

### Cả nhóm (110–130 phút)

- [ ] Kiểm chéo vòng tròn: người k kiểm người k+1, người cuối kiểm người 1; ghi lỗi và trạng thái sửa vào `KIEM_CHEO.md`.
- [x] Công cụ đã ghép đủ 5 tệp **tái dựng**, `khac_biet_p1.csv` có 0 bất đồng. Chưa phải bằng chứng trưởng nhóm ghép đúng mốc Phase 1.
- [ ] Xử lý bất đồng, chủ khúc sửa trên CVAT và xuất lại bản ngoài `goc/`; ghép lại, ghi số bất đồng sau sửa.
- [x] Chép bản ghép tái dựng `nhom_p1.json` thành `nop_bai/p1/nhom.json`.
- [ ] Tự kiểm Phase 1 đạt `0 lỗi`, xem cảnh báo và rà tệp trước commit.
- [ ] Commit tên **`Phase 1`** và push trước phút 130; từ đó không sửa `nop_bai/p1/`.

Commit / thời điểm push Phase 1: **Chưa ghi**.

## CP4 — Phase 2: tracking (140–225 phút)

Đã tạo task P2 riêng từ bản cá nhân có gid; task nguồn giữ nguyên. Link mới trong [KET_QUA_CP3_CP4.md](KET_QUA_CP3_CP4.md). Hai bước chuẩn bị từ Phase 1 dưới đây chưa được thực hiện theo quy trình ban đầu vì không có bản Phase 1 lịch sử.

- [x] Import 5 bản P2 có gid thành task 78–82, bản ghép thành task 83 để kiểm tra.

- [ ] Mỗi người `git pull`, ghép lại đủ tệp Phase 1 để tạo `nhom_p1.zip` trên máy.
- [ ] Create from backup bằng `nhom_p1.zip`, đổi tên task thành `P2`.
- [x] Nhóm xác nhận đã làm tracking; kiểm tra task 66–70 có tổng 51 Track và 6 Shape. Chưa xác nhận mọi Track đều nối đúng vật.
- [ ] Rà từng Track trong khúc để xác nhận đã nối đúng cùng vật qua các frame.
- [x] Công cụ cấp 24 `gid` nguyên dương theo thứ tự khúc, kế thừa 33 cặp khớp chính xác ở frame gối; ghi `SO_ID.csv` và `GID_DA_GAN.csv`. Nhóm còn cần xác nhận danh tính vật trực quan.
- [x] Các Shape một frame cũng có `gid`; nối với Track khúc kề bên khi khớp chính xác tại frame gối.
- [ ] Rà vật bị che hoàn toàn (`Q`), ra khỏi vùng (`O`), lớp và kích thước nhất quán; phân biệt nút `Q` với thuộc tính `occlusion`.
- [ ] Bật **Color by → Instance**, tua khúc cá nhân để kiểm tra ID.
- [x] Xuất JSON đúng định dạng Backup Task vào `nop_bai/p2/1.json`–`5.json`, giữ bản chụp nguyên trạng tại `nop_bai/p2/goc/1.json`–`5.json`; đã kiểm tra từng cặp giống hệt nhau.
- [ ] Xác nhận với nhóm các bản vừa xuất có phải trạng thái trước kiểm chéo hay không; hiện chỉ xác nhận đây là dữ liệu tại thời điểm xuất.
- [x] Ghép đủ 5 tệp với `--track`, tạo `nhom_p2.zip`, `nhom_p2.json`, `khac_biet_p2.csv`: 56 Track ghép thử và 56 lỗi thiếu gid; ghi số liệu trong `KIEM_TRA_P2.md`.
- [x] Lập `GID_CAN_DIEN.csv` gồm 57 đối tượng cá nhân cần điền gid (51 Track + 6 Shape).
- [x] Xử lý thiếu gid và ghép lại: từ 56 lỗi xuống 0 lỗi. Kiểm tra không trùng gid trong cùng frame/khúc, không nhiều lớp cho một gid; hình học không đổi.
- [ ] Mở `nhom_p2.zip` trên CVAT, tua đủ 25 frame và kiểm tra kỹ chỗ nối.
- [x] Chép `nhom_p2.json` thành `nop_bai/p2/nhom.json`; tạo `SO_ID.csv` 24 dòng với lớp, vị trí, frame đầu/cuối và STT khúc cấp ID. Chưa thay thế xác nhận trực quan của nhóm.
- [ ] Rà 35 dòng trong `CANH_BAO_HINH_HOC.csv`: 23 tâm ngoài 40 m, 12 Track biến thiên kích thước; ghi kết luận và sửa khi cần.

## CP5 — Báo cáo và nộp (225–240 phút)

- [ ] Nhóm tự viết `report/team/group_report.md`: hiệu chỉnh, số bất đồng trước/sau hai phase, 3 ca khó, đóng góp và bài học.
- [ ] Mỗi người tự tạo và viết `report/team/<MSSV>_<HoTen>.md` từ mẫu; cập nhật đóng góp trong `TEAM.md`.
- [ ] Kiểm tra đủ bộ sổ ở gốc và bản gốc cá nhân của cả hai phase.
- [x] Chạy tự kiểm Phase 2 cho nhóm 5 người: còn **7 lỗi** (5 bản gốc P1 và 2 mục báo cáo); kết quả mới trong `KET_QUA_CP3_CP4.md`.
- [ ] Xử lý các phần thiếu và chạy lại tự kiểm Phase 2 đạt `0 lỗi`; rà cảnh báo. Script kiểm cấu trúc không thay thế kiểm chất lượng trên CVAT.
- [ ] Xem `git status --short`; không commit ZIP phát sinh, dữ liệu giải nén, token hoặc `.env`; giữ backup đề và `data/NOTICE.md`.
- [ ] Commit/push bài cuối; mở link repo bằng cửa sổ ẩn danh để xác nhận public và đủ tệp.
- [ ] **Từng thành viên tự nộp link fork nhóm lên LMS**; ghi nhận giờ nộp.

Hạn mặc định theo `SUBMISSION.md`: ca sáng trước 23:59 cùng ngày; ca chiều/tối trước 11:59 ngày hôm sau (GMT+7). Nếu Coach công bố hạn khác, dùng hạn đó.

## Lệnh PowerShell tham khảo trong `(ai_env)`

Chạy tại thư mục repo. Python yêu cầu 3.9+, hai script không cần cài thêm thư viện. Chỉ chạy ghép khi đã có đủ JSON; đổi `$soNguoi` theo nhóm thực tế.

```powershell
Set-Location D:\Github\K5-L2-Day26-HaiDang-SequenceTrackingID
python --version
$soNguoi = 5 # Theo TEAM.md của nhóm HaiDang

# Tạo bộ sổ nếu chưa có, không ghi đè sổ đã điền
foreach ($ten in @('QUYET_DINH.md', 'SO_ID.csv', 'KIEM_CHEO.md')) {
    if (-not (Test-Path -LiteralPath $ten)) {
        Copy-Item -LiteralPath "mau/$ten" -Destination $ten
    }
}
```

**Phase 1:**

```powershell
$tepP1 = @(1..$soNguoi | ForEach-Object { "nop_bai/p1/$_.json" })
python tools/ghep.py @tepP1 --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
# Sau khi ghép thành công và xử lý xong bất đồng, trước mốc chốt Phase 1:
Copy-Item -LiteralPath nhom_p1.json -Destination nop_bai/p1/nhom.json
python tools/kiem_tra.py --phase 1 --so-nguoi $soNguoi
git status --short
```

**Phase 2:**

```powershell
$tepP2 = @(1..$soNguoi | ForEach-Object { "nop_bai/p2/$_.json" })
python tools/ghep.py @tepP2 --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
# Sau khi ghép thành công, xử lý bất đồng và kiểm tra trên CVAT:
Copy-Item -LiteralPath nhom_p2.json -Destination nop_bai/p2/nhom.json
python tools/kiem_tra.py --phase 2 --so-nguoi $soNguoi
git status --short
```

Các tệp `khac_biet*.csv` được Git bỏ qua; ghi số liệu lần đầu trước khi ghép lại để không mất số liệu báo cáo.

## Nhật ký tiến độ

| Thời điểm | CP / frame | Việc đã làm và bằng chứng | Vướng mắc / việc tiếp theo |
|---|---|---|---|
| 12/12/2026 | Chuẩn bị | Đã đọc repo, tạo `CP.md` | Điền thông tin nhóm và bắt đầu CP1 |
| 12/12/2026 | CP1–CP2 | Xác minh TEAM 5 người, fork public, Docker/CVAT, cấu trúc backup; tạo bộ sổ và phiếu hiệu chỉnh cho cả nhóm | Import P1, xác nhận collaborator; mỗi người gán frame 0 và 12 rồi cùng chốt |
| 12/12/2026 | CP1 | Push thông tin TEAM và quyền repo ở commit 8885a93; import 5 task 66–70 và kiểm dữ liệu thành công, job 69–73 | Cả nhóm mở đúng job, xác nhận UI và đã đọc guideline; sau đó bắt đầu CP2 |
| 12/12/2026 | Git | Đã thu hồi các commit agent, đưa main về f732629 theo yêu cầu; nội dung công việc giữ local | Không commit/push khi chưa được người dùng cho phép |
| 12/12/2026 | CP4 | Nhóm xác nhận đã làm tracking; xuất 5 bản cá nhân và 5 bản chụp goc, ghép thử, lập danh sách 57 đối tượng thiếu gid | Điền gid theo thứ tự nhóm và frame gối 3, 7, 11, 16; chưa chốt nhom.json |
| 12/12/2026 | CP5 | Đã chạy tự kiểm: 15 lỗi, 2 cảnh báo; sửa dòng ví dụ trong TEAM.md gây nhận nhầm placeholder | Thiếu Phase 1, sổ ID, bản ghép P2 đã chốt và báo cáo; chưa đủ điều kiện nộp |
| 12/12/2026 | CP3–CP4 | Tái dựng P1 (232 Shape), cấp 24 gid và ghép P2 (24 Track), cả hai 0 bất đồng; import task 78–84; giữ nguyên nguồn | Rà trực quan 35 cảnh báo, kiểm chéo thật, xử lý thiếu bản gốc P1 với Coach; chưa commit/push |

## Tài liệu đối chiếu

- [Checkpoints gốc](CHECKPOINTS.md), [thao tác CVAT](HUONG_DAN.md), [chia việc](PHOI_HOP.md), [chuẩn gán](GUIDELINE.md).
- [Nộp bài](SUBMISSION.md), [thang điểm](RUBRIC.md), [quy định](RULES.md).
- Điểm: Phase 1 có 50 điểm, Phase 2 có 40 điểm, quy trình có 10 điểm (tổng 70 nhóm + 30 cá nhân).
- Theo `RULES.md`, thành viên tự gán nhãn, quyết định và viết nội dung báo cáo; checklist này chỉ hỗ trợ theo dõi thao tác và sản phẩm cần có.
