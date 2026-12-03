# Charter quản trị dữ liệu CaseCo · v0 · Nhóm 2A202603532-LuuThanhMy

> Charter này lớn dần qua 13 ngày. Ngày 4 bắt buộc mục "Lineage và chất lượng dữ liệu" (mốc trước buổi Ngày 5). Mục "Glossary & catalog" chép từ repo Ngày 3. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

- **Owner chương trình chất lượng dữ liệu (chức danh):** Giám đốc Tài chính — chịu trách nhiệm tổng thể về độ chính xác và hợp lệ của dữ liệu tài chính; phối hợp với Giám đốc Vận hành và Giám đốc Đối tác Tài xế cho các CDE thuộc phạm vi của họ.

- **CDE trọng yếu và số quy tắc của mỗi CDE:** `gia_cuoc_vnd` 3 (DQ-R01, R02, R07); `trang_thai` 2 (R03, R04); `tai_xe_id` 2 (R05, R06); `kenh` 1 (R11); `thanh_toan.so_tien` 1 (R12); `thanh_toan.don_vi` 1 (R13). Ngoài CDE: R08, R09, R10, R14. Chi tiết: `capstone/chat-luong/quy-tac-cde.md`

- **Mức sự cố 1/2/3 và SLA khoanh vùng:** mức 1 (4 giờ): DQ-R02, R09, R12, R13, R14; mức 2 (24 giờ): DQ-R01, R03, R04, R05, R06, R07, R08, R10; mức 3 (72 giờ): DQ-R11. Chi tiết: `capstone/chat-luong/sla.csv`

- **Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao:** chặn DQ-R02, R09, R12, R13, R14 vì làm sai tiền trên báo cáo; cách ly DQ-R03, R04, R05, R08, R11 vì chỉ vài dòng lỗi; cảnh báo DQ-R01, R06, R07, R10 vì pipeline vẫn chạy được và owner xử lý sau.

- **Lineage cột và thay đổi nguồn nguy hiểm nhất:** đổi đơn vị `so_tien` sang nghìn đồng, vì bước 3 không đọc `don_vi` và doanh thu sai mà pipeline vẫn chạy. Xem `capstone/chat-luong/lineage-cot.md`

- **Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị:** 14 ngày. Xem `capstone/chat-luong/hop-dong-chat-luong.md`

- **Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt):** Ví dụ DQ-R12 (`so_tien` lệch `gia_cuoc_vnd`): phòng ngừa (viết quy tắc SQL + chạy CI) ~1 giờ kỹ sư; sửa sau khi phát hiện trong staging ~10 giờ (truy vết, patch, re-run); để lọt vào báo cáo tài chính cuối tháng ~100 giờ (kiểm toán nội bộ, giải thích ban lãnh đạo, điều chỉnh sổ sách, nguy cơ ảnh hưởng quyết định đầu tư).

- **Kết quả do trợ lý AI nháp được duyệt thế nào:** (đề xuất) quy tắc và ngưỡng do AI nháp chỉ có hiệu lực sau khi owner của CDE duyệt qua pull request. Các ngưỡng hiện chưa được owner xác nhận.

- **Nhịp rà quy tắc và ngưỡng:** Hằng quý (mỗi 3 tháng) hoặc ngay khi có thay đổi schema nguồn; chạy lại toàn bộ DQ suite sau mỗi lần trích xuất dữ liệu định kỳ; alert tự động khi tỉ lệ vi phạm bất kỳ quy tắc nào tăng >2× so với tuần trước.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
