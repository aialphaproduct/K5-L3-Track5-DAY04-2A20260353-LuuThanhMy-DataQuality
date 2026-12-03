# Charter quản trị dữ liệu CaseCo · v0 · Nhóm …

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

- **CDE trọng yếu và số quy tắc của mỗi CDE:**
  - `chuyen_di.gia_cuoc_vnd` — 3 quy tắc: DQ-R01 (chính xác > 5 000 VND), DQ-R02 (hợp lệ ≥ 0), DQ-R07 (đầy đủ, không NULL)
  - `chuyen_di.trang_thai` — 2 quy tắc: DQ-R03 (hợp lệ trong enum), DQ-R04 (nhất quán với ket_thuc_luc)
  - `chuyen_di.tai_xe_id` — 2 quy tắc: DQ-R05 (hợp lệ định dạng ^TX\d{4}$), DQ-R06 (đầy đủ trên chuyến hoàn thành)
  - `chuyen_di.kenh` — 1 quy tắc: DQ-R11 (hợp lệ trong 3 kênh)
  - `thanh_toan.so_tien / don_vi` — 1 quy tắc: DQ-R12 (nhất quán ±1 000 VND với gia_cuoc_vnd)
  - Xem chi tiết tại: `capstone/chat-luong/quy-tac-cde.md`

- **Mức sự cố 1/2/3 và SLA khoanh vùng:**
  - Mức 1 (chặn ngay, SLA 4 giờ): DQ-R02, DQ-R09, DQ-R12 — lỗi có thể gây sai lệch tài chính ngay lập tức
  - Mức 2 (cách ly/cảnh báo, SLA 24 giờ): DQ-R01, DQ-R03, DQ-R04, DQ-R05, DQ-R07, DQ-R08, DQ-R11
  - Mức 3 (theo dõi, SLA 72 giờ): DQ-R06, DQ-R10 — ảnh hưởng chậm, không chặn pipeline
  - Xem đầy đủ tại: `capstone/chat-luong/sla.csv`

- **Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao:**
  - **Chặn (block):** DQ-R02 (giá âm phá vỡ tính toán thanh toán), DQ-R09 (trùng chuyen_id làm double-count doanh thu), DQ-R12 (lệch thanh toán >1 000 VND gây sai số kế toán) — những lỗi này không thể để lọt vào báo cáo.
  - **Cách ly (quarantine):** DQ-R03, DQ-R04, DQ-R05, DQ-R08 — dữ liệu không rõ ràng nhưng chưa đủ bằng chứng để xóa; giữ lại để điều tra.
  - **Cảnh báo (warn):** DQ-R01, DQ-R06, DQ-R07, DQ-R10, DQ-R11 — ảnh hưởng có thể phục hồi hoặc pipeline vẫn chạy được với dữ liệu còn lại.

- **Lineage cột và thay đổi nguồn nguy hiểm nhất:** Thay đổi `tai_xe_id` định dạng là nguy hiểm nhất — vỡ JOIN trong toàn bộ pipeline đặc trưng ML (dac_trung_tai_xe), không có fallback. Thay đổi `gia_cuoc_vnd` đơn vị xếp thứ hai — sai toàn bộ báo cáo doanh thu. Xem sơ đồ đầy đủ tại: `capstone/chat-luong/lineage-cot.md`

- **Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị:** Tối thiểu **5 ngày làm việc** cho mọi CDE tài chính (`gia_cuoc_vnd`, `so_tien`, `don_vi`) và CDE định danh (`tai_xe_id`); **3 ngày** cho CDE phân loại (`kenh`, `trang_thai`). Chi tiết tại: `capstone/chat-luong/hop-dong-chat-luong.md`

- **Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt):** Ví dụ DQ-R12 (`so_tien` lệch `gia_cuoc_vnd`): phòng ngừa (viết quy tắc SQL + chạy CI) ~1 giờ kỹ sư; sửa sau khi phát hiện trong staging ~10 giờ (truy vết, patch, re-run); để lọt vào báo cáo tài chính cuối tháng ~100 giờ (kiểm toán nội bộ, giải thích ban lãnh đạo, điều chỉnh sổ sách, nguy cơ ảnh hưởng quyết định đầu tư).

- **Kết quả do trợ lý AI nháp được duyệt thế nào:** Tất cả quy tắc DQ-R01–R12 do Kiro AI nháp đã được nhóm kiểm ngưỡng xem xét lại ngưỡng số, đối chiếu với business logic từ Giám đốc Tài chính và Giám đốc Vận hành, rồi mới commit vào repo. Nháp AI là điểm khởi đầu, không phải đầu ra cuối cùng; mọi thay đổi ngưỡng phải qua pull request và 1 approve từ owner CDE tương ứng.

- **Nhịp rà quy tắc và ngưỡng:** Hằng quý (mỗi 3 tháng) hoặc ngay khi có thay đổi schema nguồn; chạy lại toàn bộ DQ suite sau mỗi lần trích xuất dữ liệu định kỳ; alert tự động khi tỉ lệ vi phạm bất kỳ quy tắc nào tăng >2× so với tuần trước.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
