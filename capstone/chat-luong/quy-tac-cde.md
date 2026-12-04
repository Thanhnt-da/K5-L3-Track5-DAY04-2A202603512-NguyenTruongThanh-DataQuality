# Quy tắc chất lượng cho CDE · Nhóm Zephyrus

> **Cuối buổi (phần capstone 2:25–2:45):** dùng skill `caseco-dq-rule` nháp ít nhất hai quy tắc cho mỗi CDE
> `chuyen_di.gia_cuoc_vnd`, `chuyen_di.trang_thai`, `chuyen_di.tai_xe_id`. Nhóm quyết ngưỡng và owner.
> Dòng **Nguồn:** ghi `Nhóm` nếu nhóm tự viết. Nếu dùng AI, ghi tên công cụ thực tế và phần nhóm chỉnh, ví dụ `Codex, nhóm sửa cách đo`. Đây là thói quen minh bạch về đóng góp của AI, dùng lại ở Ngày 13.
>
> **Trước buổi Ngày 5:** thêm thẻ tới ít nhất 12 quy tắc (DQ-R07 trở đi), phủ đủ sáu chiều, có `chuyen_di.kenh`
> và `thanh_toan.so_tien`/`thanh_toan.don_vi`, ít nhất một quy tắc đối chiếu hai bảng. Mỗi thẻ có
> **Hành động khi trượt:** `chặn`, `cảnh báo` hoặc `cách ly`, và một câu SQL cùng mã trong `dq_rules.sql`.
>
> Owner phải trùng `capstone/skills/caseco-dq-rule/references/owners.md`. Ngưỡng là con số.
> "Khi trượt" ghi "Mở sự cố mức 1/2/3, báo <ai>". Cách viết theo `capstone/skills/caseco-dq-rule/assets/the-quy-tac.md`.

### DQ-R01 · Giá cước không âm và không bằng 0 khi thiếu mã miễn phí hợp lệ

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Mọi chuyến không được có `gia_cuoc_vnd < 0`; chuyến `trang_thai = 'hoan_thanh'` không được có `gia_cuoc_vnd = 0` trừ ngoại lệ có `ma_khuyen_mai = 'FREE100'` (loại trừ chuyến `huy`) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R01 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Tổng hợp doanh thu báo cáo theo kênh và đối soát thanh toán không bị âm hoặc hụt do chuyến giá 0 ngoài chương trình khuyến mãi |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** chặn

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE gia_cuoc_vnd < 0
   OR (trang_thai = 'hoan_thanh'
       AND gia_cuoc_vnd = 0
       AND COALESCE(ma_khuyen_mai, '') <> 'FREE100');
```

### DQ-R02 · Giá cước chuyến hoàn thành đúng đơn vị VND (không dưới 5.000 VND)

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Các chuyến `trang_thai = 'hoan_thanh'` có `gia_cuoc_vnd > 0` (loại trừ chuyến `huy` và chuyến miễn phí `gia_cuoc_vnd = 0`) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R02 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Ngăn lỗi đổi đơn vị nghìn đồng làm lệch mạnh doanh thu báo cáo theo kênh và đối soát đối tác |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** chặn

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND gia_cuoc_vnd > 0
  AND gia_cuoc_vnd < 5000;
```

### DQ-R03 · Trạng thái chuyến đi thuộc danh mục hợp lệ

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · Tất cả các dòng chuyến đi trong bảng `chuyen_di` |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R03 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Lọc đúng chuyến `hoan_thanh` ở `01_stg_chuyen_di.sql` để tổng hợp doanh thu báo cáo và tính thưởng tài xế |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** cách ly

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai IS NULL
   OR trang_thai NOT IN ('hoan_thanh', 'huy');
```

### DQ-R04 · Chuyến hoàn thành đủ thời điểm kết thúc và giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.trang_thai` · Các chuyến có `trang_thai = 'hoan_thanh'` trong bảng `chuyen_di`, loại trừ chuyến `trang_thai = 'huy'` (vẫn chấp nhận `gia_cuoc_vnd = 0` với chuyến khuyến mãi `FREE100`) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R04 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2 (SLA khoanh vùng 24 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Theo dõi dashboard vận hành chuyến hoàn thành và đối soát doanh thu cước hằng ngày |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm đổi chiều sang Đầy đủ, sửa SQL về đếm số dòng vi phạm và chốt ngưỡng · **Hành động khi trượt:** cảnh báo

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ket_thuc_luc IS NULL
       OR TRIM(ket_thuc_luc) = ''
       OR gia_cuoc_vnd IS NULL);
```

### DQ-R05 · Chuyến hoàn thành không được thiếu mã tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · Các chuyến có `trang_thai = 'hoan_thanh'` trong bảng `chuyen_di` (loại trừ chuyến `huy`) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R05 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Tính đặc trưng hiệu suất (`dac_trung_tai_xe`) và xét thưởng tài xế hằng tuần |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** cách ly

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (tai_xe_id IS NULL OR TRIM(tai_xe_id) = '');
```

### DQ-R06 · Mã tài xế đúng định dạng chuẩn TX + 4 chữ số

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · Tất cả các dòng có `tai_xe_id` khác rỗng trong bảng `chuyen_di` (bắt mã sai định dạng như hậu tố `-B` gây tách hồ sơ tài xế) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R06 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Gom đúng lịch sử chuyến đi theo từng tài xế trong `dac_trung_tai_xe` cho mô hình chấm điểm và xét thưởng |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** cách ly

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE tai_xe_id IS NOT NULL
  AND TRIM(tai_xe_id) <> ''
  AND NOT (tai_xe_id GLOB 'TX[0-9][0-9][0-9][0-9]');
```
