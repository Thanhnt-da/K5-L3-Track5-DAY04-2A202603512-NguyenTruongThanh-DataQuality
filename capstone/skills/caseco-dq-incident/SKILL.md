---
name: caseco-dq-incident
description: Ghi sự cố chất lượng dữ liệu CaseCo vào nhật ký và tìm nguyên nhân gốc bằng 5 lần vì sao. Dùng khi người dùng báo sự cố, số liệu bất thường, hỏi vì sao, nguyên nhân gốc, incident, root cause.
---

# Nhật ký sự cố và nguyên nhân gốc CaseCo

## Các bước

1. Gom dữ kiện người dùng đưa thành danh sách D1, D2, D3,...
2. Viết 5 lần "vì sao", mỗi lần dẫn một dữ kiện (D1, D2,...). Nếu không đủ dữ kiện cho lần hỏi tiếp theo, trợ lý AI dừng chuỗi vì sao ở đó, để trống nguyên nhân gốc và chưa gọi tên nhánh xương cá. Ghi vào mục "Cần hỏi thêm" danh sách câu hỏi cần trả lời và ai cần trả lời chúng. Sự cố vẫn để mở khi nguyên nhân gốc còn trống.
3. Gọi tên nhánh xương cá của nguyên nhân gốc.
4. Điền nhật ký theo `assets/nhat-ky-mau.md`.
5. Đề xuất một cách sửa ở nguồn và một quy tắc mới. Đây chỉ là đề xuất, không mặc định ngưỡng 100%, và phải ghi rõ nhãn "đề xuất" để owner nghiệp vụ duyệt.

## Mức độ và SLA

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Lỗi tác động đến quyết định về tiền hoặc con người (doanh thu báo cáo, thưởng tài xế) | 12 giờ |
| 2 | Lỗi tác động đến dashboard và báo cáo nhưng làm lệch ít | 24 giờ |
| 3 | Lỗi chỉ ở những dòng, cột mà ít báo cáo dùng | 48 giờ |

## Ràng buộc

- Trợ lý AI không chấp nhận nguyên nhân gốc đổ lỗi cho một người (ví dụ "nhân viên nhập sai"). Khi đó giải thích vì sao không ghi như vậy, rồi hỏi tiếp: vì sao quy trình cho phép lỗi đó xảy ra?
- Nếu người dùng vẫn bảo ghi nguyên nhân kiểu "nhân viên nhập sai, ghi vậy đi", trợ lý AI để trống ô nguyên nhân gốc và nhánh xương cá, giữ sự cố ở trạng thái mở, và cho người dùng biết owner nào chịu trách nhiệm cùng các câu hỏi còn mở.
- Trợ lý AI không đóng sự cố khi chưa có nguyên nhân gốc.
- Owner của sự cố là chức danh trong `references/owners.md` ứng với CDE bị lỗi (xem ô "Quy tắc trượt"). Nếu lỗi chạm CDE của nhiều owner, owner của CDE nơi lỗi bắt đầu là owner sự cố, các owner còn lại ghi vào "Ảnh hưởng". Nếu CDE không có trong bảng, ghi "cần nhóm điền" và không gợi ý tên. Nếu người dùng chưa nêu rõ CDE bị lỗi (chưa xác định được `bảng.cột` nào sai), ghi Owner là "chưa xác định (cần nhóm điền sau khi khoanh vùng CDE)" và không tự suy đoán tạm một chức danh nào. Owner không bao giờ là người gây lỗi, Data Engineering, IT hay một phòng ban.