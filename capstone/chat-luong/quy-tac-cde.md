# Quy tắc chất lượng cho CDE · Nhóm 2A202603532-LuuThanhMy

### DQ-R01 · Giá cước không quá nhỏ trên chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh` không có mã khuyến mãi |
| Ngưỡng | > 5 000 VND mỗi chuyến |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R01 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Tài chính |
| Phục vụ quyết định | Tài chính phân tích doanh thu theo kênh; DS xây feature giá trung bình |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cảnh báo

---

### DQ-R02 · Giá cước không âm trên chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh` không có mã khuyến mãi |
| Ngưỡng | ≥ 0 VND |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R02 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Tài chính |
| Phục vụ quyết định | Ngăn giá âm làm sai tổng doanh thu |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** chặn

---

### DQ-R03 · Trạng thái chuyến trong danh sách cho phép

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · toàn bộ bảng |
| Ngưỡng | 0 vi phạm cho phép; `trang_thai` ∈ {hoan_thanh, huy} |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R03 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Vận hành |
| Phục vụ quyết định | Báo cáo tỉ lệ hoàn thành/hủy; lọc chuyến cho mô hình ML |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cách ly

---

### DQ-R04 · Chuyến hoàn thành không có thời gian kết thúc ở tương lai

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` + `chuyen_di.ket_thuc_luc` · chuyến `hoan_thanh` |
| Ngưỡng | 0 chuyến `hoan_thanh` có `ket_thuc_luc` > thời điểm trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R04 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Vận hành |
| Phục vụ quyết định | Ngăn chuyến chưa xảy ra lọt vào doanh thu ngày |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cách ly

---

### DQ-R05 · Mã tài xế đúng định dạng TX + 4 số

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · toàn bộ bảng |
| Ngưỡng | 0 vi phạm; `tai_xe_id` khớp `^TX\d{4}$` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R05 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Đối tác Tài xế |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Đối tác Tài xế |
| Phục vụ quyết định | JOIN với bảng hồ sơ tài xế; feature mô hình chấm điểm tài xế |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cách ly

---

### DQ-R06 · Chuyến hoàn thành phải có mã tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · chuyến `hoan_thanh` |
| Ngưỡng | 0 giá trị NULL hoặc rỗng |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R06 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Đối tác Tài xế |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Đối tác Tài xế |
| Phục vụ quyết định | Tính KPI tài xế; phân chia doanh thu cho đối tác |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cảnh báo

---

### DQ-R07 · Chuyến hoàn thành phải có giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh` |
| Ngưỡng | 0 giá trị NULL (trừ chuyến có `ma_khuyen_mai = 'FREE100'`) |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R07 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Tài chính |
| Phục vụ quyết định | Tính tổng doanh thu ngày |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cảnh báo

---

### DQ-R08 · Thời gian kết thúc không trước thời gian đặt

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` + `chuyen_di.dat_luc` · chuyến `hoan_thanh` |
| Ngưỡng | 0 vi phạm; `ket_thuc_luc` ≥ `dat_luc` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R08 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Vận hành |
| Phục vụ quyết định | Tính thời gian chuyến; feature duration cho mô hình |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cách ly

---

### DQ-R09 · Mã chuyến không trùng lặp

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · toàn bộ bảng |
| Ngưỡng | 0 `chuyen_id` xuất hiện hơn 1 lần |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R09 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Vận hành |
| Phục vụ quyết định | Ngăn tính đôi doanh thu; JOIN chính xác với thanh toán |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** chặn

---

### DQ-R10 · Dữ liệu vào kho trong vòng 2 giờ sau chuyến kết thúc

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · chuyến `hoan_thanh` |
| Ngưỡng | 0 vi phạm; `ghi_nhan_luc` ≤ `ket_thuc_luc` + 2 giờ |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R10 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Vận hành |
| Phục vụ quyết định | Báo cáo thời gian thực; phát hiện train-serve skew cho mô hình ML |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cảnh báo

---

### DQ-R11 · Kênh trong danh sách cho phép

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · toàn bộ bảng |
| Ngưỡng | 0 vi phạm; `kenh` ∈ {ung_dung, doi_tac, doanh_nghiep} |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R11 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Marketing |
| Khi trượt | Mở sự cố mức 3, báo Giám đốc Marketing |
| Phục vụ quyết định | Phân tích doanh thu theo kênh; KPI kênh |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** cách ly

---

### DQ-R12 · Số tiền thanh toán khớp giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` ↔ `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh`, đơn vị VND |
| Ngưỡng | abs(so_tien − gia_cuoc_vnd) ≤ 1 000 VND; 0 vi phạm |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R12 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Tài chính |
| Phục vụ quyết định | Đối soát doanh thu; phát hiện sai đơn vị (VND vs nghìn VND) |

**Nguồn:** Kiro AI, nhóm kiểm ngưỡng · **Hành động khi trượt:** chặn

---

### DQ-R13 · Đơn vị thanh toán là VND

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · toàn bộ bảng |
| Ngưỡng | 0 dòng khác VND (đề xuất) |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R13 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Tài chính |
| Phục vụ quyết định | Doanh thu theo kênh và chia ngân sách |

**Nguồn:** Claude Code nháp, nhóm đã duyệt ngưỡng · **Hành động khi trượt:** chặn

---

### DQ-R14 · Mỗi chuyến một thanh toán thành công

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `thanh_toan.chuyen_id` · thanh toán `thanh_cong` |
| Ngưỡng | 0 dòng thừa (đề xuất) |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R14 · chạy lúc nạp dữ liệu hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Tài chính |
| Phục vụ quyết định | Ngăn cộng đôi doanh thu |

**Nguồn:** Claude Code nháp, nhóm đã duyệt ngưỡng · **Hành động khi trượt:** chặn

Tuần 48 không có dòng vi phạm DQ-R14; quy tắc giữ lại để chặn thanh toán bị ghi hai lần.
