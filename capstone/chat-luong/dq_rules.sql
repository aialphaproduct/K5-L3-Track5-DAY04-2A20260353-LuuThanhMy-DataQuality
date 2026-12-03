-- dq_rules.sql · CaseCo Data Quality Rules
-- Chạy trên SQLite với bảng chuyen_di và thanh_toan
-- Mỗi câu trả về đúng một số (số dòng vi phạm, 0 = xanh)
-- Tiêu đề: -- DQ-Rxx | Chiều | bang.cot

-- DQ-R01 | Chính xác | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ma_khuyen_mai IS NULL OR ma_khuyen_mai = '')
  AND (gia_cuoc_vnd IS NULL OR CAST(gia_cuoc_vnd AS INTEGER) <= 5000);

-- DQ-R02 | Hợp lệ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ma_khuyen_mai IS NULL OR ma_khuyen_mai = '')
  AND CAST(gia_cuoc_vnd AS INTEGER) < 0;

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai NOT IN ('hoan_thanh', 'huy');

-- DQ-R04 | Nhất quán | chuyen_di.ket_thuc_luc
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc > datetime('now', '+1 hour');

-- DQ-R05 | Hợp lệ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di
WHERE tai_xe_id IS NOT NULL
  AND tai_xe_id NOT GLOB 'TX[0-9][0-9][0-9][0-9]';

-- DQ-R06 | Đầy đủ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (tai_xe_id IS NULL OR tai_xe_id = '');

-- DQ-R07 | Đầy đủ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ma_khuyen_mai IS NULL OR ma_khuyen_mai = '')
  AND (gia_cuoc_vnd IS NULL OR gia_cuoc_vnd = '');

-- DQ-R08 | Nhất quán | chuyen_di.ket_thuc_luc
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc < dat_luc;

-- DQ-R09 | Duy nhất | chuyen_di.chuyen_id
SELECT COUNT(*) FROM (
  SELECT chuyen_id FROM chuyen_di
  GROUP BY chuyen_id HAVING COUNT(*) > 1
);

-- DQ-R10 | Kịp thời | chuyen_di.ghi_nhan_luc
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc IS NOT NULL
  AND ghi_nhan_luc > datetime(ket_thuc_luc, '+2 hours');

-- DQ-R11 | Hợp lệ | chuyen_di.kenh
SELECT COUNT(*) FROM chuyen_di
WHERE kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');

-- DQ-R12 | Nhất quán | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan t
JOIN chuyen_di c ON t.chuyen_id = c.chuyen_id
WHERE c.trang_thai = 'hoan_thanh'
  AND t.don_vi = 'VND'
  AND CAST(c.gia_cuoc_vnd AS INTEGER) >= 5000
  AND ABS(CAST(t.so_tien AS INTEGER) - CAST(c.gia_cuoc_vnd AS INTEGER)) > 1000;
