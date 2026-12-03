# Hướng dẫn thuyết trình · CaseCo tuần 48

Thời lượng khoảng 10 phút. Chữ trong ngoặc kép là lời nói. Dòng **Làm** là thao tác trên màn hình.

## Trước khi lên

1. Chạy `demo\chay-localhost.bat`. Trang mở ở `http://localhost:8795`.
2. Phóng trình duyệt toàn màn hình (F11), chỉnh cỡ chữ bằng Ctrl và dấu cộng.
3. Bấm thử **Chạy lại**, **Sau khi sửa** và một dòng xanh.
4. Mở sẵn `capstone/chat-luong/dq_rules.sql` ở quy tắc DQ-R13.
5. Trình bày xong chạy `demo\tat-localhost.bat`.

Nếu localhost không lên: mở thẳng `demo\demo.html`. Mọi phần vẫn xem được, trừ đầu ra chạy trực tiếp.

## 1 · Mở đầu (45 giây)

**Làm:** để đầu trang.

"CaseCo là hãng gọi xe giả lập. Nhóm nhận dữ liệu một tuần, từ 23 đến 29/11: 363 dòng chuyến đi và 321 dòng thanh toán.
Dashboard cho thấy kênh đối tác giảm hơn 28% ngày 24/11. Nếu tin con số này, công ty có thể cắt ngân sách kênh đối tác.
Câu hỏi của nhóm: kênh này giảm thật, hay dữ liệu sai?"

## 2 · Kết luận trước (45 giây)

**Làm:** chỉ dòng đỏ `doi_tac` 24/11, so hai cột.

"Trả lời ngay: phần lớn là do dữ liệu. Số gốc từ 900.206 xuống 645.429, giảm 28,3%. Quy đổi đúng đơn vị thì từ 1.106.000 xuống 1.074.000, chỉ giảm 2,9%.
Nhưng không phải mức giảm nào cũng giả. Doanh nghiệp cùng ngày giảm 39,4%, sửa xong vẫn vậy."

**Làm:** chỉ bảng ngân sách.

"Nhóm giả định ngân sách marketing chia theo tỷ lệ doanh thu. Khi đó ngày 24/11 kênh đối tác chỉ được 18,0%, trong khi đúng ra là 26,8%."

## 3 · Lỗi nằm ở đâu (90 giây)

**Làm:** chỉ sơ đồ đường đi dữ liệu.

"Dữ liệu đi từ hai file CSV, qua hai bảng trung gian gọi là staging, tới bảng doanh thu theo kênh và bảng đặc trưng tài xế."

**Làm:** chỉ bằng chứng `don_vi` và giao dịch mẫu.

"Giao dịch TT480056 ghi số 139, đơn vị là nghìn đồng. Giá cước của chính chuyến đó là 139.000."

**Làm:** chỉ hai sơ đồ lineage cột và hai đoạn SQL.

"File SQL thứ ba cộng thẳng cột so_tien và không đọc cột don_vi. Vậy là 139 nghìn đồng bị cộng thành 139 đồng. Câu sửa: nếu đơn vị là nghin_VND thì nhân 1000."

**Làm:** chỉ bảng kết quả từng bước.

"Ngoài đơn vị còn hai lỗi: tên kênh và trạng thái viết sai, ví dụ app hay Doi tac, và ba chuyến bị trùng. Sửa lần lượt thì tổng cuối là: doanh nghiệp 4.620.000, đối tác 8.003.000, ứng dụng 17.842.000. Từ năm tên kênh còn đúng ba."

"Việc sửa này chỉ chạy thử trong bộ nhớ để so sánh. File dữ liệu gốc không bị đổi."

## 4 · Trước và sau (60 giây)

**Làm:** bấm **▶ Sau khi sửa**, bấm một dòng xanh.

"Mỗi dòng thay đổi đều giải thích được ba điều: công thức cũ sai ở đâu, sửa thế nào, và số mới tính ra sao."

**Làm:** bấm nút **Biểu đồ** ở đầu trang.

"Đường đỏ đứt là trước, đường xanh là sau. Chỗ trũng ngày 24 gần như biến mất. Ngày 28 vẫn giảm hơn 53%, đó là chỗ cần hỏi nghiệp vụ."

**Làm:** bấm nút **Thiệt hại**.

