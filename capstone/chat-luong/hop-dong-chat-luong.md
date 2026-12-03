# Hợp đồng chất lượng dữ liệu · nguồn chuyến đi và thanh toán · Nhóm 2A202603532-LuuThanhMy

**Bên cung cấp:** Ứng dụng chuyến đi và hệ thống thanh toán
**Bên sử dụng:** Data Engineering, báo cáo doanh thu theo kênh, mô hình chấm điểm tài xế
**Owner hợp đồng (chức danh):** Giám đốc Tài chính (đề xuất)

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | integer | VND | > 5000 khi hoàn thành không có mã khuyến mãi | DQ-R01, DQ-R02, DQ-R07 | accuracy, conformity, completeness |
| chuyen_di.trang_thai | string | chữ thường, gạch dưới | hoan_thanh, huy | DQ-R03, DQ-R04 | conformity, consistency |
| chuyen_di.tai_xe_id | string | TX và 4 chữ số | không rỗng khi hoàn thành | DQ-R05, DQ-R06 | conformity, completeness |
| chuyen_di.kenh | string | chữ thường, gạch dưới | ung_dung, doi_tac, doanh_nghiep | DQ-R11 | conformity |
| thanh_toan.so_tien | integer | VND | lệch giá cước không quá 1000; một thanh toán thành công mỗi chuyến | DQ-R12, DQ-R14 | consistency, uniqueness |
| thanh_toan.don_vi | string | mã đơn vị | VND | DQ-R13 | conformity |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 14
**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Giám đốc Tài chính
**dbt contract có bắt được đổi đơn vị không:** Không. Contract chỉ kiểm tên cột và kiểu; `74000` và `74` đều là số nguyên. Phải dựa vào DQ-R12 và DQ-R13.
