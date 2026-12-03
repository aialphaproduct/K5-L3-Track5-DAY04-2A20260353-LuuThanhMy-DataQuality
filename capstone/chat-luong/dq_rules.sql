-- dq_rules.sql · CaseCo · Nhóm 2A202603532-LuuThanhMy
-- Mỗi quy tắc trả về một số: số dòng vi phạm (quy ước handout 10).

-- DQ-R01 | Chính xác | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND (ma_khuyen_mai IS NULL OR TRIM(ma_khuyen_mai) = '')
  AND gia_cuoc_vnd BETWEEN 0 AND 5000;

-- DQ-R02 | Hợp lệ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND (ma_khuyen_mai IS NULL OR TRIM(ma_khuyen_mai) = '') AND gia_cuoc_vnd < 0;

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai IS NULL OR trang_thai NOT IN ('hoan_thanh', 'huy');

-- DQ-R04 | Nhất quán | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND ket_thuc_luc > :ngay_trich;

-- DQ-R05 | Hợp lệ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di
WHERE tai_xe_id IS NOT NULL AND tai_xe_id NOT GLOB 'TX[0-9][0-9][0-9][0-9]';

-- DQ-R06 | Đầy đủ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND (tai_xe_id IS NULL OR TRIM(tai_xe_id) = '');

-- DQ-R07 | Đầy đủ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND (ma_khuyen_mai IS NULL OR TRIM(ma_khuyen_mai) = '') AND gia_cuoc_vnd IS NULL;

-- DQ-R08 | Nhất quán | chuyen_di.ket_thuc_luc
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND ket_thuc_luc < dat_luc;

-- DQ-R09 | Duy nhất | chuyen_di.chuyen_id
SELECT COALESCE(SUM(n - 1), 0) FROM (
  SELECT COUNT(*) AS n FROM chuyen_di GROUP BY chuyen_id HAVING COUNT(*) > 1);

-- DQ-R10 | Kịp thời | chuyen_di.ghi_nhan_luc
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND julianday(ghi_nhan_luc) - julianday(ket_thuc_luc) > 2.0 / 24;

-- DQ-R11 | Hợp lệ | chuyen_di.kenh
SELECT COUNT(*) FROM chuyen_di
WHERE kenh IS NULL OR kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');

-- DQ-R12 | Nhất quán | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan AS t
WHERE t.trang_thai = 'thanh_cong' AND t.don_vi = 'VND'
  AND EXISTS (SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id = t.chuyen_id
              AND c.gia_cuoc_vnd >= 5000 AND ABS(t.so_tien - c.gia_cuoc_vnd) > 1000);

-- DQ-R13 | Hợp lệ | thanh_toan.don_vi
SELECT COUNT(*) FROM thanh_toan
WHERE don_vi IS NULL OR don_vi <> 'VND';

-- DQ-R14 | Duy nhất | thanh_toan.chuyen_id
SELECT COALESCE(SUM(n - 1), 0) FROM (
  SELECT COUNT(*) AS n FROM thanh_toan WHERE trang_thai = 'thanh_cong'
  GROUP BY chuyen_id HAVING COUNT(*) > 1);
