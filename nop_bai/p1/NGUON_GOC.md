# Nguồn gốc Phase 1

Bản P2 hiện tại có 23 Track, 232 lượt cuboid. [Mở job 99](http://localhost:8080/tasks/96/jobs/99). Hai đoạn gid cũ 13 và 15 đã nối thành gid 13 (Pedestrian). Gid cũ 24 hiện mang số 15. Job 98 lưu bản trước sửa.


232 cuboid được tái dựng từ các Track và Shape sau tracking, theo khúc cá nhân.

## Bản P1 bổ sung trong `goc/`

Theo yêu cầu Nguyễn Hải Đăng ngày 12/12/2026, bộ P1 local được dùng làm phần Đăng cung cấp để làm thay các khúc của nhóm. Đã chép nguyên nội dung `1.json`–`5.json` vào `goc/1.json`–`goc/5.json`, không chỉnh nhãn, box hoặc thuộc tính. Số thứ tự biểu thị khúc phân công trong TEAM.md, không biểu thị năm lượt gán độc lập.

| File | Khúc frame | Số Shape |
|---|---|---:|
| `goc/1.json` | 0–3 | 41 |
| `goc/2.json` | 3–7 | 54 |
| `goc/3.json` | 7–11 | 41 |
| `goc/4.json` | 11–16 | 44 |
| `goc/5.json` | 16–24 | 85 |

Các khúc có frame gối, nên tổng Shape từng khúc không bằng 232 Shape của bản ghép đã loại trùng. Mỗi bản trong `goc/` khớp từng byte với file cùng số ở thư mục P1 tại thời điểm sao chép.

Đây là snapshot bổ sung của bộ P1 tái dựng sau tracking, không phải bản gốc lịch sử trước kiểm chéo hoặc trước tracking. Việc tạo file không khôi phục bằng chứng mốc Phase 1; nhóm cần Coach hướng dẫn cách tính phần bổ sung này.
