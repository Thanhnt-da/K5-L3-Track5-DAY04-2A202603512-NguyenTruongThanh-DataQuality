# Phiếu săn lỗi · 10 dòng · Chu trình 1 · Nhóm Zephyrus

> File: `du-lieu/chuyen_di_10_dong.csv`. Làm theo cặp trong 8 phút, rồi đổi phiếu với cặp bên cạnh để chấm chéo.
> Mỗi dòng ghi đúng một trong ba chữ: **Lỗi** (chắc chắn sai theo một quy tắc đã biết), **Nghi vấn** (bất thường, cần nghiệp vụ xác nhận), **Sạch**.
> Dòng Lỗi hoặc Nghi vấn ghi một trong sáu chiều: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ. Bằng chứng là cột và giá trị cụ thể, không viết "trông lạ".
> Cột "Phe thấy đau nhất" ghi Marketing, Tài chính hoặc Data Science: lỗi này làm hỏng quyết định của ai.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | Không | Tất cả 8 cột đủ giá trị, đúng định dạng và logic thời gian | Không |
| 2 | CX1002 | Lỗi | Đầy đủ | `trang_thai = hoan_thanh` nhưng `gia_cuoc_vnd` bị trống (rỗng) | Tài chính |
| 3 | CX1003 | Lỗi | Hợp lệ | `kenh = "Doi tac"` không nằm trong tập giá trị chuẩn (`ung_dung`, `doi_tac`, `doanh_nghiep`) | Marketing |
| 4 | CX1004 | Lỗi | Nhất quán | `ket_thuc_luc = 2026-11-22 08:05` mâu thuẫn với `dat_luc = 2026-11-22 08:20` (kết thúc trước khi đặt) | Data Science |
| 5 | CX1005 | Lỗi | Kịp thời | `ghi_nhan_luc = 2026-11-25 10:15` trễ hơn 3 ngày so với `ket_thuc_luc = 2026-11-22 09:01` (và trùng `chuyen_id` với dòng 6) | Tài chính |
| 6 | CX1005 | Lỗi | Duy nhất | `chuyen_id = CX1005` trùng lặp hoàn toàn với dòng 5 (cùng tài xế `TX0044`, giờ đặt và giá `112000`) | Tài chính |
| 7 | CX1007 | Lỗi | Chính xác | `gia_cuoc_vnd = 47` vi phạm đơn vị VND (đồng, không tính nghìn đồng) cho chuyến 22 phút hoàn thành | Tài chính |
| 8 | CX1008 | Lỗi | Hợp lệ | `tai_xe_id = "TX0023-B"` sai định dạng chuẩn `TX` + 4 chữ số | Data Science |
| 9 | CX1009 | Lỗi | Nhất quán | `ket_thuc_luc = 2026-12-22 09:05` mâu thuẫn với `ghi_nhan_luc = 2026-11-22 09:06` và `dat_luc = 2026-11-22 08:41` (ghi nhận trước khi kết thúc 1 tháng) | Data Science |
| 10 | CX1010 | Lỗi | Hợp lệ | `gia_cuoc_vnd = -45000` (giá cước âm, ngoài miền giá trị `Số nguyên ≥ 0` theo hợp đồng) | Tài chính |

**Cặp chấm chéo là:** Chấm chéo nội bộ trong nhóm Zephyrus
**Một dòng hai cặp ghi khác nhau, và nhóm chốt thế nào:** Dòng 7 (`CX1007`, `gia_cuoc_vnd = 47`): một cặp ghi Nghi vấn, cặp kia ghi Lỗi (Chính xác); nhóm chốt **Lỗi · Chính xác** vì hợp đồng cột `gia_cuoc_vnd` quy định đơn vị là VND (đồng, không tính nghìn đồng) nên giá 47 đồng cho chuyến 22 phút chắc chắn sai thực tế và sai đơn vị.
