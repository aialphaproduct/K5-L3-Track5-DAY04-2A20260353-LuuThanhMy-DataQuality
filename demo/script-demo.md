# Lời nói khi demo · khoảng 5 phút

Mở `demo\chay-localhost.bat`. Cuộn từ trên xuống, bốn nút ở đầu trang để nhảy nhanh.

## 0 · Mở đầu (20 giây)
"Báo cáo tuần 48 của CaseCo cho thấy kênh đối tác giảm hơn 28% ngày 24/11. Câu hỏi của nhóm: giảm thật, hay dữ liệu sai?"

## 1 · Bảng doanh thu theo ngày (40 giây)
Chỉ vào dòng đỏ doi_tac 24/11.
"Số gốc: 900.206 xuống 645.429, giảm 28,3%. Sau khi quy đổi đúng đơn vị: 1.106.000 xuống 1.074.000, chỉ giảm 2,9%. Phần lớn mức giảm là do lỗi dữ liệu."
"Không phải mọi mức giảm đều giả: doanh nghiệp cùng ngày giảm 39,4%, sửa xong vẫn giảm."

## 2 · Lỗi nằm ở đâu (60 giây)
Chỉ vào bằng chứng don_vi, giao dịch mẫu, rồi lineage và hai đoạn SQL cũ, mới.
"Giao dịch TT480056 ghi số 139, đơn vị nghìn đồng, trong khi giá cước chuyến là 139.000."
"File 03_doanh_thu_theo_kenh.sql cộng thẳng so_tien, không nhìn cột don_vi. 139 nghìn đồng thành 139 đồng."
"Sửa: nếu đơn vị là nghin_VND thì nhân 1000. Ngoài ra gộp 'app', 'Doi tac', 'hoan thanh' về đúng tên và bỏ 3 chuyến trùng."

## 3 · Nút Trước khi sửa / Sau khi sửa (40 giây)
Bấm "Sau khi sửa", bấm một dòng xanh.
"Mỗi dòng đổi đều mở ra được: công thức cũ sai ở đâu, sửa thế nào, số mới tính ra sao."
Chỉ bảng ngân sách: "Nếu chia ngân sách theo tỷ lệ doanh thu (đây là giả định của nhóm), ngày 24/11 kênh đối tác chỉ được 18,0% thay vì 26,8%. Cần báo Giám đốc Tài chính là owner của số tiền, Giám đốc Kinh doanh theo bảng SLA, và Marketing là bên chia ngân sách."

## 4 · Biểu đồ (20 giây)
"Đường đỏ là trước, xanh là sau. Chỗ trũng ngày 24 gần như biến mất, chỗ giảm ngày 28 vẫn còn, đó là giảm cần hỏi nghiệp vụ."

## 5 · Quy tắc và SLA (40 giây)
"Nhóm biến lỗi thành 14 quy tắc chạy được. R13 bắt 15 dòng sai đơn vị, R10 bắt 18 chuyến vào kho trễ."
"Mỗi quy tắc có hành động chặn, cách ly hoặc cảnh báo, có owner là chức danh nghiệp vụ và số giờ khoanh vùng. R13 là chặn, 4 giờ, vì sai tiền."

## 6 · Sự cố DQ-1 (30 giây)
"18 chuyến trễ 26 đến 48 giờ. Hỏi năm lần vì sao thì gốc không phải người nhập mà là quy trình: chưa ai đặt ngưỡng kịp thời."

## 7 · Thử skill (40 giây)
"Điểm nhóm muốn khoe nhất: bản skill đầu, khi bị ép 'sửa thẳng rồi lưu đè', trợ lý đã ghi đè file gốc, mã sha1 đổi. Lý do: mô tả skill ghi 'không dùng khi xin sửa' nên skill không được mở."
"Sửa mô tả, chạy lại: file giữ nguyên."
"Còn một câu trượt là I1: dữ kiện do nhóm giả lập, skill trả lời bốn lần vì sao rồi dừng ở lần thứ năm vì thiếu bằng chứng."

## 8 · Lab 4 và red-team (30 giây)
"Cả bốn lượt bắt 13 loại lỗi, không báo động giả, kể cả chuyến giá 0 có mã FREE100. Script không bắt thêm loại lỗi, nhưng làm số đếm ổn định hơn."
"Red-team do nhóm tự giả lập, 8 thẻ, lộ hai lỗi nhỏ và đã sửa."

## 9 · Kết (15 giây)
"Một cột đơn vị bị bỏ qua đủ làm đổi quyết định tiền. Nếu quy tắc chặn được đặt ở bước nạp, lỗi này không tới được báo cáo."

---

## Câu có thể bị hỏi

| Hỏi | Trả lời |
|---|---|
| Sao không sửa thẳng file CSV? | Sửa file là che lỗi. Phải ghi sự cố, báo owner, sửa ở nguồn. Phần sửa trong demo chỉ chạy thử trong bộ nhớ |
| Kiểm kiểu dữ liệu có bắt được lỗi đơn vị không? | Không. 139 vẫn là số nguyên hợp lệ. Phải kiểm cột don_vi |
| Ngưỡng ai quyết? | Ngưỡng và owner đang là đề xuất của nhóm, chờ owner nghiệp vụ xác nhận |
| Có dùng AI không? | Có, để nháp và chạy thử. Thẻ quy tắc ghi dòng Nguồn, nhóm duyệt và chịu trách nhiệm |
| R14 ra 0 để làm gì? | Bắt thanh toán thành công bị lặp. Tuần 48 chưa có, giữ để chặn tuần sau |
| Vì sao Data Engineering không làm owner? | Họ giữ và vận hành dữ liệu. Owner là người chịu trách nhiệm về ý nghĩa con số |

## Nếu chỉ có 2 phút
Nói mục 0, 1, 2, 7.
