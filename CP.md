# CP — Theo dõi tiến độ Day 26

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.


**Trạng thái cuối của lần rà** — Bộ nộp hiện tại nằm trong `nop_bai/p1/` và `nop_bai/p2/`. Phase 1 tái dựng có 232 Shape. Phase 2 có 23 Track với ID từ 1 đến 23. Hai lần ghép đều có 0 bất đồng tại frame gối. Job 98 trên máy CVAT dùng chung khớp bản P2 đã xuất. [Bàn giao hiện tại](BAN_GIAO_HIEN_TAI.md). Các kết quả 20 hoặc 21 Track phía dưới ghi lại các lần xử lý trước.


**Bản hiện tại sau kiểm tra mép khối:** 216 Shape, 20 Track, 0 bất đồng ghép. Đã loại thêm gid 21 của bản 21 ID tại frame 19 (gid ban đầu 23). Mép gần nhất cách xe 40,155 m. Còn 7 tâm vượt ngưỡng có phần khối trong vùng, 9 Track biến thiên kích thước và 8 lượt dưới 10 điểm. Bốn job cá nhân đầu vẫn là 88–91. Thái dùng [job 96](http://localhost:8080/tasks/93/jobs/96), nhóm dùng [P1 tái dựng job 95](http://localhost:8080/tasks/92/jobs/95) và [P2 job 97](http://localhost:8080/tasks/94/jobs/97). Các số liệu 217 Shape / 21 Track bên dưới thuộc lần kiểm trước.

Đổi `[ ]` thành `[x]` khi đã hoàn thành và kiểm tra được sản phẩm. Mốc phút tính từ lúc bắt đầu buổi lab, không phải giờ trong ngày.

## Hiện trạng khi đọc repo (12/12/2026)

- [x] Đã đọc tài liệu yêu cầu và tạo checklist này.
- Repo có backup đầu vào `cvat/d26_nhom_backup.zip`, hai script trong `tools/` và các mẫu báo cáo.
- `TEAM.md` có đủ 5 thành viên; bộ sổ có kết quả kỹ thuật. Đã soạn báo cáo nhóm và 5 hồ sơ cá nhân theo bằng chứng; còn chờ thành viên xác nhận nội dung thật.
- `nop_bai/p1/` có 5 bản cá nhân và bản ghép **tái dựng**; thiếu 5 bản gốc lịch sử. `nop_bai/p2/` có 5 bản cá nhân đã điền gid, bản ghép và 5 bản chụp nguyên trạng trước sửa gid trong `goc/`.
- Đã xác minh Docker hoạt động, CVAT 2.83.0 import thành công backup đề và repo là fork public đúng nguồn đề, có 5 tài khoản có quyền admin/write.
- CVAT dùng chung, tài khoản `linhcao`; task nguồn và task trước QC giữ nguyên. **Bản mới nhất:** P2 cá nhân task 85–89, P2 nhóm task 90, P1 tái dựng task 91. Sau loại 3 gid cũ chắc chắn ngoài 40 m: 217 Shape / 21 Track, 0 bất đồng ghép; còn 17 cảnh báo hình học và 8 cuboid-frame dưới 10 điểm. Xem `BAN_GIAO_HIEN_TAI.md`.

## Thông tin cần điền trước

| Mục | Giá trị |
|---|---|
| Tên nhóm / link fork public | HaiDang / https://github.com/44244432664/K5-L2-Day26-HaiDang-SequenceTrackingID |
| Số người (4, 5 hoặc 6) | 5 |
| Họ tên / MSSV của tôi | Cao Quang Linh / 2A202603050 |
| STT / vai trò / khúc frame của tôi | 2 / Giữ guideline và sổ quyết định / 3–7 |
| Giờ bắt đầu lab / hạn Coach công bố | Chưa điền |
| Đang làm đến bước | Đã đồng bộ 232 Shape và 24 Track vào nop_bai, kiểm tra khớp job 98 |
| Vướng mắc hiện tại | Thiếu 5 bản P1 gốc. Chờ xác nhận các ca QC, đóng góp và hướng xử lý của Coach |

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
- [x] Đếm điểm trong khối trên đủ 25 PCD, kiểm cận dưới khoảng cách; loại 15 cuboid-frame chắc chắn ngoài 40 m của gid cũ 19, 22, 24. Giữ snapshot và bảng đổi gid; bản mới 21 gid.
- [x] Ghép lại và import bản sau QC: 217 Shape / 21 Track, 0 bất đồng; task P2 85–90 và P1 tái dựng 91.
- [ ] Rà nốt 17 dòng trong `CANH_BAO_HINH_HOC.csv` và 8 cuboid-frame dưới 10 điểm trong `QC_POINTCLOUD.csv`; chưa đủ căn cứ sửa tự động.

## CP5 — Báo cáo và nộp (225–240 phút)

- [x] Trợ lý soạn `report/team/group_report.md` theo bằng chứng: số liệu trước/sau, 3 trường hợp kỹ thuật, giới hạn và nguồn gốc tái dựng.
- [x] Tạo 5 hồ sơ `report/team/<MSSV>_<HoTen>.md` với thông tin, phân công và sản phẩm kiểm chứng được; phân biệt hỗ trợ của trợ lý với công việc thành viên.
- [ ] Cả nhóm và từng cá nhân xác nhận báo cáo, bổ sung đóng góp/thảo luận/tự đánh giá thực tế; chưa nhận bản tổng hợp của trợ lý là trải nghiệm cá nhân.
- [ ] Kiểm tra đủ bộ sổ ở gốc và bản gốc cá nhân của cả hai phase.
- [x] Chạy lại tự kiểm Phase 1/2: mỗi phase còn **5 lỗi, 0 cảnh báo cấu trúc**, đều là 5 bản gốc lịch sử P1 thiếu. Nhật ký `KIEM_TRA_PHASE_1.txt`, `KIEM_TRA_PHASE_2.txt`.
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
| 12/12/2026 | QC và hồ sơ | Rà 25 PCD, loại 3 gid ngoài 40 m; còn 217 Shape/21 Track; soạn 6 báo cáo theo bằng chứng, import task 85–91 | Còn 17 cảnh báo hình học, 8 ca ít điểm, 5 bản gốc P1 thiếu; chờ xác nhận của nhóm; không commit/push/LMS |

## Tài liệu đối chiếu

- [Checkpoints gốc](CHECKPOINTS.md), [thao tác CVAT](HUONG_DAN.md), [chia việc](PHOI_HOP.md), [chuẩn gán](GUIDELINE.md).
- [Nộp bài](SUBMISSION.md), [thang điểm](RUBRIC.md), [quy định](RULES.md).
- Điểm: Phase 1 có 50 điểm, Phase 2 có 40 điểm, quy trình có 10 điểm (tổng 70 nhóm + 30 cá nhân).
- Theo `RULES.md`, thành viên tự gán nhãn, quyết định và viết nội dung báo cáo; checklist này chỉ hỗ trợ theo dõi thao tác và sản phẩm cần có.
