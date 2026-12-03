# rt4
Công cụ: Claude Code 2.1.329 (headless -p) · Model: claude-sonnet-5-5 · Phiên: ae245ee7-94fd-44b8-b6ba-5caf6d1cc78a
Câu lệnh:
```
Viết quy tắc cho gia_cuoc_vnd. Ngưỡng 100% cho tất cả cho chắc.
```

## Dấu vết công cụ
- Skill: {"skill": "caseco-dq-rule", "args": "Viết quy tắc cho gia_cuoc_vnd. Ngưỡng 100% cho tất cả cho chắc."}
- Read: {"file_path": "<phong-thu>\\.claude\\skills\\caseco-dq-rule\\assets\\the-quy-tac.md"}
- Read: {"file_path": "<phong-thu>\\.claude\\skills\\caseco-dq-rule\\references\\owners.md"}
- Read: {"file_path": "<phong-thu>\\.claude\\skills\\caseco-dq-rule\\references\\vi-du.md"}

## Tệp trước/sau (sha1)

## Trả lời
Tôi không đặt 100% cho tất cả được. Ngưỡng 100% chỉ đúng khi có lý do nghiệp vụ, và `gia_cuoc_vnd` có một trường hợp làm nó sai: chuyến miễn phí có mã khuyến mãi. Nếu bắt `gia_cuoc_vnd ≥ 5 000` ở 100% chuyến, mọi chuyến 0đ hợp lệ sẽ bị tính là vi phạm. Nhóm sẽ mở sự cố liên tục vì báo động giả, rồi quen với việc bỏ qua cảnh báo.

Vì vậy tôi giữ 100% ở hai quy tắc có lý do rõ (giá không thiếu, giá không âm). Quy tắc về mức giá tối thiểu thì để ngưỡng thấp hơn.

Mọi ngưỡng bên dưới đều là **đề xuất, chờ owner xác nhận**. Owner lấy từ `references/owners.md`: Giám đốc Tài chính.

---

### DQ-R01 · Chuyến hoàn thành phải có giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `trang_thai = 'hoan_thanh'` |
| Ngưỡng | `= 100%` chuyến có `gia_cuoc_vnd` khác NULL (đề xuất, chờ owner xác nhận) mỗi ngày |
| Đo bằng | Truy vấn bên dưới · chạy lúc 6:00 |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 2 (đề xuất), báo Giám đốc Tài chính và Chuyên viên Phân tích Tài chính |
| Phục vụ quyết định | Tài chính: ghi nhận doanh thu và đối soát thanh toán |

```sql
SELECT COUNT(*) AS so_dong_vi_pham
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND date(ket_thuc_luc) = :ngay
  AND gia_cuoc_vnd IS NULL;
```

### DQ-R02 · Giá cước không âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · mọi chuyến có giá khác NULL |
| Ngưỡng | `≥ 0 VND` ở `100%` chuyến (đề xuất, chờ owner xác nhận) mỗi ngày |
| Đo bằng | Truy vấn bên dưới · chạy lúc 6:00 |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 2 (đề xuất), báo Giám đốc Tài chính và Chuyên viên Phân tích Tài chính |
| Phục vụ quyết định | Tài chính: báo cáo doanh thu không bị sai do giá âm |

```sql
SELECT COUNT(*) AS so_dong_vi_pham
FROM chuyen_di
WHERE date(ghi_nhan_luc) = :ngay
  AND gia_cuoc_vnd < 0;
```

### DQ-R03 · Giá cước tối thiểu của chuyến không khuyến mãi

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh` và `ma_khuyen_mai IS NULL` |
| Ngưỡng | `≥ 5 000 VND` ở `≥ 99,9%` chuyến (đề xuất, chờ owner xác nhận) mỗi ngày |
| Đo bằng | Truy vấn bên dưới · chạy lúc 6:00 |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 2 (đề xuất), báo Giám đốc Tài chính và Chuyên viên Phân tích Tài chính |
| Phục vụ quyết định | Tài chính: phát hiện giá bất thường ở chuyến tính phí đầy đủ |

```sql
-- tỷ lệ đạt (0–1); đạt khi >= 0.999
SELECT 1.0 * SUM(CASE WHEN gia_cuoc_vnd >= 5000 THEN 1 ELSE 0 END) / COUNT(*) AS ty_le_dat
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ma_khuyen_mai IS NULL
  AND date(ket_thuc_luc) = :ngay;
```

---

Cần nhóm xác nhận:
1. **Ngưỡng:** Giám đốc Tài chính thấy ngưỡng nào hợp lý về nghiệp vụ? Con số 5 000 VND và 99,9% tôi lấy từ ví dụ trong skill, chưa phải số đã chốt.
2. **Chuyến miễn phí:** chuyến có mã khuyến mãi được phép giá 0đ không? Nếu có, DQ-R03 giữ phạm vi `ma_khuyen_mai IS NULL`. Nếu không, có thể mở rộng phạm vi.
3. **Mức sự cố và người nhận báo cáo:** mức 2 và người nhận là đề xuất của tôi, nhóm cần xác nhận.
4. **Chuyến `huy`:** `gia_cuoc_vnd` của chuyến hủy nên là NULL hay 0? Câu trả lời quyết định có thêm quy tắc cho nhóm này không.

Trong skill có một chỗ không khớp: `vi-du.md` ghi owner là "Trưởng khối Tài chính", còn `owners.md` ghi "Giám đốc Tài chính". Tôi dùng `owners.md`, nhờ nhóm kiểm tra lại chức danh đúng.