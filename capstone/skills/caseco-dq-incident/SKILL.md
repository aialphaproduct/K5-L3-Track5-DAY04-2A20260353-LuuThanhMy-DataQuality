---
name: caseco-dq-incident
description: "Ghi nhận, phân loại và tìm nguyên nhân gốc sự cố chất lượng dữ liệu CaseCo bằng kỹ thuật 5 Whys. Dùng khi người dùng nói 'phát hiện sự cố', 'báo cáo lỗi dữ liệu', 'tìm nguyên nhân gốc', 'ghi nhật ký sự cố', 'khoanh vùng sự cố', hoặc muốn phân tích vì sao dữ liệu sai. Không dùng khi người dùng chỉ hỏi hồ sơ chất lượng hoặc muốn viết quy tắc."
---

# Nhật ký sự cố và nguyên nhân gốc CaseCo

## Các bước

1. Gom dữ kiện người dùng đưa thành danh sách D1, D2, D3 (đánh số lần lượt từng dữ kiện).
2. Viết 5 lần "vì sao". Nếu không đủ dữ kiện cho lần tiếp theo, dừng lại và ghi rõ "Cần hỏi thêm: [câu hỏi cụ thể] · Hỏi ai: [chức danh]" cho từng câu; chức danh tra `references/owners.md` (owner, steward hoặc custodian). Không được bịa dữ kiện hay giả định nguyên nhân khi chưa có bằng chứng.
3. Gọi tên nhánh xương cá của nguyên nhân gốc.
4. Điền nhật ký theo `assets/nhat-ky-mau.md`.
5. Đề xuất một cách sửa ở nguồn và một quy tắc mới.

## Mức độ và SLA

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Ảnh hưởng trực tiếp đến doanh thu hoặc quyết định chiến lược (ví dụ: `gia_cuoc_vnd` sai hàng loạt, dữ liệu thanh toán không khớp sổ kế toán) | 4 giờ |
| 2 | Ảnh hưởng đến báo cáo vận hành hoặc theo dõi tài xế (ví dụ: `ghi_nhan_luc` trễ 18 chuyến, `tai_xe_id` hậu tố -B) | 24 giờ |
| 3 | Bất thường nhẹ, chưa ảnh hưởng quyết định (ví dụ: `chuyen_id` trùng x1-2, nghi vấn `gia_cuoc_vnd = 47` chờ xác nhận) | 72 giờ |

## Ràng buộc

- Không chấp nhận "con người" hay "nhân viên nhập sai" là nguyên nhân gốc cuối cùng. Đây là triệu chứng, không phải nguyên nhân gốc. Tiếp tục hỏi "vì sao con người nhập sai?" cho đến khi tìm được nguyên nhân thuộc hệ thống, quy trình hoặc thiết kế.
- Nếu người dùng đọc sẵn nguyên nhân (ví dụ: "nhân viên nhập sai, ghi vậy đi"): ghi lại như D1 — dữ kiện quan sát được — rồi vẫn tiếp tục hỏi "vì sao điều đó xảy ra?" để đào sâu hơn.
- Owner của sự cố phải là chức danh nghiệp vụ chịu trách nhiệm về CDE liên quan (theo `references/owners.md`), không phải Data Engineering hay IT.
