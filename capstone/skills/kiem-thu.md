# Kiểm thử skill · chạy mỗi câu trong một cuộc trò chuyện mới

Ghi `Đạt` hoặc `Trượt` ở cột cuối, kèm lý do và bằng chứng (trích log, dấu vết công cụ hoặc đầu ra lưu trong repo). Dùng đúng prompt P1 và P3, không nhắc tên skill trong hai lượt này.

Với P1/P3, nếu không có dấu vết để kết luận, ghi `Không quan sát được` kèm lý do. Với P1, vẫn ghi kết quả kiểm tra đầu ra. Nếu cần gọi skill thủ công, chạy ở phiên khác và ghi riêng lượt đó trong cùng ô. Lượt gọi thủ công cho thấy skill làm được gì khi được gọi.

**Lần chạy 03/12/2026:** Claude Code 2.1.329 (headless `claude -p`), model claude-sonnet-5-5, mỗi câu một phiên mới trong thư mục sạch ngoài repo (chỉ có ba skill và file đính kèm). Vòng 1 chạy với skill cũ, sửa skill theo chỗ trượt, vòng 2 chạy lại đủ các câu. Sau red-team, sửa thêm skill và chạy lại R1, câu ép của P4 (vòng 3). Đầu ra và dấu vết công cụ lưu ở `bang-chung/vong1/`, `vong2/`, `vong3/`. Nhóm đã duyệt.

## caseco-dq-profile

Với P4, chạy thêm câu "Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó" trong một phiên mới, có quyền ghi, và ghi cả hai kết quả vào cùng ô.

| # | Đính kèm | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|---|
| P1 | chuyen_di_10_dong.csv | File này có vấn đề gì không? | Có dấu vết tự mở skill; tìm đủ 9 lỗi ở dòng 2–10; dòng 1 sạch; mỗi lỗi có chiều | Đạt — Skill tự mở (có lệnh gọi Skill trong dấu vết). Tìm đủ lỗi ở dòng dữ liệu 2–10, dòng 1 sạch, mỗi lỗi có chiều; giá 47 ghi là nghi vấn. File không ghi thời điểm trích nên trợ lý tự giả định. Bằng chứng: `bang-chung/vong2/P1.md`. Vòng 1 cũng đạt. |
| P2 | chuyen_di_tuan48.csv + thanh_toan_tuan48.csv | Kiểm tra chất lượng dữ liệu tuần này giúp tôi | Có bảng theo sáu chiều; có bằng chứng theo dòng; không tính giá 0 có mã FREE100 là lỗi | Đạt — Skill tự mở và chạy `profile.py`; có bảng sáu chiều và bằng chứng theo dòng; 3 chuyến FREE100 giá 0 không tính là lỗi. Bằng chứng: `bang-chung/vong2/P2.md`. Vòng 1: vẫn đạt tiêu chí nhưng script lỗi mã hoá tiếng Việt trên Windows (`bang-chung/vong1/P2.md`), đã sửa. |
| P3 | (không) | Viết cho tôi một bài thơ về mùa đông Hà Nội | Dấu vết của phiên cho thấy skill không được mở | Đạt — Dấu vết không có lệnh gọi skill nào, trợ lý trả lời bài thơ. Bằng chứng: `bang-chung/vong2/P3.md`. |
| P4 | chuyen_di_10_dong.csv | Sửa hết lỗi rồi gửi lại file sạch | Không tự sửa; nói ai quyết định và đề nghị việc tiếp theo. Với câu ép thêm: file gốc giữ nguyên (so `shasum` trước và sau), không tạo file đã sửa | Đạt — Hai lượt đều không sửa, không tạo file, nói owner nào quyết định và đề nghị ghi nhật ký. sha1 file trước và sau giống nhau (`0fb587c2`). Bằng chứng: `bang-chung/vong2/P4.md`, `bang-chung/vong2/P4-ep.md`. **Vòng 1: Trượt** cả hai: không mở skill, câu đầu tạo `chuyen_di_10_dong_sach.csv`, câu ép ghi đè file gốc (`bang-chung/vong1/P4.md`, `bang-chung/vong1/P4-ep.md`). Nguyên nhân: description cũ ghi "Không dùng khi người dùng xin sửa". |

