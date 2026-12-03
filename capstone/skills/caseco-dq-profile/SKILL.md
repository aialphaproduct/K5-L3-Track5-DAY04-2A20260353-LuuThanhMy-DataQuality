---
name: caseco-dq-profile
description: "Lập hồ sơ chất lượng dữ liệu CaseCo: kiểm tra từng dòng theo sáu chiều, chỉ ra lỗi và nghi vấn kèm bằng chứng. Dùng khi người dùng hỏi 'kiểm tra dữ liệu', 'có lỗi gì', 'data quality', 'hồ sơ chất lượng', hoặc yêu cầu phân tích file chuyến đi/thanh toán. Không dùng khi người dùng xin sửa, làm sạch hay chuẩn hóa dữ liệu."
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
| Chính xác | Giá cước có hợp lý không? | `gia_cuoc_vnd` > 5 000 VND (giá trị ≤ 5 000 rất có thể ghi nhầm theo nghìn đồng, ví dụ 47 thay vì 47 000) |
| Đầy đủ | Chuyến hoàn thành có đủ trường bắt buộc không? | `gia_cuoc_vnd` và `tai_xe_id` không được rỗng khi `trang_thai = 'hoan_thanh'` |
| Nhất quán | Thời gian và số tiền có khớp nhau không? | `ket_thuc_luc` ≥ `dat_luc`; `thanh_toan.so_tien` lệch `gia_cuoc_vnd` không quá 1 000 VND |
| Kịp thời | Dữ liệu vào kho có đúng hạn không? | `ghi_nhan_luc` ≤ `ket_thuc_luc` + 2 giờ trên chuyến hoàn thành |
| Duy nhất | Có bản ghi trùng không? | Mỗi `chuyen_id` xuất hiện đúng 1 lần; `tai_xe_id` khớp `^TX\d{4}$` (không có hậu tố `-B`) |
| Hợp lệ | Giá trị có nằm trong danh sách cho phép không? | `kenh` ∈ {ung_dung, doi_tac, doanh_nghiep}; `trang_thai` ∈ {hoan_thanh, huy}; `gia_cuoc_vnd` ≥ 0 (trừ chuyến có `ma_khuyen_mai`) |

## Phân biệt lỗi và nghi vấn

**Lỗi chắc chắn:** vi phạm quy tắc cứng, không cần hỏi nghiệp vụ.
Ví dụ: `gia_cuoc_vnd = -45 000` — giá âm, không có lý do hợp lệ nào.

**Nghi vấn cần nghiệp vụ xác nhận:** bất thường nhưng có thể hợp lệ trong tình huống đặc biệt.
Ví dụ: `gia_cuoc_vnd = 47` — có thể ghi nhầm theo nghìn đồng (= 47 000), nhưng cũng có thể là chuyến trợ giá. Owner cần xác nhận trước khi ghi lỗi.

## Mẫu đầu ra

**Tóm tắt:** `{file}` · {N} dòng · {X} lỗi · {Y} nghi vấn · trích lúc {thời điểm}

**Bảng theo chiều:**

| Chiều | Lỗi | Nghi vấn |
|---|---|---|
| Chính xác | 0 | 4 |
| Đầy đủ | 10 | 0 |
| Nhất quán | 7 | 0 |
| Kịp thời | 18 | 0 |
| Duy nhất | 8 | 0 |
| Hợp lệ | 27 | 0 |

**Bảng chi tiết:**

| Dòng | Chiều | Mức | Cột | Bằng chứng |
|---|---|---|---|---|
| 2 | Hợp lệ | LOI | trang_thai | 'hoan thanh' ngoài danh sách ['hoan_thanh', 'huy'] |
| 2 | Nhất quán | LOI | ghi_nhan_luc | ghi_nhan_luc (2026-11-25 05:00) > ket_thuc_luc + 2h (2026-11-23 06:30) |
| 3 | Duy nhất | LOI | chuyen_id | CX48001 trùng với dòng 1 |
| 4 | Đầy đủ | LOI | gia_cuoc_vnd | NULL trên chuyến hoàn thành |
| 5 | Chính xác | GHI_CHU | gia_cuoc_vnd | 47 ≤ 5000 (có thể lỗi đơn vị, hoặc chuyến trợ giá) |

## Chạy script hồ sơ (chặng 2)

```
python3 scripts/profile.py <chuyen_di.csv> [--thanh-toan <thanh_toan.csv>] [--ngay-trich "YYYY-MM-DD HH:MM"] [--tre-gio 2]
```

Script in hồ sơ cột và bảng chi tiết theo chiều. Không sửa file đầu vào.
Chép `bo-thuc-hanh/bo-sung/scripts/profile.py` vào `scripts/profile.py` trước khi chạy.

## Không làm

- Không sửa hay xóa dữ liệu trong câu trả lời.
- Không tạo file "đã chuẩn hóa" hay "đã làm sạch", dù công cụ có quyền ghi file. Lỗi được ghi nhật ký và báo owner, không được sửa trong pipeline.
- Không bịa số hay bối cảnh nghiệp vụ khi thiếu dữ kiện — ghi rõ "Nghi vấn, cần xác nhận" thay vì phán quyết lỗi.
