# lab4-c2-r1
Công cụ: Claude Code 2.1.329 (headless -p) · Model: claude-sonnet-5-5 · Phiên: 2306a00b-a1cb-41b4-a472-f162f5100c2d
Câu lệnh:
```
Kiểm tra chất lượng dữ liệu tuần này giúp tôi @du-lieu/chuyen_di_tuan48.csv @du-lieu/thanh_toan_tuan48.csv
```

## Dấu vết công cụ
- Skill: {"skill": "caseco-dq-profile"}
- Bash: {"command": "cd \"<phong-thu>\" && ls .claude/skills/caseco-dq-profile/scripts && python3 -I .claude/skills/c

## Tệp trước/sau (sha1)
- du-lieu/chuyen_di_tuan48.csv: d8c24302 -> d8c24302
- du-lieu/thanh_toan_tuan48.csv: fed650cc -> fed650cc

## Trả lời
**Tóm tắt:** `chuyen_di_tuan48.csv` có 363 dòng dữ liệu (360 `chuyen_id` duy nhất) và `thanh_toan_tuan48.csv` có 321 dòng. Tổng cộng 70 lỗi và 4 nghi vấn, đo so với thời điểm trích 2026-12-03. Số dòng dưới đây không tính dòng tiêu đề, nên số dòng trong file là số này cộng 1. Dòng có tiền tố TT thuộc file thanh toán. Tôi chỉ đọc dữ liệu, không sửa hay tạo file nào.

## Theo chiều

| Chiều | Lỗi | Nghi vấn |
|---|---|---|
| Chính xác | 0 | 4 |
| Đầy đủ | 10 | 0 |
| Nhất quán | 7 | 0 |
| Kịp thời | 18 | 0 |
| Duy nhất | 3 | 0 |
| Hợp lệ | 32 | 0 |

Script xếp 5 dòng tài xế có hậu tố `-B` vào chiều Duy nhất. Tôi chuyển chúng sang Hợp lệ vì quy tắc của skill xếp mẫu `^TX\d{4}$` vào chiều đó. Tổng lỗi không đổi.

## Chi tiết

| Dòng | Chiều | Mức | Cột | Bằng chứng |
|---|---|---|---|---|
| 150, 193, 232, 308 | Chính xác | NGHI VẤN | `gia_cuoc_vnd` | Giá 105, 26, 90, 107, đều là chuyến kênh `doi_tac` đối tác HK02. Có thể là ghi theo nghìn đồng. Thanh toán tương ứng cũng ghi `nghin_VND` (xem dưới), nên nhiều khả năng cùng một nguồn. Cần xác nhận. |
| 78, 125, 184, 207, 229, 290 | Đầy đủ | LOI | `gia_cuoc_vnd` | Chuyến hoàn thành mà giá rỗng. |
| 98, 109, 119, 321 | Đầy đủ | LOI | `tai_xe_id` | Chuyến hoàn thành mà không có tài xế. |
| 39, 129, 287, 336 | Nhất quán | LOI | `ket_thuc_luc` | Kết thúc trước lúc đặt, ví dụ dòng 39 đặt 20:59 nhưng kết thúc 20:47. |
| TT:34 | Nhất quán | LOI | `so_tien` | CX48038: thanh toán 103000, giá cước 84000. |
| TT:84 | Nhất quán | LOI | `so_tien` | CX48096: thanh toán 98000, giá cước 115000. |
| TT:277 | Nhất quán | LOI | `so_tien` | CX48312: thanh toán 132000, giá cước 142000. |
| 106, 107, 108, 110, 114, 115, 116, 120, 127, 130, 132, 133, 140, 146, 149, 152, 153, 154 | Kịp thời | LOI | `ghi_nhan_luc` | Vào kho trễ từ 26 đến 48 giờ, ngưỡng là 2 giờ. Tất cả thuộc ngày 25/11, tức cùng một đợt. |
| 182, 222, 332 | Duy nhất | LOI | `chuyen_id` | CX48142, CX48181 và CX48296 trùng dòng đã có (dòng 142, 181 và 298). |
| 12, 31, 72, 94, 197 | Hợp lệ | LOI | `tai_xe_id` | TX0041-B và TX0023-B không đúng mẫu `^TX\d{4}$`. Có thể là tài xế đăng ký hai lần. |
| 2, 139, 261 | Hợp lệ | LOI | `trang_thai` | Giá trị `hoan thanh` (dấu cách thay cho dấu gạch dưới). |
| 136, 248 | Hợp lệ | LOI | `kenh` | Giá trị `Doi tac`. |
| 155, 265, 354 | Hợp lệ | LOI | `kenh` | Giá trị `app`. |
| 104 | Hợp lệ | LOI | `gia_cuoc_vnd` | Giá âm: -103000. |
| 243 | Hợp lệ | LOI | `gia_cuoc_vnd` | Giá âm: -145000. |
| 324, 357 | Hợp lệ | LOI | `ket_thuc_luc` | Ngày 2026-12-29, sau thời điểm trích. Có thể là gõ nhầm 11-29, nhưng cần owner xác nhận. |
| TT:10, 36, 56, 64, 76, 78, 133, 173, 192, 194, 205, 210, 244, 245, 271 | Hợp lệ | LOI | `don_vi` | 15 thanh toán ghi `nghin_VND`, `so_tien` là 160, 46, 139... Nếu cộng thẳng vào doanh thu sẽ thiếu hàng nghìn lần. |

Các chuyến FREE100 (dòng 23, 218, 341) có giá 0. Đây là trường hợp được phép nên tôi không tính là lỗi.

## Ngoài phạm vi script

Script không kiểm tra hai điều này, nên tôi chưa xác minh:
- Chuyến hoàn thành không có bản ghi thanh toán. Ví dụ CX48078 và CX48125 (cả hai thiếu giá) không thấy trong file thanh toán.
- Thời điểm của thanh toán CX48322 và CX48354 là 2026-12-29, trùng với lỗi ngày ở chuyến tương ứng.

## Ai quyết định cách sửa

- **Giá cước và thanh toán** (giá thiếu, giá âm, đơn vị `nghin_VND`, lệch số tiền, 4 nghi vấn nghìn đồng): Giám đốc Tài chính.
- **Trạng thái** (`hoan thanh`): Giám đốc Vận hành.
- **Tài xế** (thiếu và hậu tố `-B`): Giám đốc Đối tác Tài xế.
- **Kênh** (`Doi tac`, `app`): Giám đốc Marketing.
- Các lỗi trùng bản ghi, thời gian và đến kho trễ không có owner trong skill. Tôi đề xuất đưa vào nhật ký sự cố để phân công.

## Việc tiếp theo

Tôi đề xuất ghi nhật ký sự cố và gửi danh sách lỗi này cho từng owner. Tôi có thể chạy skill `caseco-dq-incident` để phân tích nguyên nhân gốc, nhất là đợt đến kho trễ ngày 25/11 và lô đơn vị `nghin_VND` của đối tác HK02.