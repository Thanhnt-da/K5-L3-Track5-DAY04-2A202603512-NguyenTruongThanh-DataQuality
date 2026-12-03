# Lineage cấp cột · pipeline doanh thu và đặc trưng tài xế · Nhóm Zephyrus

> Mốc: trước buổi Ngày 5. Đọc bốn file `du-lieu/sql/01…04_*.sql` và chạy `python3 scripts/chay_pipeline.py` để xem các bảng phía sau.
> Mỗi dòng là **một cạnh**: cột đích lấy giá trị (hoặc bị ảnh hưởng) từ một cột nguồn. Viết cột dạng `bang.cot`, đúng tên trong pipeline.
> Loại và kiểu con theo OpenLineage (column lineage facet):
>
> - `DIRECT`: giá trị cột đích tính từ cột nguồn. Kiểu con `IDENTITY` (chép nguyên), `TRANSFORMATION` (biến đổi từng dòng), `AGGREGATION` (gộp nhiều dòng: SUM, AVG, COUNT, MAX).
> - `INDIRECT`: cột nguồn không vào giá trị nhưng quyết định dòng nào có mặt hoặc nhóm thế nào. Kiểu con `FILTER` (WHERE), `JOIN` (ON), `GROUP_BY`, `SORT`, `WINDOW`, `CONDITIONAL` (CASE WHEN).
>
> Cạnh INDIRECT là cạnh hay bị bỏ sót nhất, và cũng là cạnh làm hỏng báo cáo khi nguồn đổi giá trị. Cần ít nhất 12 cạnh,
> có cạnh tới `doanh_thu_theo_kenh` và `dac_trung_tai_xe`, có ít nhất một cạnh `FILTER`, `JOIN` và `CONDITIONAL`.

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.chuyen_id | chuyen_di.chuyen_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.chuyen_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |

## Phân tích tác động

**Thay đổi:** Ứng dụng thêm giá trị mới hoặc ghi biến thể khác `'hoan_thanh'` trong cột `chuyen_di.trang_thai` cho các chuyến đã hoàn thành.
**Cột hạ nguồn bị ảnh hưởng:** Qua cạnh `INDIRECT / FILTER` ở `01_stg_chuyen_di.sql`, các chuyến có `trang_thai` mới bị loại khỏi `stg_chuyen_di`, làm thiếu số liệu ở `doanh_thu_theo_kenh.so_chuyen` và `doanh_thu_theo_kenh.doanh_thu_vnd`. Đồng thời qua cạnh `INDIRECT / CONDITIONAL` ở `04_dac_trung_tai_xe.sql`, các chuyến này không khớp `CASE WHEN trang_thai = 'hoan_thanh'` nên bị bỏ qua khi tính `dac_trung_tai_xe.gia_tb_vnd` (và nếu có biến thể của `'huy'` sẽ làm lệch `dac_trung_tai_xe.ty_le_huy`).
**Báo cho:** Trưởng khối Vận hành (owner của `chuyen_di.trang_thai`), Giám đốc Kinh doanh (người dùng dashboard `doanh_thu_theo_kenh`) và Nhóm Khoa học dữ liệu (người vận hành `dac_trung_tai_xe`).
**Chặn, cảnh báo hay cách ly:** Cách ly (quarantine).
**Vì sao:** Cho các dòng có `trang_thai` hợp lệ tiếp tục chạy để báo cáo không bị dừng hoàn toàn, đồng thời tách các dòng chứa giá trị `trang_thai` lạ sang bảng cách ly chờ owner xác nhận và xử lý ở nguồn (chấp nhận tổng doanh thu tạm thiếu phần cách ly cho tới khi xử lý xong, và cần gắn cảnh báo cho người dùng dashboard).

## Chất lượng cho mô hình

> Bước 4 do nhóm Khoa học dữ liệu chạy mỗi thứ Hai để chấm điểm tài xế (xếp chuyến ưu tiên, thưởng tuần).

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** `<chờ đối chiếu kết quả hồ sơ tuần 48 từ Lab 4 để điền bằng chứng cụ thể cho ty_le_huy, gia_tb_vnd, chuyen_cuoi_luc và so_chuyen_dat>`
**Lệch giữa lúc huấn luyện và lúc chạy:** `04_dac_trung_tai_xe.sql` đọc thẳng từ bảng gốc `chuyen_di` thay vì đi qua `stg_chuyen_di`. Nếu quy tắc chuẩn hóa `trang_thai` hoặc kiểm lọc dữ liệu chỉ được áp dụng ở bước 1 (`stg_chuyen_di`) mà bước 4 không dùng chung, đặc trưng `ty_le_huy` và `gia_tb_vnd` lúc huấn luyện (từ dữ liệu tuần trước hoặc luồng đã làm sạch) sẽ khác định nghĩa và phân phối so với lúc chạy thực tế trên bảng gốc, làm sai lệch mô hình chấm điểm tài xế và ảnh hưởng trực tiếp tới xếp chuyến ưu tiên và thưởng tuần.
**Quy tắc nào của nhóm nên chạy trước bước 4:** Các quy tắc kiểm tra `chuyen_di.trang_thai`, `chuyen_di.gia_cuoc_vnd`, `chuyen_di.tai_xe_id`, `chuyen_di.ket_thuc_luc` (`<mã quy tắc: chờ bảng mã DQ-Rxx từ Nhánh A>`).
