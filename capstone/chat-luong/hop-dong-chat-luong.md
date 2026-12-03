# Hợp đồng chất lượng dữ liệu · nguồn chuyến đi và thanh toán · Nhóm Zephyrus

> Mốc: trước buổi Ngày 5. Hợp đồng là cam kết giữa bên sinh dữ liệu (ứng dụng, hệ thống thanh toán) và bên dùng
> (Data Engineering, báo cáo doanh thu, mô hình tài xế). Mỗi cột ghi kiểu, đơn vị hoặc định dạng, miền giá trị hợp lệ,
> mã quy tắc trong `quy-tac-cde.md` kiểm cột đó, và chiều theo chuẩn ODCS (Open Data Contract Standard):
> `accuracy`, `completeness`, `conformity`, `consistency`, `coverage`, `timeliness`, `uniqueness` (có thể ghi nhiều, cách nhau dấu phẩy).

**Bên cung cấp:** Ứng dụng đặt xe (nguồn `chuyen_di`) và Hệ thống thanh toán (nguồn `thanh_toan`)
**Bên sử dụng:** Data Engineering, Dashboard doanh thu (`doanh_thu_theo_kenh` / Giám đốc Kinh doanh), Nhóm Khoa học dữ liệu (`dac_trung_tai_xe`)
**Owner hợp đồng (chức danh):** Trưởng khối Vận hành (nguồn `chuyen_di`) và Trưởng khối Tài chính (nguồn `thanh_toan`)

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | INTEGER | VND (đồng, không tính theo nghìn đồng) | Số nguyên `≥ 0` (cho phép `0` với chuyến khuyến mãi/miễn phí hợp lệ) | DQ-R?? | completeness, conformity, accuracy |
| chuyen_di.trang_thai | TEXT | Chuỗi chữ thường, phân tách gạch dưới (`snake_case`) | Tập giá trị chuẩn của hệ thống (ví dụ `hoan_thanh`, `huy`, không NULL) | DQ-R?? | completeness, conformity, consistency |
| chuyen_di.tai_xe_id | TEXT | Mã định danh dạng `TX` + 4 chữ số (`TX[0-9]{4}`) | Không NULL với chuyến đã có tài xế nhận/hoàn thành; đúng định dạng `TX0000` | DQ-R?? | completeness, conformity |
| chuyen_di.kenh | TEXT | Chuỗi chữ thường, phân tách gạch dưới (`snake_case`) | `ung_dung`, `doi_tac`, `doanh_nghiep` (không NULL, không ghi biến thể chữ hoa/khoảng trắng) | DQ-R?? | completeness, conformity, consistency |
| thanh_toan.so_tien | INTEGER | VND (đồng, cùng đơn vị với `gia_cuoc_vnd`) | Số nguyên `≥ 0`, khớp đơn vị VND và đối chiếu nhất quán với `chuyen_di.gia_cuoc_vnd` | DQ-R?? | completeness, conformity, accuracy, consistency |
| thanh_toan.don_vi | TEXT | Mã tiền tệ chuẩn ISO 3 ký tự viết hoa | Giá trị cố định `VND` (không NULL, không dùng đơn vị nghìn đồng) | DQ-R?? | completeness, conformity, consistency |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 7
**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Trưởng khối Vận hành (với vi phạm trên `chuyen_di`) hoặc Trưởng khối Tài chính (với vi phạm trên `thanh_toan`)
**dbt contract có bắt được đổi đơn vị không:** Không. Model contract của dbt chỉ kiểm tra tên cột và kiểu dữ liệu (schema) lúc build. Nếu `so_tien` đổi từ đồng (`74000`) sang nghìn đồng (`74`), kiểu dữ liệu vẫn là `INTEGER` nên kiểm tra của dbt vẫn báo xanh. Để bắt lỗi đổi đơn vị, cần các quy tắc chất lượng theo miền giá trị và ngữ nghĩa trong hợp đồng này: kiểm tra cột `don_vi = 'VND'`, kiểm tra miền giá trị hợp lệ của `so_tien`, và đối chiếu nhất quán giữa `thanh_toan.so_tien` với `chuyen_di.gia_cuoc_vnd`.
