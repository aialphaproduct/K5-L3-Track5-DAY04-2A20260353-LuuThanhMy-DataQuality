# Hợp đồng chất lượng dữ liệu · CaseCo

**Bên cung cấp:** Data Engineering Team (nhà cung cấp)
**Bên nhận:** Data Science / ML Team (người dùng cuối)
**Hiệu lực:** từ 2026-12-01 · review hàng quý

| CDE | Đơn vị | Miền giá trị | Mã quy tắc | Báo trước (ngày) | Ghi chú |
|---|---|---|---|---|---|
| `chuyen_di.gia_cuoc_vnd` | VND | > 5 000 và ≥ 0 (trừ FREE100) | DQ-R01, DQ-R02, DQ-R07 | 7 | Thay đổi đơn vị (VND → nghìn VND) phải báo trước 7 ngày; kiểm tra kiểu dữ liệu INTEGER không bắt được đổi đơn vị vì giá trị vẫn là số |
| `thanh_toan.so_tien` / `thanh_toan.don_vi` | VND | `so_tien` ≥ 0; `don_vi` = 'VND' | DQ-R12 | 7 | Lệch so_tien vs gia_cuoc_vnd > 1 000 VND là vi phạm; đổi don_vi phải thông báo trước |
| `chuyen_di.trang_thai` | — | {hoan_thanh, huy} | DQ-R03, DQ-R04 | 14 | Thêm giá trị mới (ví dụ 'cho_tai_xe') cần sửa pipeline ML; báo trước 14 ngày |
| `chuyen_di.tai_xe_id` | — | Khớp `^TX\d{4}$` | DQ-R05, DQ-R06 | 7 | Thay đổi định dạng mã sẽ phá JOIN với bảng hồ sơ tài xế; không được đổi format mà không thỏa thuận |
| `chuyen_di.kenh` | — | {ung_dung, doi_tac, doanh_nghiep} | DQ-R11 | 7 | Thêm kênh mới → model doanh_thu_theo_kenh cần retrain; báo trước 7 ngày |
