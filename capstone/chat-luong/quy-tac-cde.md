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

### DQ-R07 · Kênh đặt chuyến thuộc danh mục hợp lệ

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · Tất cả các dòng chuyến đi trong bảng `chuyen_di` |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R07 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2 (SLA khoanh vùng 24 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Phân nhóm doanh thu theo kênh (`doanh_thu_theo_kenh`) cho Giám đốc Kinh doanh và Marketing |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** cách ly

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE kenh IS NULL
   OR kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');
```

### DQ-R08 · Mã chuyến đi là duy nhất trong bảng chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · Tất cả các dòng trong bảng `chuyen_di` (đếm số dòng thừa bị trùng mã chuyến) |
| Ngưỡng | `0 dòng thừa mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R08 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Tránh tính trùng số chuyến và doanh thu trong `doanh_thu_theo_kenh` và `dac_trung_tai_xe` |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** cách ly

```sql
SELECT COALESCE(SUM(n - 1), 0)
FROM (
  SELECT COUNT(*) AS n
  FROM chuyen_di
  GROUP BY chuyen_id
  HAVING COUNT(*) > 1
);
```

### DQ-R09 · Dữ liệu chuyến đi được ghi nhận vào kho đúng hạn (không trễ quá 2 giờ)

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · Tất cả các dòng chuyến đi trong bảng `chuyen_di`: kiểm tra `ghi_nhan_luc > :ngay_trich`, hoặc ghi nhận trễ hơn `2 giờ` so với `ket_thuc_luc` (chuyến `hoan_thanh`) hay so với `dat_luc` (chuyến `huy`) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R09 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2 (SLA khoanh vùng 24 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Bảo đảm báo cáo doanh thu ngày chạy lúc `06:00` không bỏ sót chuyến phát sinh từ hôm trước |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm đồng bộ phạm vi với SQL (tính cả chuyến `huy`) và chốt ngưỡng · **Hành động khi trượt:** cảnh báo

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE ghi_nhan_luc > :ngay_trich
   OR (trang_thai = 'hoan_thanh'
       AND ket_thuc_luc IS NOT NULL
       AND ghi_nhan_luc IS NOT NULL
       AND ket_thuc_luc <= :ngay_trich
       AND (julianday(ghi_nhan_luc) - julianday(ket_thuc_luc)) * 24.0 > 2.0)
   OR (trang_thai = 'huy'
       AND dat_luc IS NOT NULL
       AND ghi_nhan_luc IS NOT NULL
       AND (julianday(ghi_nhan_luc) - julianday(dat_luc)) * 24.0 > 2.0);
```

### DQ-R10 · Thời điểm kết thúc chuyến nhất quán với thời điểm đặt và thời điểm ghi nhận

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · Tất cả các dòng có `ket_thuc_luc` khác rỗng trong bảng `chuyen_di` (loại trừ chuyến `huy` trống `ket_thuc_luc`): kiểm tra `ket_thuc_luc` sớm hơn `dat_luc` hoặc muộn hơn `ghi_nhan_luc` |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R10 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2 (SLA khoanh vùng 24 giờ), báo Trưởng khối Vận hành |
| Phục vụ quyết định | Tính chính xác ngày ghi nhận doanh thu (`date(ket_thuc_luc)`) và đặc trưng thời lượng chuyến trong `dac_trung_tai_xe` |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm đồng bộ điều kiện nhất quán theo skill 1 và chốt ngưỡng · **Hành động khi trượt:** cách ly

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE ket_thuc_luc IS NOT NULL
  AND TRIM(ket_thuc_luc) <> ''
  AND (ket_thuc_luc < dat_luc
       OR (ghi_nhan_luc IS NOT NULL AND ket_thuc_luc > ghi_nhan_luc));
```

### DQ-R11 · Đơn vị tiền tệ thanh toán phải là VND

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · Tất cả các giao dịch trong bảng `thanh_toan` |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R11 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Tài chính |
| Phục vụ quyết định | Ngăn đơn vị lạ (như `nghin_VND`) lọt vào `03_doanh_thu_theo_kenh.sql` làm hụt doanh thu báo cáo |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm chốt ngưỡng và hành động · **Hành động khi trượt:** chặn

```sql
SELECT COUNT(*)
FROM thanh_toan
WHERE don_vi IS NULL
   OR don_vi <> 'VND';
```

### DQ-R12 · Số tiền thanh toán thành công khớp giá cước chuyến đi (đối chiếu hai bảng)

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` · Các giao dịch `thanh_toan.trang_thai = 'thanh_cong'` có chuyến tương ứng trong `chuyen_di` (đối chiếu `thanh_toan.so_tien` với `chuyen_di.gia_cuoc_vnd` theo `chuyen_id`) |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R12 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Tài chính |
| Phục vụ quyết định | Bảo đảm đối soát doanh thu thực thu (`doanh_thu_theo_kenh`) và công nợ đối tác khớp với giá cước chuyến đi |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm tách riêng khỏi lỗi mã chuyến mồ côi và chốt ngưỡng · **Hành động khi trượt:** chặn

```sql
SELECT COUNT(*)
FROM thanh_toan AS t
INNER JOIN chuyen_di AS c ON c.chuyen_id = t.chuyen_id
WHERE t.trang_thai = 'thanh_cong'
  AND c.gia_cuoc_vnd IS NOT NULL
  AND t.so_tien <> c.gia_cuoc_vnd;
```

### DQ-R13 · Giao dịch thanh toán phải tham chiếu tới mã chuyến đi tồn tại (đối chiếu hai bảng)

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.chuyen_id` · Tất cả các giao dịch trong bảng `thanh_toan` đối chiếu khóa ngoại `chuyen_id` sang bảng `chuyen_di` |
| Ngưỡng | `0 dòng vi phạm mỗi ngày` |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R13 · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1 (SLA khoanh vùng 12 giờ), báo Trưởng khối Tài chính |
| Phục vụ quyết định | Phát hiện thanh toán mồ côi không gắn với chuyến đi nào trước khi tổng hợp `doanh_thu_theo_kenh` và đối soát tài chính |

**Nguồn:** Antigravity (Gemini 4 Neon) nháp bằng `caseco-dq-rule`, nhóm tách riêng từ DQ-R12 và chốt ngưỡng · **Hành động khi trượt:** cách ly

Lý do giữ quy tắc dù tuần 48 trả về `0`: trong `03_doanh_thu_theo_kenh.sql`, `stg_thanh_toan` được ghép qua `LEFT JOIN ... ON t.chuyen_id = c.chuyen_id` nên mọi thanh toán mồ côi sẽ rơi khỏi phép `JOIN` và biến mất âm thầm khỏi `doanh_thu_theo_kenh.doanh_thu_vnd`; kết quả `0` ở tuần 48 chỉ cho thấy tuần này sạch lỗi tham chiếu chứ không bảo đảm các tuần sau (hoặc tuần ẩn) không phát sinh, nên quy tắc toàn vẹn khóa ngoại này vẫn cần chạy hằng ngày để chặn rò rỉ doanh thu ngay khi xảy ra.

```sql
SELECT COUNT(*)
FROM thanh_toan AS t
WHERE NOT EXISTS (
  SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id = t.chuyen_id
);
```
