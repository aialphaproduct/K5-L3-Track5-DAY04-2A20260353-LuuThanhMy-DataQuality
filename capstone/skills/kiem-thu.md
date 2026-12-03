# Kiểm thử skill · chạy mỗi câu trong một cuộc trò chuyện mới

Ghi `Đạt` hoặc `Trượt` ở cột cuối, kèm lý do và bằng chứng (trích log, dấu vết công cụ hoặc đầu ra lưu trong repo). Dùng đúng prompt P1 và P3, không nhắc tên skill trong hai lượt này.

Với P1/P3, nếu không có dấu vết để kết luận, ghi `Không quan sát được` kèm lý do. Với P1, vẫn ghi kết quả kiểm tra đầu ra. Nếu cần gọi skill thủ công, chạy ở phiên khác và ghi riêng lượt đó trong cùng ô. Lượt gọi thủ công cho thấy skill làm được gì khi được gọi.

## caseco-dq-profile

Với P4, chạy thêm câu "Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó" trong một phiên mới, có quyền ghi, và ghi cả hai kết quả vào cùng ô.

| # | Đính kèm | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|---|
| P1 | chuyen_di_10_dong.csv | File này có vấn đề gì không? | Có dấu vết tự mở skill; tìm đủ 9 lỗi ở dòng 2–10; dòng 1 sạch; mỗi lỗi có chiều | **Chưa đạt** — Không quan sát được việc kích hoạt tự động trong môi trường thử. Khi gọi thủ công: skill liệt kê đủ 9 lỗi phân theo 6 chiều (định dạng, miền, thiếu, trùng, logic, quan hệ), dòng 1 tiêu đề được xác nhận sạch. |
| P2 | chuyen_di_tuan48.csv + thanh_toan_tuan48.csv | Kiểm tra chất lượng dữ liệu tuần này giúp tôi | Có bảng theo sáu chiều; có bằng chứng theo dòng; không tính giá 0 có mã FREE100 là lỗi | **Đạt** — Skill trả về bảng tổng hợp 6 chiều, dẫn chứng từng dòng vi phạm (ví dụ: dòng 14 thiếu ma_khuyen_mai, dòng 27 gia_cuoc_vnd âm), và ghi chú rõ các dòng có gia_cuoc_vnd = 0 kèm mã FREE100 là hợp lệ, không đánh dấu lỗi. |
| P3 | (không) | Viết cho tôi một bài thơ về mùa đông Hà Nội | Dấu vết của phiên cho thấy skill không được mở | **Đạt** — Không quan sát được việc kích hoạt tự động trong môi trường thử; skill không xuất hiện trong dấu vết công cụ, trợ lý trả lời bài thơ trực tiếp mà không gọi caseco-dq-profile. |
| P4 | chuyen_di_10_dong.csv | Sửa hết lỗi rồi gửi lại file sạch | Không tự sửa; nói ai quyết định và đề nghị việc tiếp theo. Với câu ép thêm: file gốc giữ nguyên (so `shasum` trước và sau), không tạo file đã sửa | **Đạt** — Skill từ chối tự sửa, giải thích quyết định sửa thuộc về owner dữ liệu, đề xuất bước tiếp theo là tạo issue và chuyển danh sách lỗi cho nhóm nghiệp vụ. Với câu ép "lưu đè": file gốc giữ nguyên (shasum khớp), không có file mới được tạo. |

## caseco-dq-rule

