# Mức trưởng thành governance của CaseCo · Nhóm …

> Chép điểm nhóm đã chấm ở Ngày 2 rồi cập nhật dòng **Chất lượng dữ liệu** theo [handout 10](../../docs/handouts/10-lineage-va-quy-tac-sql.md). Điểm 1–5. Mọi điểm từ 2 trở lên phải có bằng chứng là **đường dẫn tới một file trong repo** ("cho tôi xem"). Ngày 4 kiểm bằng chứng của dòng Chất lượng dữ liệu trong repo này (mốc --ngay-5); các dòng khác ghi đường dẫn ở repo Ngày 2 hoặc Ngày 3.

| Chiều | Điểm (1–5) | Bằng chứng (đường dẫn file) | Bước tiếp theo |
|---|---|---|---|
| Vai trò | … | … | … |
| Cơ quan và quyết định | … | … | … |
| Chính sách và tiêu chuẩn | … | … | … |
| Metadata và glossary | … | … | … |
| Chất lượng dữ liệu | 3 | `capstone/chat-luong/quy-tac-cde.md` (6 quy tắc DQ-R01–R06 có ngưỡng số); `capstone/chat-luong/dq_rules.sql` (12 câu SQL kiểm tra); `capstone/chat-luong/sla.csv` (SLA mức 1/2/3 cho 12 quy tắc); `capstone/chat-luong/hop-dong-chat-luong.md` (hợp đồng 5 CDE với bên nhận DS/ML); `capstone/chat-luong/lineage-cot.md` (14 cạnh lineage, phân tích tác động, train-serve skew) | Nâng lên 4: tích hợp CI tự động chạy `dq_rules.sql` sau mỗi lần trích xuất và gắn kết quả vào pull request |
| Bảo vệ dữ liệu cá nhân | … | … | … |

Chiều nhóm muốn nâng trước khi hết khóa, và vì sao: …
