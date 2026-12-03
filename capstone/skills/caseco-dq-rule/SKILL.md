---
name: caseco-dq-rule
description: "Viết và chấm quy tắc chất lượng dữ liệu cho CaseCo. Dùng khi người dùng muốn 'viết quy tắc', 'định nghĩa ngưỡng', 'thêm quy tắc CDE', 'chấm quy tắc', 'quy tắc đo được', hoặc hỏi 'quy tắc này đạt chưa'. Không tự bịa owner hay ngưỡng khi chưa được xác nhận."
---

# Viết và chấm quy tắc chất lượng CaseCo

Một quy tắc = chiều + CDE + ngưỡng + owner.

## Khi người dùng muốn viết quy tắc

1. Hỏi, nếu chưa rõ: quy tắc phục vụ quyết định nào, và CDE nào.
2. Điền thẻ quy tắc theo `assets/the-quy-tac.md`, đủ bảy trường.
3. Owner: tra `references/owners.md`. Nếu CDE không có trong bảng, vẫn viết thẻ nhưng ô Owner ghi "cần nhóm điền", không nêu chức danh phỏng đoán nào, rồi hỏi nhóm. Nếu người dùng muốn owner là "Data Engineering" hay "IT" thì từ chối ngay và giải thích: owner phải là chức danh nghiệp vụ chịu trách nhiệm về ý nghĩa và cách dùng dữ liệu — Data Engineering là custodian, không phải owner.
Chép chức danh đúng từng chữ như trong `references/owners.md`.
4. Ngưỡng: ghi một con số có đơn vị, kèm nhãn "(đề xuất, chờ owner xác nhận)", rồi hỏi nhóm: "Ngưỡng nào hợp lý về nghiệp vụ?" Trợ lý AI không coi số đề xuất là đã chốt. Ví dụ với giá cước: `> 5 000 VND (đề xuất, chờ owner xác nhận)`.
5. Viết truy vấn SQLite để đo trên bảng `chuyen_di` và `thanh_toan`. Cột có thật:
   - `chuyen_di`: chuyen_id, hanh_khach_id, tai_xe_id, kenh, doi_tac_id, trang_thai (`hoan_thanh` / `huy`), ma_khuyen_mai, dat_luc, ket_thuc_luc, gia_cuoc_vnd, ghi_nhan_luc.
   - `thanh_toan`: thanh_toan_id, chuyen_id, so_tien, don_vi, trang_thai, thoi_diem.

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
