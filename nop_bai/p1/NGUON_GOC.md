# Nguồn gốc Phase 1 tái dựng

Các tệp `1.json`–`5.json` và `nhom.json` trong thư mục này được tái dựng **sau khi nhóm đã làm tracking**, từ bản chụp `nop_bai/p2/goc/1.json`–`5.json`. Người dùng xác nhận không lưu riêng Phase 1.

Quy trình: công cụ `tools/chot_du_lieu.py` khai triển Track thành cuboid Shape theo từng frame, dùng nội suy của `tools/ghep.py`, giữ lớp và hình học, lọc đúng khúc của 5 người và bỏ gid. Số Shape cá nhân: 41, 54, 41, 44, 85; bản ghép có 232 Shape sau khi loại phần gối trùng.

Đây **không phải** bản gốc trước tracking/kiểm chéo và không chứng minh đã push đúng mốc Phase 1. Không tạo `goc/1.json`–`5.json` vì không có bản gốc lịch sử đó. Cần trao đổi với Coach về cách xử lý phần thiếu; không đánh dấu CP3 hoàn thành toàn bộ chỉ vì bản tái dựng ghép được.