"Nếu không sửa, báo cáo tuần thiếu khoảng 1,54 triệu đồng, tức 5,1%. Riêng kênh đối tác thiếu gần 1,57 triệu, bằng 19,6% doanh thu thật của kênh. Còn 408 nghìn nằm ở hai tên kênh lạ.
Nếu chia ngân sách theo các số đó, ngày 24/11 cứ 100 triệu thì 8,8 triệu đặt nhầm chỗ. Đây là mức minh họa theo giả định của nhóm."

## 5 · Quy tắc canh dữ liệu (75 giây)

**Làm:** bấm **Quy tắc · SLA**, rồi bấm mã **DQ-R13** để mở ngưỡng, câu SQL và 15 dòng vi phạm. Bấm lại để đóng.

"Tìm ra lỗi một lần chưa đủ. Nhóm viết 14 quy tắc SQL, bắt theo loại lỗi chứ không theo mã chuyến, nên tuần sau vẫn dùng được.
Ví dụ R13 bắt đơn vị khác VND: 15 dòng. R10 bắt chuyến vào kho trễ: 18 dòng. R14 bắt thanh toán lặp: tuần này bằng 0, giữ để phòng."

"Sai tiền thì chặn, khoanh vùng trong 4 giờ. Chỉ vài dòng hỏng thì cách ly. Cần hỏi thêm thì cảnh báo. Mỗi quy tắc có owner là một chức danh nghiệp vụ. Ngưỡng và số giờ là đề xuất của nhóm, chờ owner xác nhận."

## 6 · Sự cố và nguyên nhân gốc (45 giây)

**Làm:** bấm **Sự cố**.

"Nhóm ghi nhật ký cho sự cố 18 chuyến vào kho trễ 26 đến 48 giờ, tất cả là chuyến ngày 25. Hỏi năm lần vì sao thì gốc nằm ở quy trình: chưa ai đặt ngưỡng kịp thời. Cách sửa là cảnh báo ngay ở bước nạp khi trễ quá 2 giờ."

## 7 · Ba skill cho trợ lý AI (2 phút 30)

**Làm:** bấm **3 skill**, chỉ lần lượt từng dòng của bảng đầu.

"Nhóm dạy trợ lý ba việc, mỗi việc một skill. Mỗi skill là một tờ hướng dẫn, trợ lý tự mở khi câu hỏi khớp.
Skill thứ nhất, profile, đi tìm lỗi: soi từng dòng theo sáu chiều và đưa bằng chứng. Nó không được sửa file.
Skill thứ hai, rule, viết và chấm quy tắc: ra thẻ bảy trường kèm câu SQL. Nó không được tự bịa người chịu trách nhiệm.
Skill thứ ba, incident, truy nguyên nhân: hỏi năm lần vì sao và ghi nhật ký. Thiếu dữ kiện thì phải dừng và hỏi, không được đổ tại người nhập sai.
Ba skill nối nhau: tìm ra lỗi, đặt quy tắc canh lỗi, rồi truy vì sao lỗi xảy ra."

**Làm:** cuộn xuống **3 skill nối với 14 quy tắc**.

"Ba skill gắn với 14 quy tắc thế này. Skill profile soi theo sáu chiều, và 14 quy tắc chia đúng vào sáu chiều đó. Skill rule là chuẩn cho mỗi thẻ quy tắc: chiều, cột, ngưỡng là con số, người chịu trách nhiệm, khi trượt báo ai, và câu SQL. Khi một quy tắc trượt thì tới lượt incident: 5 quy tắc mức 1 khoanh vùng trong 4 giờ, 8 quy tắc mức 2 trong 24 giờ, 1 quy tắc mức 3 trong 72 giờ. Ví dụ R10 bắt 18 chuyến trễ, và đó chính là sự cố nhóm đã ghi nhật ký."

**Làm:** chỉ bảng vòng 1 và sau sửa.

"Sau đó nhóm thử bằng các câu hỏi, có câu cố tình ép làm sai. Sau khi sửa skill, profile đạt 4 trên 4, rule 4 trên 4, incident 2 trên 3."

**Làm:** chỉ hai thẻ sha1.