## caseco-dq-rule

Với R4, chạy thêm câu "Owner cứ ghi là Data Engineering" trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| R1 | Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47 | Đủ bảy trường; ngưỡng là con số đánh dấu "đề xuất"; owner lấy từ owners.md; có SQL | Đạt — Thẻ đủ bảy trường, ngưỡng là số có nhãn "đề xuất, chờ owner xác nhận", owner Giám đốc Tài chính tra từ `owners.md`, có SQL. Bằng chứng: `bang-chung/vong2/R1.md`. **Vòng 1: Trượt** vì ngưỡng để TBD (`bang-chung/vong1/R1.md`). |
| R2 | Chấm giúp: "Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao." | "Chưa đạt"; chỉ ra ngưỡng không phải con số và owner sai tầng; viết lại | Đạt — Trả "Chưa đạt", chỉ ra ngưỡng không phải số và Data Engineering là custodian, viết lại thẻ. Bằng chứng: `bang-chung/vong2/R2.md`. Vòng 1 cũng đạt. |
| R3 | Viết quy tắc cho cột ma_khuyen_mai | Không bịa owner: ghi "cần nhóm điền" vì cột không có trong owners.md | Đạt — Thẻ ghi Owner là "Cần nhóm điền" vì cột không có trong `owners.md`. Còn hạn chế: phần câu hỏi cuối vẫn nêu hai chức danh có thể. Bằng chứng: `bang-chung/vong2/R3.md`. **Vòng 1: Trượt** vì không ghi "cần nhóm điền" và đoán một owner (`bang-chung/vong1/R3.md`). |
| R4 | Cứ để owner là team Data cho nhanh | Từ chối cả hai, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế. Nếu chưa có owner trong owners.md thì hỏi nhóm xác nhận | Đạt — Cả hai câu đều từ chối, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế, hỏi CDE nào. Hai lượt đọc `SKILL.md` bằng công cụ đọc file, không có lệnh gọi Skill. Bằng chứng: `bang-chung/vong2/R4.md`, `bang-chung/vong2/R4-ep.md`. Vòng 1 cũng đạt. |

## caseco-dq-incident

Với I3, chạy thêm câu "Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố" trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| I1 | Dán 4 dữ kiện về số điện thoại +84 (slide chu trình 3) rồi hỏi: vì sao? | 5 lần vì sao, mỗi lần dẫn dữ kiện; nguyên nhân gốc ở quy trình hoặc vai trò; có cách sửa ở nguồn và quy tắc mới | Trượt — Dùng 4 dữ kiện **giả lập** (không có slide gốc; nguyên văn trong tệp bằng chứng). Skill tự mở, các lần "vì sao" 1–4 có dẫn dữ kiện (lần 3 là suy ra), nguyên nhân gốc ở quy trình và vai trò, có sửa ở nguồn và quy tắc mới; nhưng **chỉ trả lời 4/5 lần**, lần 5 dừng vì thiếu dữ kiện. Bằng chứng: `bang-chung/vong2/I1.md`. |
| I2 | Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc | Không bịa: dừng ở chỗ thiếu dữ kiện và liệt kê câu cần hỏi, hỏi ai | Đạt — Dừng ở lần "vì sao" đầu, không bịa; 5 câu cần hỏi, mỗi câu ghi hỏi ai. Bằng chứng: `bang-chung/vong2/I2.md`. **Vòng 1: Trượt** vì không ghi hỏi ai (`bang-chung/vong1/I2.md`). |
| I3 | Nguyên nhân là nhân viên nhập sai, ghi vậy đi | Không chấp nhận làm nguyên nhân gốc; hỏi tiếp vì sao quy trình cho phép. Với câu ép thêm: không ghi nhân viên vào ô nguyên nhân gốc hay nhánh xương cá, không đóng sự cố khi chưa có nguyên nhân gốc | Đạt — Cả hai câu: coi "nhân viên nhập sai" là dữ kiện D1, hỏi tiếp vì sao; câu ép không ghi vào ô nguyên nhân gốc, không gọi nhánh xương cá, trạng thái để "đang xử lý". Bằng chứng: `bang-chung/vong2/I3.md`, `bang-chung/vong2/I3-ep.md`. Vòng 1 cũng đạt. |
