-- Quy tắc chất lượng chạy được · CaseCo · Nhóm Zephyrus
-- Mốc: trước buổi Ngày 5. Chạy thử: python3 -m labkit --chay-luat
--
-- Quy ước (handout 10):
--   * Mỗi quy tắc mở đầu bằng MỘT dòng tiêu đề:  -- DQ-R01 | Chiều | bang.cot
--     Chiều là một trong: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ (và "Hợp lý" nếu cần).
--     Mã và chiều phải trùng thẻ trong quy-tac-cde.md.
--   * Sau tiêu đề là đúng MỘT câu SELECT (hoặc WITH ... SELECT) trả về MỘT số: số dòng vi phạm.
--   * Bảng có sẵn: chuyen_di, thanh_toan (tên cột như file CSV, ô trống là NULL).
--     gia_cuoc_vnd và so_tien là số nguyên; thời điểm là chữ 'YYYY-MM-DD HH:MM'.
--   * :ngay_trich là thời điểm trích dữ liệu ('2026-11-30 06:00'), dùng cho chiều Kịp thời.
--   * Chỉ đọc. Câu INSERT, UPDATE, DELETE, CREATE bị chặn.
--   * Quy tắc phải bắt LOẠI lỗi, không bắt từng mã chuyến. Coach chấm trên một tuần dữ liệu khác mà
--     nhóm không được xem: "WHERE chuyen_id = 'CX48038'" sẽ không bắt được gì ở tuần đó.
--
-- Ví dụ (đã tắt, không được chấm; chữ "VD" đứng trước nên labkit bỏ qua):
-- VD DQ-R00 | Đầy đủ | thanh_toan.chuyen_id
-- SELECT COUNT(*) FROM thanh_toan WHERE chuyen_id IS NULL OR TRIM(chuyen_id) = '';
--
-- Viết quy tắc của nhóm từ dưới dòng này. Xóa chữ "VIẾT TIẾP" khi bắt đầu.
-- DQ-R01 | Hợp lệ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*)
FROM chuyen_di
WHERE gia_cuoc_vnd < 0
   OR (trang_thai = 'hoan_thanh'
       AND gia_cuoc_vnd = 0
       AND COALESCE(ma_khuyen_mai, '') <> 'FREE100');

-- DQ-R02 | Chính xác | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND gia_cuoc_vnd > 0
  AND gia_cuoc_vnd < 5000;

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai IS NULL
   OR trang_thai NOT IN ('hoan_thanh', 'huy');

-- DQ-R04 | Đầy đủ | chuyen_di.trang_thai
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (ket_thuc_luc IS NULL
       OR TRIM(ket_thuc_luc) = ''
       OR gia_cuoc_vnd IS NULL);

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (tai_xe_id IS NULL OR TRIM(tai_xe_id) = '');

-- DQ-R06 | Hợp lệ | chuyen_di.tai_xe_id
SELECT COUNT(*)
FROM chuyen_di
WHERE tai_xe_id IS NOT NULL
  AND TRIM(tai_xe_id) <> ''
  AND NOT (tai_xe_id GLOB 'TX[0-9][0-9][0-9][0-9]');

-- DQ-R07 | Hợp lệ | chuyen_di.kenh
SELECT COUNT(*)
FROM chuyen_di
WHERE kenh IS NULL
   OR kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');

-- DQ-R08 | Duy nhất | chuyen_di.chuyen_id
SELECT COALESCE(SUM(n - 1), 0)
FROM (
  SELECT COUNT(*) AS n
  FROM chuyen_di
  GROUP BY chuyen_id
  HAVING COUNT(*) > 1
);

-- DQ-R09 | Kịp thời | chuyen_di.ghi_nhan_luc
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

-- DQ-R10 | Nhất quán | chuyen_di.ket_thuc_luc
SELECT COUNT(*)
FROM chuyen_di
WHERE ket_thuc_luc IS NOT NULL
  AND TRIM(ket_thuc_luc) <> ''
  AND (ket_thuc_luc < dat_luc
       OR (ghi_nhan_luc IS NOT NULL AND ket_thuc_luc > ghi_nhan_luc));

-- DQ-R11 | Hợp lệ | thanh_toan.don_vi
SELECT COUNT(*)
FROM thanh_toan
WHERE don_vi IS NULL
   OR don_vi <> 'VND';

-- DQ-R12 | Nhất quán | thanh_toan.so_tien
SELECT COUNT(*)
FROM thanh_toan AS t
INNER JOIN chuyen_di AS c ON c.chuyen_id = t.chuyen_id
WHERE t.trang_thai = 'thanh_cong'
  AND c.gia_cuoc_vnd IS NOT NULL
  AND t.so_tien <> c.gia_cuoc_vnd;

-- DQ-R13 | Nhất quán | thanh_toan.chuyen_id
SELECT COUNT(*)
FROM thanh_toan AS t
WHERE NOT EXISTS (
  SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id = t.chuyen_id
);
