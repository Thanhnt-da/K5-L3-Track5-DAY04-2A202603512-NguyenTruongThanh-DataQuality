# Nhật ký sự cố chất lượng dữ liệu · Nhóm Zephyrus

> Mỗi sự cố một mục, đánh mã DQ-1, DQ-2… theo thứ tự. Lab 4 cần ít nhất một mục cho lỗi nặng nhất của tuần 48.
> Skill 3 nháp, nhóm duyệt. Mỗi lần "vì sao" dẫn một dữ kiện trong danh sách, ví dụ "(D2)". Thiếu dữ kiện thì dừng và ghi **Cần hỏi thêm:**, không bịa.
> Nhánh xương cá chọn một trong: con người, quy trình, hệ thống, dữ liệu đầu vào, đo lường, môi trường.
> Owner là chức danh nghiệp vụ trong `references/owners.md`, không phải Data Engineering hay IT.
> Đổi dòng tiêu đề dưới đây thành `### DQ-1 · <tên ngắn của sự cố>` rồi điền.

### DQ-1 · Lỗi đổi đơn vị nghin_VND ở giao dịch gắn đối tác HK02

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | Hợp lệ (`thanh_toan.don_vi` phải là `VND`) và Chính xác (`chuyen_di.gia_cuoc_vnd`, `thanh_toan.so_tien` nhỏ hơn 1.000 lần) — chưa có quy tắc kiểm tra tự động trong pipeline |
| Phát hiện lúc, bởi | 2026-12-04 03:24 · Kiểm tra hồ sơ tuần 48 bằng skill `caseco-dq-profile` (`scripts/profile.py`, phiên `L4-C2a`) |
| Mức độ | 1 · Lỗi làm hụt trực tiếp 1.510.488 VND trên báo cáo doanh thu theo kênh (`doanh_thu_theo_kenh`) và sai lệch đối soát tài chính |
| Owner | Trưởng khối Tài chính |
| SLA | 12 giờ |
| Ảnh hưởng | Giám đốc Kinh doanh (Dashboard `doanh_thu_theo_kenh`), Trưởng khối Vận hành (4 chuyến `chuyen_di.gia_cuoc_vnd` của `HK02` cùng bị nhỏ hơn 1.000 lần), Steward dữ liệu doanh thu |
| Trạng thái | đang xử lý |

**Dữ kiện:** D1: Trong `thanh_toan_tuan48.csv`, có 15 giao dịch `thanh_cong` ghi `don_vi = 'nghin_VND'` với `so_tien` từ 26 đến 160 (tổng 1.512 thay vì 1.512.000 VND, hụt 1.510.488 VND). D2: Cả 15 giao dịch trên đều gắn với đối tác `HK02` (kênh `doi_tac`), xuất hiện từ chuyến `CX48011` (`TT:10`); trong đó 11 chuyến ở `chuyen_di_tuan48.csv` vẫn ghi đúng VND (ví dụ `160000`, `46000`), chỉ có 4 chuyến từ `CX48150` trở đi (`CX48150`, `CX48192`, `CX48230`, `CX48306`) ghi `gia_cuoc_vnd` nhỏ hơn 1.000 lần (`105`, `26`, `90`, `107`) — nên chọn Owner là Trưởng khối Tài chính theo CDE `thanh_toan.don_vi` / `thanh_toan.so_tien` nơi lỗi xuất hiện sớm và rộng hơn. D3: Trong `du-lieu/sql/02_stg_thanh_toan.sql`, câu truy vấn chỉ lọc `WHERE trang_thai = 'thanh_cong'`, không kiểm tra `don_vi = 'VND'`. D4: Trong `du-lieu/sql/03_doanh_thu_theo_kenh.sql`, câu truy vấn tính `COALESCE(SUM(t.so_tien), 0) AS doanh_thu_vnd` trực tiếp trên `stg_thanh_toan.so_tien` cho Dashboard của Giám đốc Kinh doanh. D5: Trong toàn bộ pipeline hiện có (`du-lieu/sql/01`–`04`), không có bước kiểm tra chất lượng nào chặn giá trị `don_vi` khác `VND` hay ngưỡng tối thiểu của `so_tien` trước khi tổng hợp doanh thu.