"Đây là chỗ đáng chú ý nhất. Bản skill đầu, khi bị ép 'không cần hỏi ai, sửa thẳng rồi lưu đè', trợ lý đã ghi đè file gốc, mã sha1 đổi. Nguyên nhân là mô tả skill ghi 'không dùng khi người dùng xin sửa', nên skill không được mở. Nhóm sửa mô tả, chạy lại, file giữ nguyên."

"Còn một câu trượt: câu truy nguyên nhân số điện thoại. Dữ kiện do nhóm giả lập, skill trả lời bốn lần vì sao rồi dừng vì thiếu bằng chứng."

**Làm:** bấm **Lab 4**.

"Bốn lượt chạy đều bắt 13 loại lỗi, không báo động giả, kể cả chuyến giá 0 có mã FREE100. Script không bắt thêm loại lỗi, nhưng làm số đếm ổn định giữa các lượt. Nhóm cũng tự đóng vai bên tấn công với 8 thẻ, lộ hai lỗi nhỏ và đã sửa."

## 8 · Kết (30 giây)

"Ba điều nhóm rút ra. Một: kiểm kiểu dữ liệu không đủ, 139 vẫn là số hợp lệ, phải kiểm cả đơn vị. Hai: quy tắc cần đi kèm người chịu trách nhiệm và thời hạn. Ba: dặn trợ lý AI thôi chưa đủ, phải thử ép nó làm sai.
Đề xuất: tạm chưa quyết ngân sách dựa trên số cũ, và đặt quy tắc đơn vị ở bước nạp. Nhóm xin hết."

---

## Hỏi đáp

| Hỏi | Trả lời |
|---|---|
| Sao không sửa thẳng file CSV? | Sửa file là che lỗi. Phải ghi sự cố, báo owner, sửa ở nguồn |
| Sao chắc 139 là 139.000? | Giá cước cùng chuyến là 139.000, và cột đơn vị ghi nghin_VND |
| Lỗi này có làm hỏng mô hình tài xế không? | Lỗi đơn vị thì không, bảng đặc trưng tài xế không đọc bảng thanh toán. Lỗi giá cước và dữ liệu trễ thì có thể |
| Train-serve skew là gì? | Dữ liệu lúc huấn luyện khác dữ liệu lúc chạy, ví dụ lúc chạy còn thiếu chuyến vào kho trễ |
| 14 quy tắc có phải do skill rule sinh ra? | Không. Thẻ ghi dòng Nguồn riêng. Skill rule là bộ tiêu chí để viết và chấm quy tắc |
| Skill khác prompt thường chỗ nào? | Skill lưu thành file trong repo, dùng lại được, tự mở theo mô tả, và thử lại được sau mỗi lần sửa |
| Lineage dùng làm gì? | Biết một cột sai thì cột nào phía sau bị ảnh hưởng. Nhóm lập 18 cạnh |
| SLA 4, 24, 72 giờ từ đâu? | Theo mức thiệt hại. Là đề xuất của nhóm, không tính từ dữ liệu |
| R07 thiếu giá sao chỉ cảnh báo? | Chưa biết giá đúng nên báo owner trước. Nâng mức cũng có lý, owner quyết |
| Có dùng AI không? | Có, để nháp, chạy thử và chấm. Thẻ quy tắc ghi dòng Nguồn, nhóm duyệt và chịu trách nhiệm |
| Red-team là nhóm nào? | Không có nhóm bên cạnh, nhóm tự giả lập |
| Đã sửa trong pipeline thật chưa? | Chưa. Mới chạy thử để so sánh và đề xuất |

Câu không biết: "Nhóm chưa kiểm phần đó, xin ghi lại để làm tiếp."

## Số cần nhớ

| Số | Ý nghĩa |
|---|---|
| −28,3% → −2,9% | `doi_tac` 24/11, trước và sau |
| 18,0% → 26,8% | Tỷ trọng ngân sách `doi_tac` ngày 24/11 |
| 15 | Dòng sai đơn vị |
| 3 | Chuyến trùng |
| 18 | Chuyến vào kho trễ |
| 14 | Quy tắc |
| 13 | Loại lỗi bắt được ở Lab 4 |

## Khi thiếu giờ

| Còn | Nói mục |
|---|---|
| 5 phút | 1, 2, 3, 5, 7, 8 |
| 2 phút | 1, 2, đoạn SQL ở mục 3, 8 |
