# Nhật ký sự cố chất lượng dữ liệu · Nhóm 2A202603532-LuuThanhMy

> Mỗi sự cố một mục, đánh mã DQ-1, DQ-2… theo thứ tự. Lab 4 cần ít nhất một mục cho lỗi nặng nhất của tuần 48.
> Skill 3 nháp, nhóm duyệt. Mỗi lần "vì sao" dẫn một dữ kiện trong danh sách, ví dụ "(D2)". Thiếu dữ kiện thì dừng và ghi **Cần hỏi thêm:**, không bịa.
> Nhánh xương cá chọn một trong: con người, quy trình, hệ thống, dữ liệu đầu vào, đo lường, môi trường.
> Owner là chức danh nghiệp vụ trong `references/owners.md`, không phải Data Engineering hay IT.

### DQ-1 · 18 chuyến ghi nhận trễ tuần 48 (chiều Kịp thời)

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | Chưa có quy tắc chính thức theo dõi kịp thời ghi nhận |
| Phát hiện lúc, bởi | 2026-11-30 07:00, bởi profile.py |
| Mức độ | 2 |
| Owner | Giám đốc Vận hành |
| SLA | 24 giờ khoanh vùng |
| Ảnh hưởng | Báo cáo doanh thu theo ngày bị lệch; mô hình chấm điểm tài xế thiếu dữ liệu trong khoảng thời gian trễ |
| Trạng thái | Đã có quy tắc mới; chờ triển khai cảnh báo tự động |

**Dữ kiện:** D1–D4 dưới đây.

- D1: profile.py phát hiện 18 dòng có ghi_nhan_luc - ket_thuc_luc > 2 giờ trong tập dữ liệu tuần 48 (23–29/11/2026).
- D2: Độ trễ dao động 26–48 giờ; không có dòng nào bị từ chối hay cảnh báo khi nạp vào kho.
- D3: Hệ thống thu thập không có kiểm tra kịp thời tại bước nạp dữ liệu.
- D4: Không tìm thấy quy tắc nào trong tài liệu kỹ thuật hiện hành quy định ngưỡng thời gian ghi nhận.

**5 lần vì sao**

1. Tại sao 18 chuyến vào kho với ghi_nhan_luc trễ 26–48 giờ? → Vì hệ thống thu thập không từ chối hay gắn cờ bản ghi khi ghi_nhan_luc cách ket_thuc_luc quá lâu (D2).
2. Tại sao hệ thống thu thập không từ chối bản ghi trễ? → Vì không có quy tắc kiểm tra kịp thời nào được cài đặt tại bước nạp (D3).
3. Tại sao không có quy tắc kiểm tra kịp thời? → Vì chưa có tài liệu kỹ thuật hay hợp đồng SLA nào định nghĩa ngưỡng chấp nhận cho ghi_nhan_luc (D4).
4. Tại sao ngưỡng chưa được định nghĩa? → Vì quy trình thiết kế pipeline ban đầu chỉ tập trung kiểm tra tính đầy đủ và hợp lệ định dạng, bỏ qua chiều Kịp thời (D4).
5. Tại sao chiều Kịp thời bị bỏ qua? → Vì chưa có quy trình review định kỳ kiểm tra toàn bộ sáu chiều chất lượng khi thiết kế quy tắc pipeline (D4).

**Nguyên nhân gốc:** Chưa có quy tắc theo dõi kịp thời (ghi_nhan_luc) trong pipeline thu thập · **Nhánh xương cá:** quy trình

**Sửa ở nguồn:** Thêm cảnh báo tự động tại bước nạp khi ghi_nhan_luc - ket_thuc_luc > 2 giờ · **Quy tắc mới:** `ghi_nhan_luc <= ket_thuc_luc + 2 giờ` trên chuyến hoàn thành · **Cần hỏi thêm:** Ngưỡng 2 giờ cần Giám đốc Vận hành xác nhận chính thức trước khi đưa vào hợp đồng SLA.
