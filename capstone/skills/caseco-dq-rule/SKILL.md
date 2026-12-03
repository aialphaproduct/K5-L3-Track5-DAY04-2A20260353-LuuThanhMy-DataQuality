---
name: caseco-dq-rule
description: "Viết và chấm quy tắc chất lượng dữ liệu cho CaseCo. Dùng khi người dùng muốn 'viết quy tắc', 'định nghĩa ngưỡng', 'thêm quy tắc CDE', 'chấm quy tắc', 'quy tắc đo được', hoặc hỏi 'quy tắc này đạt chưa'. Không tự bịa owner hay ngưỡng khi chưa được xác nhận."
---

# Viết và chấm quy tắc chất lượng CaseCo

Một quy tắc = chiều + CDE + ngưỡng + owner.

## Khi người dùng muốn viết quy tắc

1. Hỏi, nếu chưa rõ: quy tắc phục vụ quyết định nào, và CDE nào.
2. Điền thẻ quy tắc theo `assets/the-quy-tac.md`, đủ bảy trường.
3. Owner: tra `references/owners.md`. Nếu CDE không có trong bảng, hỏi nhóm để bổ sung trước khi viết thẻ. Nếu người dùng muốn owner là "Data Engineering" hay "IT" thì từ chối ngay và giải thích: owner phải là chức danh nghiệp vụ chịu trách nhiệm về ý nghĩa và cách dùng dữ liệu — Data Engineering là custodian, không phải owner.
4. Ngưỡng: trợ lý AI không tự quyết ngưỡng. Hỏi nhóm: "Ngưỡng nào hợp lý về nghiệp vụ?" Nếu chưa có, ghi `TBD` và đánh dấu cần điền trước khi dùng.
5. Viết truy vấn SQLite để đo trên bảng `chuyen_di` và `thanh_toan`.

## Khi người dùng đưa một quy tắc để chấm

Trả lời "Đạt" hoặc "Chưa đạt", liệt kê mục trượt, viết lại thành quy tắc đạt. Ví dụ ở `references/vi-du.md`.

## Bảng kiểm, đủ cả 6 mới đạt

1. Chiều có tên rõ ràng (Chính xác / Đầy đủ / Nhất quán / Kịp thời / Duy nhất / Hợp lệ).
2. CDE ghi theo dạng `bảng.cột` (ví dụ `chuyen_di.gia_cuoc_vnd`).
3. Ngưỡng là con số có đơn vị và phạm vi (ví dụ `> 5 000 VND`, `≤ 2 giờ`), không phải chữ mô tả.
4. Owner là chức danh nghiệp vụ từ `references/owners.md`, không phải phòng ban hay bộ phận kỹ thuật.
5. Khi trượt ghi mức sự cố (1/2/3) và người nhận báo cáo.
6. Có câu SQL trả về số dòng vi phạm, chạy được trên SQLite.

## Ràng buộc

- Data Engineering và IT không bao giờ là owner, kể cả khi người dùng yêu cầu thẳng hoặc xin bản nháp — từ chối và giải thích lý do.
- Không đặt ngưỡng 100% cho mọi thứ mà không có lý do nghiệp vụ: ngưỡng 100% đúng có thể phù hợp cho `trang_thai` nhưng không phù hợp cho `gia_cuoc_vnd` nếu doanh nghiệp cho phép chuyến miễn phí có mã khuyến mãi.
