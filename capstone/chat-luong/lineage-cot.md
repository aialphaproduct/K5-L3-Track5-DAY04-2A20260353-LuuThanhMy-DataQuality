# Lineage cấp cột · CaseCo · Nhóm 2A202603532-LuuThanhMy

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.chuyen_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |

`stg_thanh_toan.don_vi` không có cạnh nào tới `doanh_thu_theo_kenh`: bước 3 cộng `so_tien` mà không đọc đơn vị.

## Phân tích tác động

**Thay đổi:** hệ thống thanh toán ghi một phần `so_tien` theo nghìn đồng (`don_vi = 'nghin_VND'`).
**Cột hạ nguồn bị ảnh hưởng:** `stg_thanh_toan.so_tien` → `doanh_thu_theo_kenh.doanh_thu_vnd`. `dac_trung_tai_xe` không đọc bảng thanh toán nên không bị ảnh hưởng.
**Báo cho:** Giám đốc Tài chính (owner), Giám đốc Kinh doanh (người đọc dashboard), Marketing.
**Chặn, cảnh báo hay cách ly:** chặn (DQ-R13).
**Vì sao:** doanh thu bị cộng thiếu khoảng 1.000 lần ở các dòng lỗi, có thể làm sai quyết định chia ngân sách.

## Chất lượng cho mô hình

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** `gia_tb_vnd` bị kéo thấp bởi các giá dưới 5.000 và giá âm; `so_chuyen_dat` bị đếm thừa do dòng trùng; chuyến ghi `hoan thanh` không được tính vào `gia_tb_vnd`; mã tài xế có hậu tố tách một người thành hai dòng.
**Lệch giữa lúc huấn luyện và lúc chạy:** bước 4 đọc thẳng `chuyen_di`. Nếu trạng thái hoặc giá chỉ được chuẩn hoá ở một nhánh (lúc huấn luyện) mà bước 4 lúc chạy không đi qua, cùng một đặc trưng được tính hai cách. Chuyến vào kho trễ cũng làm đặc trưng lúc chạy thiếu dữ liệu so với lúc huấn luyện.
**Quy tắc nào của nhóm nên chạy trước bước 4:** DQ-R01, DQ-R02, DQ-R03, DQ-R05, DQ-R09, DQ-R10.
