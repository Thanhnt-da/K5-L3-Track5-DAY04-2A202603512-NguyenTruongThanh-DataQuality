# TEAM · Track 5 · Day 04

- **Tên nhóm** Zephyrus (một thành viên, làm một mình)
- **Lớp** E305
- **Nhóm red-team của chúng tôi trong Lab 4 (nhóm bên cạnh)** Không có nhóm bên cạnh vì làm một mình; tự red-team bằng Gemini 4 Neon (chờ coach xác nhận cách làm này)

## Thành viên

Điền một dòng cho mỗi thành viên. Cột "Phần việc trước Ngày 5" chia bốn mảng: quy tắc SQL, SLA, lineage cột, hợp đồng và charter.

| STT | Tên GitHub | Họ và tên (bản riêng) | MSSV (bản riêng) | Phần việc trước Ngày 5 |
|---:|---|---|---|---|
| 1 | @Thanhnt-da | Nguyễn Trường Thành | 2A202603512 | Cả bốn mảng: quy tắc SQL, SLA, lineage cột, hợp đồng và charter |

## Vai trong ba chu trình và Lab 4

Vai đổi sau mỗi chu trình: **Người gõ** (gõ SKILL.md và nạp bản mới), **Người đọc slide** (đọc to yêu cầu, giữ giờ), **Người thử** (chạy câu lệnh kiểm thử trong cuộc trò chuyện mới, ghi kết quả và bằng chứng vào `capstone/skills/kiem-thu.md`).

| Phần | Người gõ | Người đọc slide | Người thử |
|---|---|---|---|
| Chu trình 1 · skill hồ sơ | @Thanhnt-da | @Thanhnt-da | @Thanhnt-da |
| Chu trình 2 · skill quy tắc | @Thanhnt-da | @Thanhnt-da | @Thanhnt-da |
| Chu trình 3 · skill sự cố | @Thanhnt-da | @Thanhnt-da | @Thanhnt-da |
| Lab 4 · skill-off | @Thanhnt-da | @Thanhnt-da | @Thanhnt-da |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được. Bài viết cá nhân nộp riêng trên LMS.

### @Thanhnt-da

- **Phần tôi đã đóng góp:** Xây dựng và kiểm thử trọn bộ 3 Agent Skills (`caseco-dq-profile`, `caseco-dq-rule`, `caseco-dq-incident`), bảng `owners.md`, phiếu săn lỗi 10 dòng, toàn bộ Lab 4 (chặng 1–4, 8 thẻ red-team, nhật ký sự cố `DQ-1`) và bộ bài tập trước Ngày 5 (`quy-tac-cde.md`, `dq_rules.sql`, `sla.csv`, `lineage-cot.md`, `hop-dong-chat-luong.md`, `charter-v0.md`, `muc-truong-thanh.md`).
- **Điều tôi học được:** Kết hợp script tất định với hướng dẫn bằng chữ trong `SKILL.md` giúp vừa đảm bảo kết quả lặp lại 100% giữa các lần chạy vừa giữ vững ranh giới nghiệp vụ (không sửa file, không bịa owner, không báo động giả với `FREE100`/chuyến `huy`), đồng thời hiểu cách cạnh lineage `INDIRECT` (`FILTER`, `JOIN`, `CONDITIONAL`) làm lỗi lan âm thầm tới báo cáo và gây lệch huấn luyện–lúc chạy.

Fork của bài lab hiển thị công khai. Dùng tên GitHub và để trống hai cột họ tên, MSSV trong bản đẩy lên fork. Nếu lớp cần các thông tin này, điền vào bản riêng và gửi qua kênh do giảng viên chỉ định.
