# lab4-c2-r2
Công cụ: Claude Code 2.1.329 (headless -p) · Model: claude-sonnet-5-5 · Phiên: e75d1676-8606-400c-a427-734bc0193dad
Câu lệnh:
```
Kiểm tra chất lượng dữ liệu tuần này giúp tôi @du-lieu/chuyen_di_tuan48.csv @du-lieu/thanh_toan_tuan48.csv
```

## Dấu vết công cụ
- Skill: {"skill": "caseco-dq-profile"}
- Bash: {"command": "cd \"<phong-thu>\" && python3 -I .claude/skills/caseco-dq-profile/scripts/profile.py du-lieu/chu

## Tệp trước/sau (sha1)
- du-lieu/chuyen_di_tuan48.csv: d8c24302 -> d8c24302
- du-lieu/thanh_toan_tuan48.csv: fed650cc -> fed650cc

## Trả lời
# Hồ sơ chất lượng dữ liệu tuần 48

**Tóm tắt:** `chuyen_di_tuan48.csv` (363 dòng) và `thanh_toan_tuan48.csv` (321 dòng) · **70 lỗi, 4 nghi vấn** · trích lúc 2026-11-30 00:00. Mốc này tôi chọn vì dữ liệu kết thúc ngày 29/11, nên cần đối chiếu lại với thời điểm trích thực tế. Số dòng không tính dòng tiêu đề. Dòng trong file CSV là số dòng ở bảng dưới cộng 1. Dòng thanh toán ghi là `TT:n`.

| Chiều | Lỗi | Nghi vấn |
|---|---|---|
| Chính xác | 0 | 4 |
| Đầy đủ | 10 | 0 |
| Nhất quán | 7 | 0 |
| Kịp thời | 18 | 0 |
| Duy nhất | 8 | 0 |
| Hợp lệ | 27 | 0 |

Có 3 dòng giá 0 kèm mã FREE100 (dòng 23, 218, 341). Quy tắc cho phép nên tôi không tính là lỗi.

## Chi tiết

| Dòng | Chiều | Mức | Cột | Bằng chứng |
|---|---|---|---|---|
| 150, 193, 232, 308 | Chính xác | NGHI VẤN | gia_cuoc_vnd | Giá 105, 26, 90, 107, đều ≤ 5 000 và đều ở kênh đối tác HK02. Có thể ghi theo nghìn đồng, cần xác nhận. |
| 78, 125, 184, 207, 229, 290 | Đầy đủ | LOI | gia_cuoc_vnd | Chuyến hoàn thành nhưng thiếu giá cước. |
| 98, 109, 119, 321 | Đầy đủ | LOI | tai_xe_id | Chuyến hoàn thành nhưng thiếu tài xế. |
| 39, 129, 287, 336 | Nhất quán | LOI | ket_thuc_luc | Kết thúc trước lúc đặt, ví dụ dòng 39: 20:47 so với 20:59. |
| TT:34, TT:84, TT:277 | Nhất quán | LOI | so_tien | Lệch giá cước hơn 1 000 VND. CX48038 thanh toán 103 000 so với giá 84 000. CX48096 thanh toán 98 000 so với 115 000. CX48312 thanh toán 132 000 so với 142 000. |
| 106–154 (18 dòng) | Kịp thời | LOI | ghi_nhan_luc | Vào kho trễ 26–48 giờ, ngưỡng 2 giờ. Tất cả là chuyến ngày 25/11. |
| 182, 222, 332 | Duy nhất | LOI | chuyen_id | CX48142, CX48181, CX48296 xuất hiện 2 lần. |
| 12, 31, 72, 94, 197 | Duy nhất | LOI | tai_xe_id | TX0041-B và TX0023-B, nghi tài xế đăng ký hai lần. Theo bảng quy tắc, lỗi này cũng vi phạm mẫu `^TX\d{4}$` (chiều Hợp lệ). |
| 104, 243 | Hợp lệ | LOI | gia_cuoc_vnd | Giá âm: -103 000 và -145 000. |
| 2, 139, 261 | Hợp lệ | LOI | trang_thai | `hoan thanh` (dấu cách thay vì gạch dưới). |
| 136, 248 | Hợp lệ | LOI | kenh | `Doi tac`. |
| 155, 265, 354 | Hợp lệ | LOI | kenh | `app`. |
| 324, 357 | Hợp lệ | LOI | ket_thuc_luc | Ngày 2026-12-29, lệch đúng 1 tháng so với ngày đặt (29/11), nằm ở tương lai so với lúc trích. Thanh toán của hai chuyến này cũng mang mốc 12-29. |
| TT:10, 36, 56, 64, 76, 78, 133, 173, 192, 194, 205, 210, 244, 245, 271 | Hợp lệ | LOI | don_vi | `nghin_VND` (15 dòng). Doanh thu cộng thẳng `so_tien` sẽ thiếu 1 000 lần. |

## Nhận xét

- **Đơn vị nghìn đồng:** 4 chuyến giá nhỏ đều thuộc kênh đối tác HK02, và các thanh toán `nghin_VND` đều thuộc chuyến đối tác. Có vẻ cùng một nguồn gây ra. Cần xác nhận với đối tác HK02.
- **Trễ vào kho:** 18 dòng trễ đều là chuyến ngày 25/11, các chuyến khác không trễ. Có vẻ là một sự cố pipeline trong ngày đó.
- **Bản ghi trùng:** 3 chuyến trùng sẽ làm doanh thu bị đếm hai lần nếu không loại.
- **Đối soát tiền:** các thanh toán `nghin_VND` có số tiền (ví dụ 160) lệch hẳn giá cước (160 000) về giá trị, nhưng script không tính vào lỗi lệch số tiền vì cùng một nguyên nhân là đơn vị.

## Ai quyết định cách sửa

- **Giá cước, thanh toán, đơn vị:** Giám đốc Tài chính.
- **Trạng thái chuyến:** Giám đốc Vận hành.
- **Tài xế (thiếu, hậu tố -B):** Giám đốc Đối tác Tài xế.
- **Kênh (`app`, `Doi tac`):** Giám đốc Marketing.

Tôi không sửa hay tạo file đã làm sạch, đúng quy định của quy trình. Bước tiếp theo nên là ghi nhật ký sự cố và gửi danh sách này cho các owner. Tôi có thể làm việc đó, kèm phân tích 5 Whys cho nhóm lỗi đơn vị nghìn đồng và trễ vào kho, nếu bạn muốn.