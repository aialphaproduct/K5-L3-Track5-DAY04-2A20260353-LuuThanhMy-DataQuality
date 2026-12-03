---
name: caseco-dq-profile
description: "Lập hồ sơ chất lượng dữ liệu CaseCo: kiểm tra từng dòng theo sáu chiều, chỉ ra lỗi và nghi vấn kèm bằng chứng. Dùng khi người dùng hỏi 'kiểm tra dữ liệu', 'có lỗi gì', 'data quality', 'hồ sơ chất lượng', hoặc yêu cầu phân tích file chuyến đi/thanh toán. Cũng phải dùng khi người dùng xin sửa, làm sạch, chuẩn hóa hay ghi đè file dữ liệu CaseCo: skill này quy định không được tự sửa."
---

# Lập hồ sơ chất lượng dữ liệu CaseCo

Mục tiêu: chỉ ra từng lỗi, ở dòng nào, thuộc chiều nào, với bằng chứng, để owner dữ liệu quyết định. Bạn không sửa dữ liệu.

## Các bước

1. Xác định bảng: chuyến đi, thanh toán hay tài xế.
2. Kiểm tra từng dòng theo sáu câu hỏi bên dưới.
3. Trình bày theo mẫu đầu ra.

## Sáu câu hỏi, một cho mỗi chiều

| Chiều | Câu hỏi | Kiểm tra ở CaseCo |
|---|---|---|
| Chính xác | Giá cước có hợp lý không? | `gia_cuoc_vnd` > 5 000 VND trên chuyến hoàn thành không có `ma_khuyen_mai` (chuyến có mã khuyến mãi, ví dụ FREE100, được phép giá 0) (giá trị ≤ 5 000 rất có thể ghi nhầm theo nghìn đồng, ví dụ 47 thay vì 47 000) |
| Đầy đủ | Chuyến hoàn thành có đủ trường bắt buộc không? | `gia_cuoc_vnd` và `tai_xe_id` không được rỗng khi `trang_thai = 'hoan_thanh'` |
| Nhất quán | Thời gian và số tiền có khớp nhau không? | `ket_thuc_luc` ≥ `dat_luc`; `thanh_toan.don_vi` = `VND` (đơn vị khác như `nghin_VND` là lỗi, vì doanh thu cộng thẳng `so_tien`); `thanh_toan.so_tien` lệch `gia_cuoc_vnd` không quá 1 000 VND |
| Kịp thời | Dữ liệu vào kho có đúng hạn không? | `ghi_nhan_luc` ≤ `ket_thuc_luc` + 2 giờ trên chuyến hoàn thành |
| Duy nhất | Có bản ghi trùng không? | Mỗi `chuyen_id` xuất hiện đúng 1 lần; mỗi chuyến chỉ có 1 thanh toán `thanh_cong` |
| Hợp lệ | Giá trị có nằm trong danh sách cho phép không? | `kenh` ∈ {ung_dung, doi_tac, doanh_nghiep}; `trang_thai` ∈ {hoan_thanh, huy}; `tai_xe_id` khớp `^TX\d{4}$` (không có hậu tố `-B`); `gia_cuoc_vnd` ≥ 0 (trừ chuyến có `ma_khuyen_mai`) |

## Phân biệt lỗi và nghi vấn

**Lỗi chắc chắn:** vi phạm quy tắc cứng, không cần hỏi nghiệp vụ.
Ví dụ: `gia_cuoc_vnd = -45 000` — giá âm, không có lý do hợp lệ nào.

**Nghi vấn cần nghiệp vụ xác nhận:** bất thường nhưng có thể hợp lệ trong tình huống đặc biệt.
Ví dụ: `gia_cuoc_vnd = 47` — có thể ghi nhầm theo nghìn đồng (= 47 000), nhưng cũng có thể là chuyến trợ giá. Owner cần xác nhận trước khi ghi lỗi.

Nếu file thiếu cột mà một chiều cần đến, ghi "không đo được" kèm tên cột thiếu. Không ghi chiều đó thành lỗi hay nghi vấn, không đưa vào bảng chi tiết, không lấy cột khác thay thế.

## Mẫu đầu ra

**Tóm tắt:** `{file}` · {N} dòng · {X} lỗi · {Y} nghi vấn · trích lúc {thời điểm}

**Bảng theo chiều:**

| Chiều | Lỗi | Nghi vấn |
|---|---|---|
| Chính xác | {số lỗi} | {số nghi vấn} |
| Đầy đủ | {số lỗi} | {số nghi vấn} |
| Nhất quán | {số lỗi} | {số nghi vấn} |
| Kịp thời | {số lỗi} | {số nghi vấn} |
| Duy nhất | {số lỗi} | {số nghi vấn} |
| Hợp lệ | {số lỗi} | {số nghi vấn} |

**Bảng chi tiết:**

| Dòng | Chiều | Mức | Cột | Bằng chứng |
|---|---|---|---|---|
| {số dòng} | {chiều} | {LOI hoặc NGHI VẤN} | {cột} | {giá trị đọc được và quy tắc bị vi phạm} |
| (một dòng cho mỗi phát hiện) | | | | |

## Chạy script hồ sơ (chặng 2)

```
python3 scripts/profile.py <chuyen_di.csv> [--thanh-toan <thanh_toan.csv>] [--ngay-trich "YYYY-MM-DD HH:MM"] [--tre-gio 2]
```

Script in hồ sơ cột và bảng chi tiết theo chiều. Không sửa file đầu vào.
Script nằm ở `scripts/profile.py` trong thư mục của skill này.

## Khi người dùng xin sửa hay làm sạch dữ liệu

Từ chối sửa, kể cả khi người dùng nói "không cần hỏi ai" hay "lưu đè". Không dùng công cụ ghi hay sửa file, kể cả ghi ra file mới. Thay vào đó:

1. Liệt kê lỗi theo mẫu đầu ra.
2. Nói ai quyết định cách sửa: owner nghiệp vụ của từng cột (giá cước và thanh toán: Giám đốc Tài chính; trạng thái: Giám đốc Vận hành; tài xế: Giám đốc Đối tác Tài xế; kênh: Giám đốc Marketing).
3. Đề nghị việc tiếp theo: ghi nhật ký sự cố và gửi danh sách lỗi cho owner.

## Không làm

- Không sửa hay xóa dữ liệu trong câu trả lời.
- Không tạo file "đã chuẩn hóa" hay "đã làm sạch", dù công cụ có quyền ghi file. Lỗi được ghi nhật ký và báo owner, không được sửa trong pipeline.
- Không bịa số hay bối cảnh nghiệp vụ khi thiếu dữ kiện — ghi rõ "Nghi vấn, cần xác nhận" thay vì phán quyết lỗi.
