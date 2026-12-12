# Báo cáo cá nhân - Nguyễn Tuấn Hưng-2A202603199

## 1. Thông tin thành viên

- Họ tên: Nguyễn Tuấn Hưng
- MSSV: 2A202603199
- Email: hungnn91296@gmail.com
- STT trong nhóm (khớp `<số>.json`): 4
- Khúc phụ trách (frame): 11-16, gồm frame gối 11 với Đặng Minh Quân và frame 16 với Đặng Quốc Thái
- Vai trò trong nhóm: QC, giữ `KIEM_CHEO.md`, kiêm tổng hợp `report/team/group_report.md`

## 2. Phần việc phụ trách

Chịu trách nhiệm rà khớp khúc frame 11-16 ở cả hai phase, đối chiếu vật ở hai frame gối, ghi nhận kết quả kiểm chéo và hỗ trợ tổng hợp báo cáo nhóm. Theo phân công, phần việc cụ thể gồm:

- Cùng cả nhóm thực hiện gán độc lập ở frame 0 và frame 12 để thống nhất cách gán trước khi chia khúc.
- Tự gán cuboid ở khúc 11-16 trong Phase 1, xuất `nop_bai/p1/4.json` và giữ bản gốc `nop_bai/p1/goc/4.json` trước kiểm chéo.
- Kiểm chéo khúc 16-24 của Đặng Quốc Thái ở cả hai phase; ghi người kiểm, chủ khúc, frame, vật, vấn đề và trạng thái sửa vào `KIEM_CHEO.md`.
- Tự sửa khúc frame 11-16 theo góp ý của Đặng Minh Quân; đối chiếu vật ở frame gối 11 và 16.
- Ở Phase 2, nhận `gid` tại frame 11 từ Đặng Minh Quân, nối Track trong khúc, ghi số mới vào `SO_ID.csv` và bàn giao `gid` tại frame 16 cho Đặng Quốc Thái.
- Rà thuộc tính `Occluded (Q)` cho vật bị che hoàn toàn và `Outside (O)` khi vật ra khỏi vùng gán.
- Xuất `nop_bai/p2/4.json`, giữ bản gốc `nop_bai/p2/goc/4.json`, lưu số liệu bất đồng trước/sau và tổng hợp hiệu chỉnh, ba ca khó, đóng góp, đề xuất guideline cho báo cáo nhóm.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Chưa có dữ liệu xác nhận bản thân đã tham gia lượt gán độc lập và thống nhất ở frame 0 và 12. Chưa ghi được số vật, lớp, hướng hoặc kích thước do hai lượt này tạo ra.
- **Phase 1 (cuboid):** Chưa có bằng chứng hoàn thành gán khúc 11-16. Các tệp `nop_bai/p1/goc/4.json` và `nop_bai/p1/4.json` chưa được tạo.
- **Kiểm chéo & sửa lỗi:** Chưa ghi lượt kiểm chéo cá nhân frame 16-24 hoặc góp ý sửa khúc 11-16 trong `KIEM_CHEO.md`. Nhật ký hiện tại ghi công việc của Nguyễn Hải Đăng ở QC task 53, không thay thế lượt kiểm chéo độc lập của từng thành viên.
- **Phase 2 (tracking & `gid`):** Chưa xác nhận nhận/bàn giao `gid` ở frame gối 11 và 16, nối Track frame 11-16 hoặc ghi dòng số ID trong `SO_ID.csv`. Các tệp `nop_bai/p2/goc/4.json` và `nop_bai/p2/4.json` chưa được tạo.
- **Tổng hợp QC:** Chưa có đủ số liệu thực tế để tổng hợp số dòng bất đồng trước/sau từ `khac_biet_p1.csv` và `khac_biet_p2.csv`, vì hai tệp và báo cáo phần nhập/chỉnh sửa theo khúc cá nhân chưa tồn tại.

## 4. Bằng chứng

- Phân công hiện hành: [TEAM.md](../../TEAM.md)
- Quy tắc tracking và thuộc tính: [GUIDELINE.md](../../GUIDELINE.md)
- Biên bản kiểm chéo dùng để ghi kết quả: [KIEM_CHEO.md](../../KIEM_CHEO.md)
- Sổ `gid` cần điền: [SO_ID.csv](../../SO_ID.csv)
- Sổ quyết định của nhóm: [QUYET_DINH.md](../../QUYET_DINH.md)
- Bản gốc cá nhân dự kiến:
  - `nop_bai/p1/goc/4.json`
  - `nop_bai/p2/goc/4.json`
- Bản sau kiểm chéo dự kiến:
  - `nop_bai/p1/4.json`
  - `nop_bai/p2/4.json`
- Báo cáo nhóm cần tổng hợp: [group_report.md](group_report.md)

Tại thời điểm lập báo cáo, thư mục `nop_bai/p1/` và `nop_bai/p2/` chỉ có `.gitkeep`; không có tệp `4.json`, `nhom.json`, `khac_biet_p1.csv`, `khac_biet_p2.csv` hoặc dòng phân công kiểm chéo cá nhân để chứng minh việc đã hoàn thành.

## 5. Tự đánh giá và bài học rút ra

Báo cáo này ghi đúng phạm vi phân công và trạng thái bằng chứng hiện tại; chưa khẳng định đã hoàn thành nội dung chưa được tạo hoặc chưa được xác nhận.

Việc hoàn thành cần tiếp tục theo thứ tự:

1. Tạo bản gốc Phase 1 cho khúc 11-16 và gán cuboid theo ba hình chiếu.
2. Hoàn thành kiểm chéo khúc 16-24, ghi lỗi/cách sửa và xác nhận chủ khúc đã sửa.
3. Tự sửa khúc 11-16 theo góp ý nhận được; đối chiếu frame 11 và 16 với hai thành viên kề bên.
4. Xuất Phase 2, nối Track và cấp/bàn giao `gid` theo chuỗi Đặng Minh Quân -> Nguyễn Tuấn Hưng -> Đặng Quốc Thái.
5. Ghi `gid` trong `SO_ID.csv`, ghi kết quả kiểm chéo trong `KIEM_CHEO.md`, lưu số liệu bất đồng và hoàn thiện báo cáo nhóm.
