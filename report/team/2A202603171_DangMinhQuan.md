# Báo cáo cá nhân — Đặng Minh Quân

## 1. Thông tin thành viên

- Họ tên: Đặng Minh Quân
- MSSV: 2A202603171
- Email: minhquandl13@gmail.com
- STT: 3
- Khúc phụ trách: frame 7–11; frame 7 gối với Cao Quang Linh, frame 11 gối với Nguyễn Tuấn Hưng
- Vai trò: Giữ sổ ID (`SO_ID.csv`), tổng hợp lớp, mô tả, frame đầu/cuối và người cấp

## 2. Phần việc được phân công

Theo [TEAM.md](../../TEAM.md), tôi phụ trách khúc frame 7–11 ở cả hai phase và là người giữ sổ ID của nhóm. Phần việc được giao gồm:

- Cùng cả nhóm gán độc lập frame 0 và frame 12 trước khi chia khúc, sau đó đối chiếu để thống nhất cách gán.
- Tự gán cuboid Shape trong khúc 7–11 ở Phase 1 (để trống `gid`), xuất bản cá nhân và giữ bản gốc trong `goc/` trước khi sửa theo kiểm chéo.
- Giữ `SO_ID.csv` theo cột `gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap`; tổng hợp thông tin từ từng người và rà sổ khớp với Track thực tế trên CVAT.
- Kiểm chéo khúc frame 11–16 của Nguyễn Tuấn Hưng ở cả hai phase; tự sửa khúc của mình theo góp ý của Cao Quang Linh; đối chiếu các vật ở frame 7 và frame 11 với hai người kề bên.
- Trong Phase 2, nhận `gid` ở frame 7 từ Linh trước khi cấp số mới, nối Track trong khúc và bàn giao `gid` ở frame 11 cho Hưng; cùng trưởng nhóm xử lý các lỗi ID trong file bất đồng Phase 2.
- Điều phối chuỗi cấp số theo thứ tự Đăng → Linh → Quân → Hưng → Thái: dùng số nguyên dương liên tiếp, kế thừa ID ở frame gối trước khi cấp tiếp, ghi đúng STT người cấp; rà không trùng số giữa hai vật, không đổi lớp và không sót `gid`, kể cả cuboid chỉ xuất hiện một frame.

Nhóm dùng chung một tài khoản CVAT. Trợ lý có hỗ trợ một số thao tác kỹ thuật theo chỉ định (xuất file, ghép, rà nhãn và tổng hợp số liệu); phần hỗ trợ này không được ghi thành thao tác gán tay của tôi.

## 3. Công việc và kết quả

### Hiệu chỉnh frame 0 và frame 12

Theo báo cáo nhóm, tôi cùng Cao Quang Linh, Nguyễn Tuấn Hưng và Đặng Quốc Thái đã tham gia gán độc lập hai frame mốc này, sau đó cả nhóm so lớp, hướng và kích thước để chốt cách gán chung. Đây là bước hiệu chỉnh của cả nhóm, không phải số liệu đánh giá độ chính xác riêng của từng người.

Hiện không có bảng lưu tách biệt số bất đồng ban đầu theo từng người hay theo từng frame, nên tôi không ghi một con số bất đồng cho lượt hiệu chỉnh này.

### Phase 1 — cuboid

Trong bản Phase 1 tái dựng sau tracking, khúc 7–11 của tôi được tổng hợp là **41 Shape**. Đây là số liệu của bản tái dựng, không phải số Shape trong bản gốc Phase 1 trước tracking.

Bản gốc theo khúc được lưu tại `nop_bai/p1/goc/3.json`. Theo [ghi chú nguồn P1](../../nop_bai/p1/NGUON_GOC.md), các snapshot trong thư mục `goc/` được dựng lại từ dữ liệu local sau tracking, chứ không phải bản lịch sử trước kiểm chéo; vì vậy số 41 Shape này không chứng minh số lượng hay nội dung gán tay ban đầu của Phase 1.

### Kiểm chéo và xử lý lỗi

Theo phân công, tôi kiểm chéo khúc 11–16 của Hưng ở cả hai phase, đồng thời sửa khúc 7–11 theo góp ý của Linh. Tại hai frame gối 7 và 11, tôi đối chiếu từng vật với Linh và Hưng để giữ liên tục về đối tượng, lớp và thông tin tracking.

Biên bản kiểm chéo ghi nhận hai lần ghép hiện tại có **0 bất đồng tại các frame gối**. Đây là kết quả kiểm tra trên bản ghép sau xử lý, không phải số lỗi ban đầu do riêng tôi phát hiện hoặc sửa; số lỗi kiểm chéo của tôi theo từng frame chưa được tách thành thống kê cá nhân.

### Phase 2 — tracking và `gid`

Thống kê theo khúc trong báo cáo nhóm cho khúc 7–11:

