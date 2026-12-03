# Phiếu săn lỗi · 10 dòng · Chu trình 1 · Nhóm 2A202603532-LuuThanhMy

> File: `du-lieu/chuyen_di_10_dong.csv`. Làm theo cặp trong 8 phút, rồi đổi phiếu với cặp bên cạnh để chấm chéo.
> Mỗi dòng ghi đúng một trong ba chữ: **Lỗi** (chắc chắn sai theo một quy tắc đã biết), **Nghi vấn** (bất thường, cần nghiệp vụ xác nhận), **Sạch**.
> Dòng Lỗi hoặc Nghi vấn ghi một trong sáu chiều: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ. Bằng chứng là cột và giá trị cụ thể, không viết "trông lạ".
> Cột "Phe thấy đau nhất" ghi Marketing, Tài chính hoặc Data Science: lỗi này làm hỏng quyết định của ai.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | — | — | — |
| 2 | CX1002 | Lỗi | Đầy đủ | `gia_cuoc_vnd` rỗng trên chuyến `hoan_thanh` | Tài chính |
| 3 | CX1003 | Lỗi | Hợp lệ | `kenh = 'Doi tac'` có khoảng trắng, ngoài danh sách `{ung_dung, doi_tac, doanh_nghiep}` | Vận hành |
| 4 | CX1004 | Lỗi | Nhất quán | `ket_thuc_luc = 08:05` trước `dat_luc = 08:20` | Vận hành |
| 5 | CX1005 | Nghi vấn | Kịp thời | `ghi_nhan_luc = 2026-11-25 10:15` trễ 73 giờ so với `ket_thuc_luc = 2026-11-22 09:01` | Vận hành |
| 6 | CX1005 | Lỗi | Duy nhất | `chuyen_id = CX1005` trùng với dòng 5 | Tài chính |
| 7 | CX1007 | Lỗi | Chính xác | `gia_cuoc_vnd = 47` — quá nhỏ, có thể ghi nhầm theo nghìn đồng (= 47 000) | Tài chính |
| 8 | CX1008 | Nghi vấn | Duy nhất | `tai_xe_id = TX0023-B` — hậu tố `-B` không khớp mẫu `TX\d{4}`, có thể tài xế đăng ký hai lần | Vận hành |
| 9 | CX1009 | Lỗi | Hợp lệ | `ket_thuc_luc = 2026-12-22 09:05` ở tương lai (tháng 12 thay vì tháng 11) | Vận hành |
| 10 | CX1010 | Lỗi | Hợp lệ | `gia_cuoc_vnd = -45 000` — giá âm không có mã khuyến mãi | Tài chính |

**Cặp chấm chéo là:** Nhóm 2

**Một dòng hai cặp ghi khác nhau, và nhóm chốt thế nào:** CX1007 — nhóm mình ghi Lỗi Chính xác, nhóm bên ghi Nghi vấn; chốt là **Lỗi** vì `gia_cuoc_vnd = 47` không có mã khuyến mãi nên không có lý do nghiệp vụ nào hợp lệ cho giá 47 VND.
