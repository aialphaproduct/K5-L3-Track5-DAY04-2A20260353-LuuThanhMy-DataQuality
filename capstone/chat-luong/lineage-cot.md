# Lineage cột · CaseCo · Nhóm 2A202603532-LuuThanhMy

> Tên cột lấy từ `python3 scripts/chay_pipeline.py` và header của `chuyen_di_tuan48.csv` / `thanh_toan_tuan48.csv`.
> Loại cạnh: DIRECT (copy thẳng), FILTER (dùng để lọc dòng), JOIN (dùng làm khóa nối), CONDITIONAL (giá trị đích phụ thuộc điều kiện).

## Bảng lineage (≥ 12 cạnh)

| Cột nguồn | Loại | Cột đích | Mô tả |
|---|---|---|---|
| `chuyen_di.gia_cuoc_vnd` | DIRECT | `doanh_thu_theo_kenh.doanh_thu` | SUM(gia_cuoc_vnd) nhóm theo kenh |
| `chuyen_di.kenh` | FILTER | `doanh_thu_theo_kenh.kenh` | GROUP BY kenh; loại dòng kenh ngoài danh sách |
| `chuyen_di.trang_thai` | FILTER | `doanh_thu_theo_kenh.doanh_thu` | Chỉ tính chuyến `hoan_thanh` |
| `chuyen_di.tai_xe_id` | JOIN | `dac_trung_tai_xe.tai_xe_id` | Khóa nối với bảng hồ sơ tài xế |
| `chuyen_di.gia_cuoc_vnd` | DIRECT | `dac_trung_tai_xe.avg_fare` | AVG(gia_cuoc_vnd) per tài xế |
| `chuyen_di.trang_thai` | FILTER | `dac_trung_tai_xe.so_chuyen_hoan_thanh` | COUNT(*) WHERE trang_thai='hoan_thanh' |
| `chuyen_di.dat_luc` | DIRECT | `dac_trung_tai_xe.avg_duration_phut` | (ket_thuc_luc - dat_luc) trung bình |
| `chuyen_di.ket_thuc_luc` | DIRECT | `dac_trung_tai_xe.avg_duration_phut` | Cùng phép tính với dat_luc |
| `chuyen_di.ghi_nhan_luc` | FILTER | `dac_trung_tai_xe.avg_fare` | Chỉ dùng chuyến vào kho đúng hạn (≤ ket_thuc_luc + 2h) |
| `thanh_toan.chuyen_id` | JOIN | `doanh_thu_theo_kenh.doanh_thu` | LEFT JOIN để đối soát so_tien |
| `thanh_toan.so_tien` | CONDITIONAL | `doanh_thu_theo_kenh.doanh_thu_doi_soat` | Dùng so_tien khi don_vi='VND'; cờ lệch nếu \|so_tien - gia_cuoc_vnd\| > 1 000 |
| `thanh_toan.don_vi` | CONDITIONAL | `doanh_thu_theo_kenh.doanh_thu_doi_soat` | Loại dòng don_vi ≠ 'VND' trước khi tổng hợp |
| `chuyen_di.chuyen_id` | JOIN | `thanh_toan.chuyen_id` | Khóa nối hai bảng; trùng chuyen_id phá JOIN |
| `chuyen_di.ma_khuyen_mai` | CONDITIONAL | `doanh_thu_theo_kenh.doanh_thu` | Chuyến FREE100: gia_cuoc_vnd = 0, không loại khỏi count nhưng loại khỏi SUM |

## Phân tích tác động

### Nếu `gia_cuoc_vnd` thay đổi (đơn vị, ngưỡng, cách ghi)

```
chuyen_di.gia_cuoc_vnd
  → doanh_thu_theo_kenh.doanh_thu          [DIRECT, SUM] → báo Giám đốc Tài chính; chặn nếu âm
  → dac_trung_tai_xe.avg_fare              [DIRECT, AVG] → cảnh báo data scientist, không chặn
  → doanh_thu_theo_kenh.doanh_thu_doi_soat [qua thanh_toan JOIN] → báo Giám đốc Tài chính
```

Hành động: cảnh báo Giám đốc Tài chính và data scientist; không tự sửa pipeline.

### Nếu `tai_xe_id` thay đổi định dạng (thêm hậu tố `-B`)

```
chuyen_di.tai_xe_id
  → dac_trung_tai_xe.tai_xe_id             [JOIN key] → JOIN với hồ sơ tài xế bị vỡ → chặn pipeline
  → dac_trung_tai_xe.so_chuyen_hoan_thanh  [phụ thuộc JOIN] → không tính được
```

Hành động: chặn pipeline khi `tai_xe_id` không khớp `^TX\d{4}$`; mở sự cố mức 2.

## Lệch huấn luyện và lúc chạy (train-serve skew)

Cột nguy cơ cao: **`ghi_nhan_luc`**

- Khi huấn luyện: dùng bản snapshot đã vào kho đúng hạn → `ghi_nhan_luc` cách `ket_thuc_luc` ≤ 2 giờ.
- Khi chạy thực tế: `ghi_nhan_luc` có thể trễ 26–48 giờ (như tuần 48) → feature `avg_duration` và `avg_fare` tính trên tập dữ liệu chưa đầy đủ → mô hình nhận feature sai phân phối.
- Quy tắc bắt sớm: **DQ-R10** (`ghi_nhan_luc ≤ ket_thuc_luc + 2 giờ`); kích hoạt cảnh báo cho data scientist trước khi mô hình dùng batch đó.