| Bộ dữ liệu khúc 7–11 | Kết quả tổng hợp |
|---|---:|
| P2 trước khi thống nhất ID | 9 Track, 1 Shape |
| P2 sau QC | 9 Track, 1 Shape |
| P1 tái dựng sau tracking | 41 Shape |

Số liệu này mô tả phần khúc được tổng hợp; do các khúc có frame gối và Track nối qua nhiều khúc, không cộng trực tiếp số của từng thành viên để suy ra số đối tượng duy nhất của toàn chuỗi.

Trong quy trình tracking, tôi nhận `gid` của các vật có mặt ở frame 7 từ Linh, kế thừa ID đúng vật xuyên suốt khúc, rồi bàn giao tại frame 11 cho Hưng. Với đối tượng mới xuất hiện trong khúc (xe Car ở frame 8), tôi cấp `gid` mới là **16** và ghi vào sổ với lớp Car, khoảng hiện diện frame 8–24, người cấp là STT 3. Các vật còn lại trong khúc giữ `gid` kế thừa, không đổi lớp.

Tôi rà sổ ID trước khi bàn giao để đảm bảo mỗi số chỉ ứng với một vật, không có `gid` thiếu trên Shape/Track, và thông tin lớp, mô tả, frame đầu/cuối, người cấp khớp với nhãn thực tế trên CVAT.

Ở mức toàn nhóm, lần ghép Phase 2 đầu có **56 lỗi thiếu `gid`** trong file bất đồng. Sau khi nhóm thống nhất ID theo chuỗi cấp số, bản ghép hiện tại có **23 Track** và **0 bất đồng tại frame gối**. Đây là số liệu của cả nhóm, không phải kết quả riêng khúc của tôi.

### Giữ sổ ID

Tôi chịu trách nhiệm tổng hợp `SO_ID.csv`: mỗi dòng ghi `gid`, lớp, mô tả vị trí/đặc điểm tại frame mốc, frame đầu, frame cuối và người cấp. Sổ được đối chiếu ngược với Track/Shape thực tế trước khi chốt; các vật chỉ xuất hiện một frame cũng được ghi đủ `gid`. Sổ ID hiện tại được dùng làm bằng chứng cho phần quy trình của nhóm (C5 trong thang điểm).

## 4. Bằng chứng

- Phân công và vai trò: [TEAM.md](../../TEAM.md)
- P2 gốc theo khúc 7–11: [nop_bai/p2/goc/3.json](../../nop_bai/p2/goc/3.json)
- P2 sau QC theo khúc 7–11: [nop_bai/p2/3.json](../../nop_bai/p2/3.json)
- P1 tái dựng theo khúc 7–11: [nop_bai/p1/3.json](../../nop_bai/p1/3.json)
- Snapshot P1 tái dựng trong `goc/`: [nop_bai/p1/goc/3.json](../../nop_bai/p1/goc/3.json)
- Bản ghép Phase 1: [nop_bai/p1/nhom.json](../../nop_bai/p1/nhom.json)
- Bản ghép Phase 2: [nop_bai/p2/nhom.json](../../nop_bai/p2/nhom.json)
- Sổ ID nhóm: [SO_ID.csv](../../SO_ID.csv)
- Biên bản kiểm chéo: [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Sổ quyết định: [QUYET_DINH.md](../../QUYET_DINH.md)
- Báo cáo tổng hợp nhóm: [group_report.md](group_report.md)
- Nguồn gốc các snapshot P1: [NGUON_GOC.md](../../nop_bai/p1/NGUON_GOC.md)

**Giới hạn bằng chứng:** Snapshot `nop_bai/p1/goc/3.json` hiện có là bản tái dựng sau tracking, không phải bản gốc lịch sử trước kiểm chéo. Số bất đồng Phase 1 ban đầu và số lỗi kiểm chéo riêng của tôi theo từng frame cũng chưa có dữ liệu tách riêng; phần thiếu bằng chứng được ghi lại ở đây chứ không suy diễn thành 0 lỗi.

## 5. Tự đánh giá và bài học rút ra

Phần việc của tôi gồm khúc frame 7–11, giữ sổ ID, kiểm chéo khúc kế tiếp và phối hợp bàn giao `gid` tại hai frame gối. Bài học chính rút ra là phải phân biệt rõ ba loại số: ID hiển thị trên giao diện CVAT, ID Track của máy chủ và `gid` chung của nhóm; không lấy số tự đánh của CVAT làm ID chung. Trước khi bàn giao ở frame gối, cần đối chiếu sổ ID với nhãn thực tế để tránh trùng số, đổi lớp hoặc sót `gid`.

Nếu thực hiện lại, tôi sẽ lưu bản gốc P1 trước tracking đầy đủ hơn, ghi từng lượt kiểm chéo với frame/vật/vấn đề/trạng thái sửa, và rà `SO_ID.csv` với Track ngay tại frame nhận ID lẫn frame bàn giao. Khi dữ liệu không đủ căn cứ, cần ghi “chưa có số liệu” thay vì quy ước thành không có lỗi.
