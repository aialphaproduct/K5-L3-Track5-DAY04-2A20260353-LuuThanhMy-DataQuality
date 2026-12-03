# Hợp đồng chất lượng dữ liệu · CaseCo

**Bên cung cấp:** Data Engineering Team  
**Bên nhận:** Data Science / ML Team  
**Hiệu lực:** từ 2026-12-01 · review hàng quý

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS | Ghi chú |
|---|---|---|---|---|---|---|
| `chuyen_di.gia_cuoc_vnd` | INTEGER | VND | > 5000 và ≥ 0 (trừ FREE100) | DQ-R01, DQ-R02, DQ-R07 | accuracy, completeness | Thay đổi đơn vị (VND → nghìn VND) phải báo trước 7 ngày |
| `chuyen_di.trang_thai` | VARCHAR | Chuỗi không dấu cách, chữ thường | {hoan_thanh, huy} | DQ-R03, DQ-R04 | conformity, consistency | Thêm giá trị mới cần sửa pipeline ML; báo trước 14 ngày |
| `chuyen_di.tai_xe_id` | VARCHAR | Khớp `^TX\d{4}$` | TX0001–TX9999 | DQ-R05, DQ-R06 | conformity, completeness | Đổi format phá JOIN với bảng hồ sơ tài xế |
| `chuyen_di.kenh` | VARCHAR | Chuỗi không dấu cách, chữ thường | {ung_dung, doi_tac, doanh_nghiep} | DQ-R11 | conformity | Thêm kênh mới → model cần retrain; báo trước 7 ngày |
| `thanh_toan.so_tien` | INTEGER | VND | ≥ 0; chênh với gia_cuoc_vnd ≤ 1000 | DQ-R12 | consistency, accuracy | Lệch > 1000 VND là vi phạm; đổi đơn vị báo trước 7 ngày |
| `thanh_toan.don_vi` | VARCHAR | Chuỗi mã tiền tệ viết hoa, ví dụ VND | {VND} | DQ-R12 | conformity | Chỉ dòng don_vi='VND' được tính vào tổng hợp |

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 7

**dbt contract có bắt được đổi đơn vị không:** Không. dbt contract kiểm tra kiểu dữ liệu (INTEGER, VARCHAR) và không null — nó không bắt được khi đơn vị thay đổi ngầm (ví dụ từ VND sang nghìn VND) vì giá trị vẫn là số hợp lệ, kiểu không đổi. Cần quy tắc DQ riêng (DQ-R01: > 5000) để phát hiện giá trị bất thường do đổi đơn vị.
