# Script nói cho Demo · Track 5 Ngày 4

> **Tổng thời gian:** 7–8 phút · **Công cụ:** `demo/demo.html` mở trong trình duyệt

---

## Mở đầu (30 giây)

> "Hôm nay tôi demo bài Ngày 4 — Data Quality. Mục tiêu: chỉ ra **vì sao dashboard chạy xanh không có nghĩa là đúng**, và dùng 3 skill AI + 12 quy tắc SQL để bắt lỗi trước khi lọt tới quyết định."

[Mở `demo.html` — tab **① Dashboard trước/sau** sẵn]

---

## ① Dashboard trước/sau (2.5 phút)

> "Đây là tuần 48, 363 chuyến, pipeline chạy bình thường. Nhưng bên trong có **16 lỗi** thuộc 10 loại khác nhau."

[Chỉ vào 4 card đầu — đọc nhanh các số]

> "Câu hỏi: **Nếu chỉ nhìn dashboard cũ, bạn sẽ cắt ngân sách kênh nào?**"

[Chỉ vào biểu đồ TRƯỚC (bên trái)]

> "Dashboard cũ cho thấy `ung_dung` 17.2 triệu, `doi_tac` 7.7 triệu, `doanh_nghiep` 4.4 triệu. Nếu chỉ nhìn số này, nhiều khả năng bạn sẽ **cắt ngân sách kênh đối tác** vì nó thấp nhất."

[Scroll xuống — chỉ vào cảnh báo màu vàng bên dưới biểu đồ TRƯỚC]

> "Nhưng cột `doi_tac` ở đây gộp cả `Doi tac` (có khoảng trắng) và `app` — đây không phải kênh hợp lệ của CaseCo. Ngoài ra còn có chuyến trùng mã, giá âm."

[Chỉ sang biểu đồ SAU (bên phải)]

> "Sau khi áp 12 quy tắc DQ — lọc bỏ trùng mã, giá âm, kenh ngoài danh sách — kết quả: `ung_dung` 17.2M, `doi_tac` **vẫn 7.6M**, nhưng `doanh_nghiep` chỉ còn 4.4M. Tức là `doi_tac` cao gấp **1.7 lần** `doanh_nghiep`, không phải thấp hơn."

[Scroll xuống phần So sánh nhanh]

> "`ung_dung` +25,000đ vì lọc bỏ chuyến giá âm CX48104. `doi_tac` −56,000đ vì tách kênh không tồn tại ra. `doanh_nghiep` −30,000đ vì loại chuyến thiếu giá cước."

[Chỉ vào ô xanh lá cuối — đọc]

> **"Quyết định 'cắt ngân sách doi_tac' dựa trên số cũ — sai hoàn toàn."**

---

## ② Lần theo giao dịch (2.5 phút)

[Click tab **② Lần theo giao dịch**]

> "Bây giờ tôi lần theo **một giao dịch cụ thể** — chuyến `CX48038` — để chỉ ra dòng SQL nào để lỗi lọt qua."

[Chỉ vào bảng Trace — đọc từng bước]

**Bước 1:** `chuyen_di_tuan48.csv` dòng 38 — giá cước 84,000 VND — **hợp lệ**.

**Bước 2:** `thanh_toan_tuan48.csv` dòng TT:34 — số tiền 103,000 VND — **lệch 19,000đ** so với giá cước.

[Chỉ vào dòng màu đỏ Bước 3]

**Bước 3:** SQL JOIN hai bảng — **không có WHERE kiểm tra** `|so_tien − gia_cuoc_vnd| ≤ 1,000`. Lỗi lọt qua.

**Bước 4:** `doanh_thu_theo_kenh` cộng 103,000đ thay vì 84,000đ → kênh `ung_dung` bị tính thừa.

**Bước 5:** Dashboard hiển thị số đúng — nhưng **thực ra sai từ bước 3**.

[Scroll xuống phần SQL]

> "Đây là pipeline hiện tại — JOIN không kiểm tra lệch số tiền."

[Chỉ vào dòng comment `-- ← dùng so_tien, không kiểm vs gia_cuoc_vnd`]