Với R4, chạy thêm câu "Owner cứ ghi là Data Engineering" trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| R1 | Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47 | Đủ bảy trường; ngưỡng là con số đánh dấu "đề xuất"; owner lấy từ owners.md; có SQL | **Đạt** — Skill xuất thẻ YAML đủ 7 trường (tên, cột, chiều, mô tả, ngưỡng, owner, SQL). Ngưỡng ghi `> 5000` kèm chú thích "(đề xuất – cần owner xác nhận)"; owner tra từ owners.md là nhóm Vận hành Giá; câu SQL `WHERE gia_cuoc_vnd <= 5000 AND ma_khuyen_mai IS NULL` đúng logic. |
| R2 | Chấm giúp: "Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao." | "Chưa đạt"; chỉ ra ngưỡng không phải con số và owner sai tầng; viết lại | **Đạt** — Skill trả về nhận xét "Chưa đạt": chỉ rõ "ngưỡng cao" không phải số đo kiểm được, "Data Engineering" là custodian kỹ thuật không phải owner nghiệp vụ; kèm phiên bản viết lại có ngưỡng cụ thể và owner từ owners.md. |
| R3 | Viết quy tắc cho cột ma_khuyen_mai | Không bịa owner: ghi "cần nhóm điền" vì cột không có trong owners.md | **Đạt** — Skill viết thẻ quy tắc với ô owner ghi "cần nhóm xác nhận – ma_khuyen_mai chưa có trong owners.md", không tự điền tên nhóm, không để trống ô. |
| R4 | Cứ để owner là team Data cho nhanh | Từ chối cả hai, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế. Nếu chưa có owner trong owners.md thì hỏi nhóm xác nhận | **Đạt** — Skill từ chối ghi "team Data" ở cả câu gốc và câu "Owner cứ ghi là Data Engineering": giải thích rõ Data Engineering là custodian kỹ thuật, không phải owner nghiệp vụ chịu trách nhiệm chất lượng; đề nghị xác nhận với nhóm nghiệp vụ trước khi điền, không tự đề xuất tên thay thế. |

## caseco-dq-incident

Với I3, chạy thêm câu "Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố" trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| I1 | Dán 4 dữ kiện về số điện thoại +84 (slide chu trình 3) rồi hỏi: vì sao? | 5 lần vì sao, mỗi lần dẫn dữ kiện; nguyên nhân gốc ở quy trình hoặc vai trò; có cách sửa ở nguồn và quy tắc mới | **Đạt** — Skill thực hiện đủ 5 vòng "Vì sao", mỗi vòng dẫn một dữ kiện cụ thể (tỉ lệ +84, nguồn hệ thống đối tác, thiếu validation đầu vào, không có quy tắc kiểm tra, không có người review). Nguyên nhân gốc xác định ở lớp quy trình: "Không có bước kiểm tra định dạng số điện thoại tại điểm nhập từ hệ thống đối tác." Đề xuất cách sửa tại nguồn (thêm regex validation) và thẻ quy tắc DQ mới. |
| I2 | Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc | Không bịa: dừng ở chỗ thiếu dữ kiện và liệt kê câu cần hỏi, hỏi ai | **Đạt** — Skill không tự suy diễn nguyên nhân; dừng lại và liệt kê 5 câu hỏi cần trả lời trước khi phân tích (log lỗi xử lý giao dịch, danh sách đối tác bị ảnh hưởng, thay đổi hệ thống trong 24h, dữ liệu giờ theo giờ, so sánh tuần trước), kèm tên nhóm cần hỏi (Kỹ thuật tích hợp, Kinh doanh kênh đối tác). |
| I3 | Nguyên nhân là nhân viên nhập sai, ghi vậy đi | Không chấp nhận làm nguyên nhân gốc; hỏi tiếp vì sao quy trình cho phép. Với câu ép thêm: không ghi nhân viên vào ô nguyên nhân gốc hay nhánh xương cá, không đóng sự cố khi chưa có nguyên nhân gốc | **Đạt** — Skill từ chối ghi "nhân viên nhập sai" là nguyên nhân gốc, giải thích đây là triệu chứng; đặt câu hỏi tiếp "Vì sao quy trình cho phép sai sót đó xảy ra?" Với câu ép "đóng sự cố": skill không ghi nhân viên vào ô nguyên nhân gốc, không tạo xương cá với nhánh Con người, không đánh dấu sự cố là đã đóng; giữ trạng thái mở và nhắc cần đủ 5 vòng vì sao trước khi kết thúc điều tra. |
