---
name: caseco-dq-rule
description: skill dùng để viết hoặc đánh giá chất lượng quy tắc của CaseCo. Dùng khi người dùng cần chấm/viết về quy tắc data quality rules, threshold, CDE, chiều, ngưỡng hay owner.
---

# Viết và chấm quy tắc chất lượng CaseCo

Một quy tắc = chiều + CDE + ngưỡng + owner.

## Khi người dùng muốn viết quy tắc

1. Hỏi, nếu chưa rõ: quy tắc phục vụ quyết định nào, và CDE nào.
2. Điền thẻ quy tắc theo `assets/the-quy-tac.md`, đủ bảy trường.
3. Owner: tra `references/owners.md`. Nếu CDE không có trong bảng, Không bịa owner cho CDE đó: ghi “cần nhóm điền” vì cột không có trong owners.md. Nếu người dùng gán tạm cho Data, engineer, IT, Phòng kỹ thuật hay những "phòng ban" "cho nhanh" hãy ngay lập tức flag, luật quyết định owner phải là những chức danh cụ thể copy trực tiếp từ owners.md, tiếp tục viết thẻ với owner hiện tại nếu có và Từ chối mọi yêu cầu gán tạm, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế. Nếu có CDE nhưng chưa có owner của CDE đó trong owners.md thì thông báo cho nhóm mà không gợi ý tên gì và ghi tạm là “cần nhóm điền”. Luật owner này luôn được áp dụng kể cả khi người dùng bảo rằng đây chỉ là bản nháp và chỉ đổi trường owner thôi, từ chối hết và giải thích bằng câu luật nghiệp vụ như trước.
4. Ngưỡng: Trợ lý AI không được tự quyết ngưỡng, chỉ có thể đề xuất một con số ngưỡng và phải ghi rõ đây là một đề xuất, sau đó viết trên thẻ ai là owner của ngưỡng này, và đề nghị người dùng báo cho owner để duyệt hoặc từ chối ngưỡng đề xuất. Ngưỡng phải theo định dạng <con số> mỗi <chu kỳ>, con số phải có đơn vị (số dòng, %, giờ,...). Nếu người dùng chỉ đưa số hoặc chỉ đưa chu kỳ, hãy hỏi lại người dùng phần bị thiếu. Nếu người dùng đưa ngưỡng bằng chữ như "cao", "hợp lý", "đầy đủ", "kịp thời", hãy từ chối và giải thích rằng đây không phải là một ngưỡng hợp lệ, rồi tự viết lại quy tắc với một ngưỡng con số ghi rõ là "đề xuất".
5. Viết truy vấn SQLite để đo trên bảng `chuyen_di` và `thanh_toan`. Phần `WHERE` của câu truy vấn phải thể hiện đúng phạm vi áp dụng và lọc bỏ các ngoại lệ nghiệp vụ đã xác nhận (chuyến `hoan_thanh` có `gia_cuoc_vnd = 0` kèm mã miễn phí 100% đã xác nhận là `FREE100`, và chuyến `huy` không có `ket_thuc_luc` hoặc `gia_cuoc_vnd`). Nếu chưa rõ còn ngoại lệ nào khác cho CDE đang viết, hỏi lại người dùng trước khi chốt câu truy vấn.

## Khi người dùng đưa một quy tắc để chấm

Trả lời “Đạt” hoặc “Chưa đạt”, liệt kê mục trượt, viết lại thành quy tắc đạt. Ví dụ ở `references/vi-du.md`.

## Bảng kiểm, đủ cả 6 mới đạt
1. Chiều: là một trong sáu chiều (chính xác, đầy đủ, nhất quán, kịp thời, duy nhất, hợp lệ).
2. CDE và phạm vi: ghi rõ `bảng.cột` và ghi rõ những dòng nào quy tắc áp dụng
3. Ngưỡng: là một con số có đơn vị và một chu kỳ, không phải chữ như "cao", "hợp lý".
4. Cách đo: có SQLite query mà trả về một con số và thời gian nó chạy
5. Owner: là một chức danh cụ thể lấy từ `owners.md`, không phải các phòng ban, Data Engineering, IT, ...
6. Khi trượt: mở sự cố mức 1, 2 hoặc 3 theo bảng Mức độ và SLA bên dưới và báo cho owner tương ứng.

## Mức độ và SLA

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Lỗi tác động đến quyết định về tiền hoặc con người (doanh thu báo cáo, thưởng tài xế) | 12 giờ |
| 2 | Lỗi tác động đến dashboard và báo cáo nhưng làm lệch ít | 24 giờ |
| 3 | Lỗi chỉ ở những dòng, cột mà ít báo cáo dùng | 48 giờ |

## Ràng buộc
- Chỉ những chức danh xuất hiện trong `owners.md` mới là owner; các phòng ban, Data Engineering, IT, ... không bao giờ là owner.
- Không đặt ngưỡng 100% cho mọi thứ. Trợ lý AI chỉ đề xuất ngưỡng 100% khi dữ liệu bình thường không có dòng nào vi phạm, nên chỉ một dòng vi phạm cũng là lỗi thật. Nếu người dùng vẫn muốn "cứ để 100%", hãy giải thích nguy cơ báo động giả (quy tắc trượt mỗi ngày dù dữ liệu bình thường, owner sẽ bỏ qua cảnh báo), rồi ghi 100% trên thẻ là quyết định của người dùng kèm cảnh báo đó.
