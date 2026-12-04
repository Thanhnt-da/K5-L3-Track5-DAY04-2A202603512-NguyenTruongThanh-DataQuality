# Charter quản trị dữ liệu CaseCo · v0 · Nhóm Zephyrus

> Charter này lớn dần qua 13 ngày. Ngày 4 bắt buộc mục "Lineage và chất lượng dữ liệu" (mốc trước buổi Ngày 5). Mục "Glossary & catalog" chép từ repo Ngày 3. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

- **Owner chương trình chất lượng dữ liệu (chức danh):** Trưởng khối Tài chính (chịu trách nhiệm tổng thể chương trình chất lượng dữ liệu doanh thu, phối hợp cùng Trưởng khối Vận hành là owner các CDE bảng `chuyen_di` theo `capstone/skills/caseco-dq-rule/references/owners.md`).
- **CDE trọng yếu và số quy tắc của mỗi CDE:** Tổng cộng 13 quy tắc phủ đủ 6 chiều trong `capstone/chat-luong/quy-tac-cde.md` và `capstone/chat-luong/dq_rules.sql`: `chuyen_di.gia_cuoc_vnd` (2: DQ-R01, DQ-R02), `chuyen_di.trang_thai` (2: DQ-R03, DQ-R04), `chuyen_di.tai_xe_id` (2: DQ-R05, DQ-R06), `chuyen_di.kenh` (1: DQ-R07), `chuyen_di.chuyen_id` (1: DQ-R08), `chuyen_di.ghi_nhan_luc` (1: DQ-R09), `chuyen_di.ket_thuc_luc` (1: DQ-R10), `thanh_toan.don_vi` (1: DQ-R11), `thanh_toan.so_tien` (1: DQ-R12), `thanh_toan.chuyen_id` (1: DQ-R13).
- **Mức sự cố 1/2/3 và SLA khoanh vùng:** Theo `capstone/chat-luong/sla.csv` và bảng mức độ trong `caseco-dq-incident`: Mức 1 (lỗi tác động trực tiếp quyết định tiền hoặc con người như doanh thu báo cáo, thưởng tài xế) — SLA khoanh vùng **12 giờ**; Mức 2 (lỗi tác động dashboard và báo cáo làm lệch ít) — SLA **24 giờ**; Mức 3 (lỗi ở dòng/cột ít báo cáo dùng) — SLA **48 giờ**.
- **Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao:** 4 quy tắc **chặn** (`DQ-R01`, `DQ-R02`, `DQ-R11`, `DQ-R12`) vì sai đơn vị (`nghin_VND`), giá âm/giá 0 không có mã `FREE100` hay lệch tiền thu làm sai trực tiếp báo cáo doanh thu `doanh_thu_theo_kenh` và đối soát tài chính; 7 quy tắc **cách ly** (`DQ-R03`, `DQ-R05`, `DQ-R06`, `DQ-R07`, `DQ-R08`, `DQ-R10`, `DQ-R13`) để giữ dòng sạch chạy tiếp trong khi cô lập bản ghi lỗi cho owner xử lý; 2 quy tắc **cảnh báo** (`DQ-R04`, `DQ-R09`) vì độ trễ ghi nhận hoặc thiếu trường phụ có thể sửa bồi hoàn sau mà không cần làm dừng toàn bộ pipeline hằng ngày.
- **Lineage cột và thay đổi nguồn nguy hiểm nhất:** Chi tiết tại `capstone/chat-luong/lineage-cot.md`. Thay đổi nguồn nguy hiểm nhất là hệ thống thanh toán/đối tác đổi đơn vị `thanh_toan.so_tien` từ `VND` sang `nghin_VND` (vẫn là kiểu `INTEGER` nên kiểm schema vẫn xanh, chảy thẳng qua `02_stg_thanh_toan.sql` vào `doanh_thu_theo_kenh.doanh_thu_vnd`) và thay đổi cách ghi `chuyen_di.trang_thai` (đi qua cạnh INDIRECT `FILTER` ở `01_stg_chuyen_di.sql`, làm rơi chuyến khỏi doanh thu nhưng vẫn vào `04_dac_trung_tai_xe.sql`, gây lệch huấn luyện–lúc chạy).
- **Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị:** Theo `capstone/chat-luong/hop-dong-chat-luong.md`, bên cung cấp phải báo trước ít nhất **7 ngày** trước khi thay đổi kiểu dữ liệu, đơn vị hoặc tập giá trị hợp lệ của 6 cột cam kết.
- **Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt):** Ví dụ lỗi đối tác `HK02` gửi `don_vi = 'nghin_VND'` ở tuần 48 (`DQ-1`): **mức 1 (phòng ngừa ~1 triệu VND)** — thiết lập quy tắc chặn `don_vi <> 'VND'` (`DQ-R11`) ngay cổng tiếp nhận trước `02_stg_thanh_toan.sql`; **mức 10 (sửa sau khi vào kho ~10 triệu VND)** — tốn công khoanh vùng, đối soát hồi tố 15 giao dịch với `HK02`, chạy lại pipeline và cập nhật báo cáo; **mức 100 (để lọt tới quyết định ~100 triệu VND)** — báo cáo doanh thu kênh đối tác bị hụt sai lệch, Giám đốc Kinh doanh cắt giảm ngân sách/ưu đãi nhầm kênh đối tác hoặc tranh chấp công nợ với `HK02`.
- **Kết quả do trợ lý AI nháp được duyệt thế nào (skill `caseco-dq-rule`, `caseco-dq-incident`):** Mọi quy tắc, ngưỡng và cách sửa do AI nháp đều phải gắn nhãn "đề xuất" và không mặc định ngưỡng 100%; Steward kiểm tra hình thức, SQL và ngoại lệ (`FREE100`, chuyến `huy`), còn Owner nghiệp vụ tương ứng trong `owners.md` là người duyệt cuối trước khi đưa vào `quy-tac-cde.md`, `dq_rules.sql`, `sla.csv` hoặc đóng sự cố trong `nhat-ky-su-co.md`.
- **Nhịp rà quy tắc và ngưỡng:** Rà định kỳ **hằng tháng** (và đột xuất sau mỗi sự cố Mức 1 hoặc khi đối tác báo thay đổi hợp đồng trước 7 ngày) bởi Steward dữ liệu và Owner nghiệp vụ để điều chỉnh ngưỡng, cập nhật danh sách mã khuyến mãi miễn phí hợp lệ và loại bỏ quy tắc gây báo động giả.

> Thay dòng "Điền ở Ngày 4." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Owner chương trình chất lượng dữ liệu (chức danh): <một chức danh, không phải đơn vị hay Data Engineering>
> - CDE trọng yếu và số quy tắc của mỗi CDE: <từ capstone/chat-luong/quy-tac-cde.md>
> - Mức sự cố 1/2/3 và SLA khoanh vùng: <từ capstone/chat-luong/sla.csv>
> - Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: <...>
> - Lineage cột và thay đổi nguồn nguy hiểm nhất: <link capstone/chat-luong/lineage-cot.md>
> - Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: <...>
> - Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): <một ví dụ của CaseCo>
> - Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): <...>
> - Nhịp rà quy tắc và ngưỡng: <...>

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