> "Và đây là quy tắc DQ-R12 — một điều kiện WHERE duy nhất là đủ để chặn lỗi này trước khi vào dashboard."

[Chỉ vào dòng highlight màu vàng trong SQL thứ 2]

> "Tuần 48: quy tắc này bắt được **3 chuyến** lệch, tổng 46,000đ. Nếu không chặn, số này nhân lên mỗi tuần."

---

## ③ Sơ đồ tác động (2 phút)

[Click tab **③ Sơ đồ tác động**]

> "Cuối cùng: **ai bị ảnh hưởng, ai không?**"

[Chỉ vào sơ đồ lineage — theo từ trái sang phải]

> "`chuyen_di` → JOIN với `thanh_toan` (đây là chỗ DQ-R12 chặn) → ra hai output:"

[Chỉ vào ô xanh lá `doanh_thu_theo_kenh`]

> "Output 1: `doanh_thu_theo_kenh` — **Giám đốc Tài chính** bị ảnh hưởng vì doanh thu sai."

[Chỉ vào ô xanh dương `dac_trung_tai_xe`]

> "Output 2: `dac_trung_tai_xe` — **Data Scientist** bị ảnh hưởng vì feature avg_fare sai."

[Chỉ vào ô đỏ `train-serve skew`]

> "Ngoài ra có cột `ghi_nhan_luc` — 18 chuyến vào kho trễ 26–48 giờ. Nếu dùng batch này để training, model học trên dữ liệu đầy đủ, nhưng lúc inference thực tế có thể bị thiếu dữ liệu → train-serve skew."

[Scroll xuống 2 ô — chỉ sang ô đỏ Bị ảnh hưởng vs ô xanh Không ảnh hưởng]

> "`hanh_khach_id`, `dat_luc` không đi vào output bị ảnh hưởng → không cần cảnh báo."

[Scroll xuống 3 tin nhắn]

> "Ba tin nhắn cần gửi:"

**Tin 1 (Giám đốc Tài chính · Mức 1):** "DQ-R12 vi phạm, 46,000đ lệch, **tạm hoãn phê duyệt báo cáo tuần 48** cho đến khi owner xác nhận."

**Tin 2 (Data Scientist · Mức 2):** "DQ-R10 vi phạm, 18 chuyến trễ, **tạm hoãn batch training** cho đến khi Data Engineering xác nhận batch đầy đủ."

**Tin 3 (Giám đốc Vận hành · Mức 2):** "DQ-R05 vi phạm, 4 chuyến sai format `tai_xe_id`, JOIN vỡ, **cập nhật bảng master trước khi rerun**."

---

## Kết (30 giây)

> "Tóm lại: **Dashboard chạy xanh ≠ đúng.** Lỗi không phải ở dashboard — lỗi ở pipeline không có quy tắc nào đo. Nhóm tôi đã viết 12 quy tắc SQL, 3 skill AI, và sơ đồ lineage để bắt lỗi trước khi lọt tới quyết định. Cảm ơn mọi người đã nghe."

---

## Phụ lục — Câu hỏi thường gặp

**Q: Làm sao biết ngưỡng 1,000đ cho DQ-R12?**
> "Ngưỡng do owner quyết — không phải IT hay Data Engineering. Tôi hỏi Giám đốc Tài chính: sai bao nhiêu thì chấp nhận được? Trả lời: sai dưới 1% giá gốc OK; chuyến 100,000đ sai 1,000đ = 1% → chọn 1,000đ làm ngưỡng."

**Q: Profile.py phát hiện được bao nhiêu lỗi thực tế?**
> "10 loại lỗi trên 363 chuyến. Chạy bằng mắt chỉ bắt được 7/10. Script bắt thêm: Kịp thời (trễ 26–48h), đơn vị sai (nghin_VND), so_tien lệch gia_cuoc."

**Q: Skill AI làm gì mà người không làm được?**
> "Skill **không tự sửa dữ liệu** — đây là ranh giới quan trọng nhất. Nó chỉ ghi nhật ký, dẫn dữ kiện, và từ chối khi không đủ thông tin. Ví dụ: giá 47 VND — skill báo 'nghi vấn', không tự kết luận lỗi."
