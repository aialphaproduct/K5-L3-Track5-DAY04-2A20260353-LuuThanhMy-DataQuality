-- dq_rules.sql · CaseCo Data Quality Rules
-- Chạy trên SQLite với bảng chuyen_di và thanh_toan
-- Mỗi câu trả về ma_quy_tac và so_vi_pham
-- Quy ước: so_vi_pham = 0 nghĩa là quy tắc xanh

-- DQ-R01: Chính xác · gia_cuoc_vnd > 5 000 VND trên chuyến hoàn thành không có mã khuyến mãi
SELECT 'DQ-R01' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ma_khuyen_mai IS NULL OR ma_khuyen_mai = '')
  AND (gia_cuoc_vnd IS NULL OR CAST(gia_cuoc_vnd AS INTEGER) <= 5000);

-- DQ-R02: Hợp lệ · gia_cuoc_vnd >= 0 trên chuyến không có mã khuyến mãi
SELECT 'DQ-R02' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ma_khuyen_mai IS NULL OR ma_khuyen_mai = '')
  AND CAST(gia_cuoc_vnd AS INTEGER) < 0;

-- DQ-R03: Hợp lệ · trang_thai trong danh sách cho phép
SELECT 'DQ-R03' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai NOT IN ('hoan_thanh', 'huy');

-- DQ-R04: Nhất quán · chuyến hoàn thành không có ket_thuc_luc ở tương lai
-- Thay '2026-11-30 06:00' bằng thời điểm trích thực tế khi chạy
SELECT 'DQ-R04' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc > '2026-11-30 06:00';

-- DQ-R05: Hợp lệ · tai_xe_id khớp TX + 4 chữ số (SQLite dùng LIKE thay regex)
SELECT 'DQ-R05' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE tai_xe_id IS NOT NULL
  AND tai_xe_id NOT LIKE 'TX____'
  AND tai_xe_id NOT GLOB 'TX[0-9][0-9][0-9][0-9]';

-- DQ-R06: Đầy đủ · tai_xe_id không rỗng trên chuyến hoàn thành
SELECT 'DQ-R06' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (tai_xe_id IS NULL OR tai_xe_id = '');

-- DQ-R07: Đầy đủ · gia_cuoc_vnd không rỗng trên chuyến hoàn thành không có mã khuyến mãi
SELECT 'DQ-R07' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ma_khuyen_mai IS NULL OR ma_khuyen_mai = '')
  AND (gia_cuoc_vnd IS NULL OR gia_cuoc_vnd = '');

-- DQ-R08: Nhất quán · ket_thuc_luc >= dat_luc trên chuyến hoàn thành
SELECT 'DQ-R08' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc < dat_luc;

-- DQ-R09: Duy nhất · chuyen_id không trùng lặp
SELECT 'DQ-R09' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM (
  SELECT chuyen_id
  FROM chuyen_di
  GROUP BY chuyen_id
  HAVING COUNT(*) > 1
);

-- DQ-R10: Kịp thời · ghi_nhan_luc <= ket_thuc_luc + 2 giờ trên chuyến hoàn thành
-- SQLite: thêm 2 giờ bằng datetime(ket_thuc_luc, '+2 hours')
SELECT 'DQ-R10' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc IS NOT NULL
  AND ghi_nhan_luc > datetime(ket_thuc_luc, '+2 hours');

-- DQ-R11: Hợp lệ · kenh trong danh sách cho phép
SELECT 'DQ-R11' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM chuyen_di
WHERE kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');

-- DQ-R12: Nhất quán · so_tien trong thanh_toan khớp gia_cuoc_vnd ±1 000 VND (đơn vị VND)
SELECT 'DQ-R12' AS ma_quy_tac, COUNT(*) AS so_vi_pham
FROM thanh_toan t
JOIN chuyen_di c ON t.chuyen_id = c.chuyen_id
WHERE c.trang_thai = 'hoan_thanh'
  AND t.don_vi = 'VND'
  AND CAST(c.gia_cuoc_vnd AS INTEGER) >= 5000
  AND ABS(CAST(t.so_tien AS INTEGER) - CAST(c.gia_cuoc_vnd AS INTEGER)) > 1000;