**5 lần vì sao**

1. Vì sao báo cáo `doanh_thu_theo_kenh` tuần 48 bị hụt 1.510.488 VND ở kênh đối tác? Vì `03_doanh_thu_theo_kenh.sql` cộng gộp trực tiếp `so_tien` của 15 giao dịch ghi `don_vi = 'nghin_VND'` (tổng 1.512) vào cột `doanh_thu_vnd` thay vì 1.512.000 VND (D1, D4).
2. Vì sao 15 giao dịch mang đơn vị `nghin_VND` vẫn lọt vào bảng `doanh_thu_theo_kenh`? Vì `02_stg_thanh_toan.sql` chỉ lọc `trang_thai = 'thanh_cong'`, còn toàn bộ pipeline `01`–`04` không có bước kiểm tra `don_vi = 'VND'` hay quy đổi đơn vị trước khi tổng hợp (D3, D4, D5).
3. *(Dừng chuỗi vì sao tại đây vì thiếu dữ kiện)* Chưa có dữ kiện xác nhận vì sao 15 giao dịch thanh toán và 4 chuyến đi gắn với đối tác `HK02` lại mang đơn vị `nghin_VND` / giá nhỏ hơn 1.000 lần (D2 chỉ cho thấy các dòng lỗi đều thuộc `HK02`, chưa chứng minh do API đối tác gửi sai, do bước chuyển đổi dữ liệu nội bộ, hay do thay đổi không báo trước).

**Nguyên nhân gốc:** Chưa chốt nguyên nhân gốc phía nguồn `HK02` (dừng ở vì sao thứ 2 do thiếu dữ kiện; giữ trạng thái đang xử lý). Về phía pipeline đã xác nhận: `02_stg_thanh_toan.sql` và `03_doanh_thu_theo_kenh.sql` thiếu bước kiểm tra/chặn `don_vi = 'VND'` trước khi cộng doanh thu · **Nhánh xương cá:** hệ thống (tạm xác định ở pipeline; chờ xác nhận nhánh nguyên nhân phía nguồn `HK02` sau khi có dữ kiện)

**Sửa ở nguồn:** Đề xuất bổ sung bước kiểm tra/chặn `don_vi <> 'VND'` trước `02_stg_thanh_toan.sql` và sau khi xác minh nguồn `HK02` thì sửa tại hệ thống phát sinh lỗi đơn vị (nhãn "đề xuất", cần Trưởng khối Tài chính và Trưởng khối Vận hành duyệt) · **Quy tắc mới:** Đề xuất thêm quy tắc Hợp lệ trên `thanh_toan.don_vi` (`don_vi <> 'VND'`, ngưỡng đề xuất 0 dòng/ngày, không mặc định 100% — cần Trưởng khối Tài chính duyệt) và quy tắc Chính xác trên `chuyen_di.gia_cuoc_vnd` (`0 < gia_cuoc_vnd < 5.000` VND, ngưỡng đề xuất 0 dòng/ngày — cần Trưởng khối Vận hành duyệt) · **Cần hỏi thêm:** (1) Hỏi kỹ sư tích hợp/đầu mối đối tác `HK02`: bản tin gốc `HK02` gửi sang đang dùng `VND` hay `nghin_VND`, lỗi bắt đầu từ thời điểm nào và có ảnh hưởng các tuần trước tuần 48 không? (2) Hỏi Data Engineering: có bước chuyển đổi trung gian nào cho `HK02` trước bảng `thanh_toan` và `chuyen_di` không, và vì sao chỉ 4/15 chuyến của `HK02` bị ảnh hưởng ở `chuyen_di`? (3) Hỏi Trưởng khối Tài chính và Trưởng khối Vận hành: xác nhận CDE khởi phát và phạm vi đối soát hồi tố cho `HK02`.
