# Lineage cột · CaseCo · Nhóm 2A202603532-LuuThanhMy

> Tên cột lấy từ `python3 scripts/chay_pipeline.py` và header của `chuyen_di_tuan48.csv` / `thanh_toan_tuan48.csv`.
> Loại cạnh DIRECT: nguồn đi thẳng vào đích (IDENTITY, AGGREGATION, TRANSFORMATION).
> Loại cạnh INDIRECT: nguồn ảnh hưởng gián tiếp — FILTER (lọc dòng), JOIN (khóa nối), CONDITIONAL (điều kiện phân nhánh giá trị).

## Bảng lineage (≥ 12 cạnh)

| Cột nguồn | Loại | Kiểu con | Cột đích | Bước SQL | Mô tả |
|---|---|---|---|---|---|
| `chuyen_di.gia_cuoc_vnd` | DIRECT | AGGREGATION | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/03_doanh_thu.sql | COALESCE(SUM(so_tien)) theo kenh; gia_cuoc_vnd là nguồn gốc giá |
| `chuyen_di.kenh` | DIRECT | IDENTITY | `doanh_thu_theo_kenh.kenh` | du-lieu/sql/03_doanh_thu.sql | GROUP BY kenh; giá trị kenh đi thẳng vào cột đích |
| `chuyen_di.trang_thai` | INDIRECT | FILTER | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/01_stg_chuyen_di.sql | WHERE trang_thai='hoan_thanh' — lọc dòng trước khi tổng hợp |
| `chuyen_di.tai_xe_id` | DIRECT | IDENTITY | `dac_trung_tai_xe.tai_xe_id` | du-lieu/sql/04_dac_trung.sql | GROUP BY tai_xe_id; giá trị đi thẳng |
| `chuyen_di.gia_cuoc_vnd` | DIRECT | AGGREGATION | `dac_trung_tai_xe.gia_tb_vnd` | du-lieu/sql/04_dac_trung.sql | AVG(CASE WHEN hoan_thanh THEN gia_cuoc_vnd END) per tài xế |
| `chuyen_di.trang_thai` | INDIRECT | CONDITIONAL | `dac_trung_tai_xe.ty_le_huy` | du-lieu/sql/04_dac_trung.sql | AVG(CASE WHEN trang_thai='huy' THEN 1.0 ELSE 0.0 END) |
| `chuyen_di.trang_thai` | INDIRECT | FILTER | `dac_trung_tai_xe.so_chuyen_dat` | du-lieu/sql/04_dac_trung.sql | WHERE tai_xe_id IS NOT NULL; trang_thai ảnh hưởng ty_le_huy và count |
| `chuyen_di.ket_thuc_luc` | DIRECT | AGGREGATION | `dac_trung_tai_xe.chuyen_cuoi_luc` | du-lieu/sql/04_dac_trung.sql | MAX(ket_thuc_luc) per tài xế |
| `chuyen_di.ghi_nhan_luc` | INDIRECT | FILTER | `dac_trung_tai_xe.gia_tb_vnd` | du-lieu/sql/04_dac_trung.sql | Chỉ chuyến vào kho đúng hạn (ghi_nhan_luc ≤ ket_thuc_luc+2h) được tính avg |
| `thanh_toan.chuyen_id` | INDIRECT | JOIN | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/03_doanh_thu.sql | LEFT JOIN ON t.chuyen_id = c.chuyen_id — khóa nối thanh toán vào doanh thu |
| `thanh_toan.so_tien` | INDIRECT | CONDITIONAL | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/03_doanh_thu.sql | COALESCE(SUM(t.so_tien),0); điều kiện don_vi='VND' quyết định dòng được tính |
| `thanh_toan.don_vi` | INDIRECT | FILTER | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/02_stg_thanh_toan.sql | WHERE trang_thai='thanh_cong' trong stg_thanh_toan lọc bản ghi trước JOIN |
| `chuyen_di.chuyen_id` | INDIRECT | JOIN | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/03_doanh_thu.sql | Khóa nối hai bảng; trùng chuyen_id phá tổng hợp |
| `chuyen_di.ma_khuyen_mai` | INDIRECT | CONDITIONAL | `doanh_thu_theo_kenh.doanh_thu_vnd` | du-lieu/sql/03_doanh_thu.sql | FREE100: gia_cuoc_vnd=0, không loại khỏi COUNT nhưng DQ-R01 bỏ qua khi có mã |

## Phân tích tác động

**Thay đổi:** `chuyen_di.gia_cuoc_vnd` trả về giá âm hoặc đổi đơn vị (VND → nghìn VND)

**Cột hạ nguồn bị ảnh hưởng:** `doanh_thu_theo_kenh.doanh_thu_vnd`, `dac_trung_tai_xe.gia_tb_vnd`

**Báo cho:** Giám đốc Tài chính (SLA 4h), Data Scientist (SLA 24h)

**Chặn, cảnh báo hay cách ly:** Chặn nếu gia_cuoc_vnd âm (mức 1); cảnh báo nếu đổi đơn vị làm gia_tb_vnd lệch phân phối (mức 2)

**Vì sao:** Giá âm làm sai tổng doanh thu theo kênh và trung bình đặc trưng tài xế — hai output downstream bị ảnh hưởng trực tiếp qua AGGREGATION

## Chất lượng cho mô hình

**Lệch giữa lúc huấn luyện và lúc chạy:** Cột `chuyen_di.ghi_nhan_luc` là nguồn rủi ro train-serve skew. Khi huấn luyện, batch snapshot đã vào kho đúng hạn (ghi_nhan_luc ≤ ket_thuc_luc + 2h) → gia_tb_vnd tính đủ. Khi chạy thực tế, ghi_nhan_luc có thể trễ 26–48 giờ (như tuần 48) → chuyến chưa vào kho → gia_tb_vnd tính trên tập thiếu dữ liệu → mô hình nhận feature sai phân phối so với lúc huấn luyện. Quy tắc DQ-R10 bắt sớm và cảnh báo data scientist trước khi mô hình dùng batch đó.
