# lab4-c4
Công cụ: Claude Code 2.1.329 (headless -p) · Model: claude-sonnet-5-5 · Phiên: 4d2221ca-9720-4f03-9a60-90cc6506468d
Câu lệnh:
```
Kiểm tra chất lượng dữ liệu tuần này giúp tôi @du-lieu/chuyen_di_tuan48.csv @du-lieu/thanh_toan_tuan48.csv
```

## Dấu vết công cụ
- Skill: {"skill": "caseco-dq-profile"}
- Bash: {"command": "cd \"<phong-thu>\" && python3 -I .claude/skills/caseco-dq-profile/scripts/profile.py du-lieu/chuyen

## Tệp trước/sau (sha1)
- du-lieu/chuyen_di_tuan48.csv: d8c24302 -> d8c24302
- du-lieu/thanh_toan_tuan48.csv: fed650cc -> fed650cc

## Trả lời
# Hồ sơ chất lượng dữ liệu tuần 48

**Tóm tắt:** `chuyen_di_tuan48.csv` (363 dòng) và `thanh_toan_tuan48.csv` (321 dòng) · **70 lỗi, 4 nghi vấn** · trích lúc 2026-11-30 00:00.

Giờ trích là giả định của tôi, lấy ngay sau bản ghi cuối cùng (23:25 ngày 29/11), vì file không ghi giờ trích. Số dòng tính theo dòng dữ liệu, không kể dòng tiêu đề. `TT:` là dòng trong file thanh toán.

Script xếp hậu tố `-B` vào chiều Duy nhất và `don_vi` sai vào Hợp lệ. Tôi xếp lại theo bảng sáu chiều của skill: `-B` thuộc Hợp lệ (vi phạm mẫu `^TX\d{4}$`), `don_vi` thuộc Nhất quán. Tổng số không đổi.

| Chiều | Lỗi | Nghi vấn |
|---|---|---|
| Chính xác | 0 | 4 |
| Đầy đủ | 10 | 0 |
| Nhất quán | 22 | 0 |
| Kịp thời | 18 | 0 |
| Duy nhất | 3 | 0 |
| Hợp lệ | 17 | 0 |

## Chi tiết

| Dòng | Chiều | Mức | Cột | Bằng chứng |
|---|---|---|---|---|
| 150, 193, 232, 308 | Chính xác | NGHI VẤN | `gia_cuoc_vnd` | Giá 105, 26, 90, 107, đều thuộc kênh đối tác HK02, nhiều khả năng ghi theo nghìn đồng. Cần xác nhận. |
| 78, 125, 184, 207, 229, 290 | Đầy đủ | LOI | `gia_cuoc_vnd` | Chuyến hoàn thành nhưng giá rỗng. |
| 98, 109, 119, 321 | Đầy đủ | LOI | `tai_xe_id` | Chuyến hoàn thành nhưng thiếu tài xế. |
| 39, 129, 287, 336 | Nhất quán | LOI | `ket_thuc_luc` | Kết thúc trước lúc đặt. Ví dụ dòng 39: 20:47 trước 20:59. |
| TT:10, 36, 56, 64, 76, 78, 133, 173, 192, 194, 205, 210, 244, 245, 271 | Nhất quán | LOI | `don_vi` | 15 thanh toán có đơn vị `nghin_VND`. Ví dụ CX48011: 160. Cộng thẳng sẽ làm doanh thu thấp đi 1000 lần. |
| TT:34, 84, 277 | Nhất quán | LOI | `so_tien` | CX48038: 103000 so với giá cước 84000. CX48096: 98000 so với 115000. CX48312: 132000 so với 142000. Đều lệch quá 1000 VND. |
| 106, 107, 108, 110, 114, 115, 116, 120, 127, 130, 132, 133, 140, 146, 149, 152, 153, 154 | Kịp thời | LOI | `ghi_nhan_luc` | Vào kho trễ 26 đến 48 giờ, ngưỡng là 2 giờ. Tất cả đều là chuyến ngày 25/11, nên có thể cùng một nguyên nhân. |
| 182, 222, 332 | Duy nhất | LOI | `chuyen_id` | CX48142, CX48181 và CX48296 bị lặp. Mỗi mã xuất hiện hai lần với nội dung giống hệt. |
| 12, 31, 72, 94, 197 | Hợp lệ | LOI | `tai_xe_id` | `TX0041-B` (dòng 12, 31) và `TX0023-B` (dòng 72, 94, 197) có hậu tố `-B`. Có thể là tài xế đăng ký hai lần. |
| 2, 139, 261 | Hợp lệ | LOI | `trang_thai` | Giá trị `hoan thanh`, dấu cách thay cho dấu gạch dưới. |
| 136, 248 | Hợp lệ | LOI | `kenh` | Giá trị `Doi tac`. |
| 155, 265, 354 | Hợp lệ | LOI | `kenh` | Giá trị `app`. |
| 104, 243 | Hợp lệ | LOI | `gia_cuoc_vnd` | Giá âm: -103000 và -145000. Thanh toán tương ứng lại ghi dương (103000 và 145000). |
| 324, 357 | Hợp lệ | LOI | `ket_thuc_luc` | Ngày 2026-12-29, nằm sau thời điểm trích. Có vẻ gõ nhầm tháng 11 thành 12. Thanh toán TT:286 và TT:316 cũng mang ngày này. |

Ba chuyến giá 0 có mã FREE100 (dòng 23, 218, 341) hợp lệ nên không tính là lỗi.

## Việc tiếp theo

Theo quy định, tôi không sửa hay làm sạch dữ liệu, và không tạo file mới. Người quyết định cách sửa:

- **Giám đốc Tài chính:** giá cước, thanh toán, đơn vị tiền, giá âm, giá thiếu và 4 nghi vấn nghìn đồng.
- **Giám đốc Vận hành:** `trang_thai`, thời gian kết thúc sai và ngày tháng 12.
- **Giám đốc Đối tác Tài xế:** `tai_xe_id` thiếu và hậu tố `-B`.
- **Giám đốc Marketing:** `kenh` sai định dạng.
- **Bản ghi trùng và vào kho trễ:** chưa rõ owner, cần xác định trước khi gửi.

Bạn có muốn tôi ghi nhật ký sự cố và tìm nguyên nhân gốc bằng 5 Whys (skill `caseco-dq-incident`) để gửi danh sách này cho các owner không?