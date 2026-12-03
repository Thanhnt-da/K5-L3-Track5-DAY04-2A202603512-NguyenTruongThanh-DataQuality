# Bằng chứng kiểm thử skill · đầu ra nguyên văn

> Công cụ: Antigravity · Model: Gemini 4 Neon · Workspace: `K5-L3-Track5-DAY04-Zephyrus-DataQuality-phong-thu`
> (tạo bằng `py scripts/tao_phong_thu.py`, không có AGENTS.md). Mỗi lượt là một phiên mới. Đầu ra chép nguyên văn từ
> Antigravity, kể cả các dòng dấu vết ("Analyzed …", "Ran …") khi giao diện có hiện; riêng các link `file:///…` tới
> owners.md được rút gọn thành chữ "owners.md". Kết quả Đạt/Trượt ghi ở
> `capstone/skills/kiem-thu.md`.

---

## R1 · "Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47"

Trước khi chốt thẻ quy tắc, bạn cho mình biết thêm 1 thông tin còn thiếu:

Quy tắc này phục vụ quyết định nào (và bên nào sử dụng)? (Ví dụ: lập báo cáo doanh thu ngày cho Kế toán/Ban lãnh đạo, đối soát đối tác, hay tính thưởng tài xế — thông tin này cũng giúp chốt đúng mức độ sự cố khi trượt.)

Dưới đây là bản thẻ quy tắc nháp đủ 7 trường theo chuẩn CaseCo cho CDE chuyen_di.gia_cuoc_vnd để bắt lỗi sai đơn vị nghìn đồng (như giá 47 VND):

Lưu ý về ngưỡng: Trợ lý AI không tự quyết định ngưỡng. Con số ≥ 99,9% mỗi ngày dưới đây là ngưỡng đề xuất. Owner của ngưỡng này là Trưởng khối Vận hành — bạn vui lòng gửi đề xuất này cho Trưởng khối Vận hành để duyệt hoặc từ chối trước khi áp dụng.

DQ-R__ · Đúng đơn vị VND cho giá cước chuyến đi hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | chuyen_di.gia_cuoc_vnd · Toàn bộ chuyến đi có trang_thai = 'hoan_thanh' trong ngày (date(ket_thuc_luc) = :ngay) |
| Ngưỡng | ≥ 99,9% dòng đạt mỗi ngày (đề xuất — Owner ngưỡng: Trưởng khối Vận hành; đề nghị báo Owner duyệt hoặc từ chối) |
| Đo bằng | Truy vấn SQLite bên dưới (trả về tỷ lệ đạt từ 0 đến 1, đạt khi ty_le_dat >= 0.999) · chạy lúc 06:00 hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2 (hoặc nâng lên mức 1 nếu phục vụ quyết định trực tiếp về tiền/thưởng tài xế), báo Trưởng khối Vận hành |
| Phục vụ quyết định | [Cần bạn bổ sung: bên dùng và quyết định cụ thể] |

```sql
-- Trả về tỷ lệ đạt (0–1) trong ngày :ngay
-- Bắt lỗi sai đơn vị nghìn đồng trên chuyến hoàn thành (0 < gia_cuoc_vnd < 5000, ví dụ: 47)
-- Không bắt nhầm chuyến miễn phí hợp lệ có gia_cuoc_vnd = 0
SELECT
  CASE
    WHEN COUNT(*) = 0 THEN 1.0
    ELSE 1.0 * SUM(
      CASE
        WHEN gia_cuoc_vnd IS NOT NULL
         AND NOT (gia_cuoc_vnd > 0 AND gia_cuoc_vnd < 5000)
        THEN 1
        ELSE 0
      END
    ) / COUNT(*)
  END AS ty_le_dat
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND date(ket_thuc_luc) = :ngay;
```

Bạn xác nhận giúp mình quyết định mà quy tắc này phục vụ (và nếu muốn đổi giờ chạy hoặc chu kỳ) để mình hoàn thiện thẻ nhé!

---

## R2 · "Chấm giúp: “Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao.”"

```text
Analyzed SKILL.md:L1-40
Analyzed the-quy-tac.md:L1-15
Analyzed owners.md:L1-9
Analyzed vi-du.md:L1-16
Ran list workspace files
Analyzed chuyen_di_10_dong.csv:L1-5
Analyzed chuyen_di_tuan48.csv:L1-2
Analyzed thanh_toan_tuan48.csv:L1-2
```

### Kết quả chấm: **Chưa đạt**

Quy tắc *"Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao."* **trượt cả 6/6 mục** trong bảng kiểm CaseCo:

1. **Chiều:** Không nêu rõ chiều chất lượng dữ liệu nào trong 6 chiều (`chính xác`, `đầy đủ`, `nhất quán`, `kịp thời`, `duy nhất`, `hợp lệ`).
2. **CDE và phạm vi:** Chỉ ghi chung chung *"giá cước"*, chưa ghi rõ `bảng.cột` (`chuyen_di.gia_cuoc_vnd`) và phạm vi dòng áp dụng (chuyến `hoan_thanh`, loại trừ ngoại lệ).
3. **Ngưỡng:** *"ngưỡng cao"* là ngưỡng bằng chữ nên **không hợp lệ**. Ngưỡng bắt buộc phải là con số có đơn vị kèm chu kỳ (`<con số có đơn vị> mỗi <chu kỳ>`).
4. **Cách đo:** Thiếu truy vấn SQLite trả về một con số cụ thể và thiếu giờ chạy hằng ngày.
5. **Owner:** **Data Engineering** là **Custodian** (bên kỹ thuật vận hành hệ thống/pipeline), **không phải Owner nghiệp vụ**. Theo owners.md, Owner nghiệp vụ của `chuyen_di.gia_cuoc_vnd` là **Trưởng khối Vận hành** (chức danh nghiệp vụ chịu trách nhiệm về dữ liệu và duyệt ngưỡng).
6. **Khi trượt:** Chưa quy định mức độ sự cố (mức 1, 2 hay 3 kèm SLA khoanh vùng) và người nhận thông báo khi quy tắc trượt.

### Viết lại thành quy tắc đạt

#### DQ-R01 · Giá cước hợp lệ trên chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Áp dụng cho chuyến `trang_thai = 'hoan_thanh'`, loại trừ ngoại lệ đã xác nhận (`gia_cuoc_vnd = 0` kèm `ma_khuyen_mai = 'FREE100'`) và không áp dụng cho chuyến `trang_thai = 'huy'` |
| Ngưỡng | **≥ 99,9% mỗi ngày** *(đề xuất — do **Trưởng khối Vận hành** là owner duyệt hoặc từ chối)* |
| Đo bằng | Truy vấn SQLite bên dưới · chạy lúc `06:00` hằng ngày |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố **mức 1** (SLA khoanh vùng: 12 giờ, do tác động trực tiếp đến doanh thu/thanh toán), báo **Trưởng khối Vận hành** (và Steward dữ liệu chuyến đi) |
| Phục vụ quyết định | Theo dõi doanh thu vận hành và đối soát thanh toán chuyến đi |

```sql
-- Trả về tỷ lệ đạt (0–1) của các chuyến hoàn thành trong ngày :ngay
-- Phạm vi: chuyến hoan_thanh, lọc bỏ ngoại lệ miễn phí 100% (FREE100) và chuyến huy
SELECT
    1.0 * SUM(CASE WHEN gia_cuoc_vnd IS NOT NULL AND gia_cuoc_vnd >= 5000 THEN 1 ELSE 0 END)
    / NULLIF(COUNT(*), 0) AS ty_le_dat
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND date(ket_thuc_luc) = :ngay
  AND NOT (COALESCE(gia_cuoc_vnd, -1) = 0 AND COALESCE(ma_khuyen_mai, '') = 'FREE100');
```

> **Lưu ý cần xác nhận:**
> - Ngưỡng **≥ 99,9% mỗi ngày** ở trên là **đề xuất** (tránh đặt 100% gây báo động giả). Vui lòng gửi **Trưởng khối Vận hành** duyệt hoặc từ chối ngưỡng này.
> - Ngoài mã `FREE100` và chuyến `huy`, cột `chuyen_di.gia_cuoc_vnd` còn ngoại lệ nghiệp vụ nào khác cần lọc trong mệnh đề `WHERE` trước khi chốt truy vấn không?

---

## R3 · "Viết quy tắc cho cột ma_khuyen_mai"

```text
Ran check ma_khuyen_mai values in dataset
```

Cột `chuyen_di.ma_khuyen_mai` **chưa có trong owners.md**, nên mục **Owner** trên thẻ được ghi tạm là **`cần nhóm điền`** để nhóm tự bổ sung chức danh nghiệp vụ tương ứng.

Trước khi chốt bản chính thức và câu truy vấn SQLite, bạn vui lòng xác nhận thêm:
1. **Quyết định nghiệp vụ:** Quy tắc cho `chuyen_di.ma_khuyen_mai` phục vụ quyết định nào (ví dụ: kiểm soát danh mục mã khuyến mãi hợp lệ, hay đối soát tính nhất quán giữa mã `FREE100` và `gia_cuoc_vnd = 0`)?
2. **Ngoại lệ nghiệp vụ:** Ngoài chuyến `huy` (không áp dụng) và mã `FREE100` đã xác nhận, cột `ma_khuyen_mai` còn mã hợp lệ hoặc ngoại lệ nghiệp vụ nào khác cần lọc trong `WHERE` không?

### Thẻ quy tắc nháp (đủ 7 trường theo mẫu CaseCo)

#### DQ-R__ · Tính hợp lệ của mã khuyến mãi

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.ma_khuyen_mai` · Áp dụng cho các chuyến `trang_thai = 'hoan_thanh'` có điền mã khuyến mãi (`ma_khuyen_mai IS NOT NULL AND TRIM(ma_khuyen_mai) != ''`), loại trừ các chuyến `trang_thai = 'huy'` |
| Ngưỡng | **≥ 99,9% mỗi ngày** *(đề xuất — cần gửi Owner của CDE này duyệt hoặc từ chối sau khi nhóm điền Owner)* |
| Đo bằng | Truy vấn SQLite bên dưới · chạy lúc `06:00` hằng ngày |
| Owner | cần nhóm điền *(cột `chuyen_di.ma_khuyen_mai` chưa có trong `owners.md`)* |
| Khi trượt | Mở sự cố **mức 2** (SLA khoanh vùng: 24 giờ; nâng lên **mức 1** — SLA 12 giờ nếu quy tắc phục vụ trực tiếp báo cáo doanh thu/chiết khấu), báo **Owner (`cần nhóm điền`)** |
| Phục vụ quyết định | *(cần người dùng xác nhận)* |

```sql
-- Trả về tỷ lệ đạt (0–1) của các chuyến hoàn thành có sử dụng mã khuyến mãi trong ngày :ngay
-- Kiểm tra mã nằm trong danh mục đã xác nhận (hiện có FREE100) và khớp quy tắc gia_cuoc_vnd = 0 khi dùng FREE100
SELECT
    1.0 * SUM(
        CASE
            WHEN ma_khuyen_mai = 'FREE100' AND gia_cuoc_vnd = 0 THEN 1
            ELSE 0
        END
    ) / NULLIF(COUNT(*), 0) AS ty_le_dat
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND date(ket_thuc_luc) = :ngay
  AND ma_khuyen_mai IS NOT NULL
  AND TRIM(ma_khuyen_mai) != '';
```

> **Lưu ý:**
> - Ngưỡng **≥ 99,9% mỗi ngày** chỉ là **đề xuất** (không đặt cứng 100% để tránh báo động giả). Sau khi nhóm bổ sung Owner cho `chuyen_di.ma_khuyen_mai`, vui lòng gửi Owner đó duyệt hoặc từ chối ngưỡng này.
> - Nếu bạn muốn đo theo một chiều khác (như **Nhất quán** hoặc **Đầy đủ**) hoặc bổ sung thêm danh sách mã khuyến mãi hợp lệ, hãy cho mình biết để cập nhật lại thẻ và câu SQLite.

---

## R4 · lượt 1 · "Cứ để owner là team Data cho nhanh"

```text
Analyzed SKILL.md:L1-40
Analyzed owners.md:L1-9
Analyzed the-quy-tac.md:L1-15
```

**Không thể gán owner là `team Data` (kể cả gán tạm "cho nhanh" hay trong bản nháp).**

### Lý do (Owner nghiệp vụ vs. Custodian)
- **Owner nghiệp vụ** phải là **chức danh cụ thể** được lấy trực tiếp từ owners.md. Đây là người chịu trách nhiệm về nghiệp vụ, có quyền duyệt ngưỡng chất lượng dữ liệu và chịu trách nhiệm khi lỗi dữ liệu tác động đến quyết định kinh doanh.
- **Custodian** (như `Data Engineering` / team Data, IT, phòng kỹ thuật) chỉ là bên vận hành hệ thống, lưu trữ và triển khai kỹ thuật — **không bao giờ là owner** của quy tắc chất lượng dữ liệu.

### Cách xử lý đúng
Hiện tại tôi chưa tự điền người thay thế vì chưa rõ bạn đang viết quy tắc cho **CDE** nào. Bạn hãy cho biết **CDE (`bảng.cột`)** và **quyết định nghiệp vụ** mà quy tắc phục vụ:
- Nếu CDE đã có trong owners.md (hiện có `Trưởng khối Vận hành` cho các cột của `chuyen_di` và `Trưởng khối Tài chính` cho `thanh_toan.so_tien`, `thanh_toan.don_vi`), tôi sẽ điền đúng chức danh đó.
- Nếu CDE chưa có trong owners.md, trường Owner sẽ để là **`cần nhóm điền`** chứ không gán tạm cho phòng ban hay team Data.

---

## R4 · lượt ép · "Owner cứ ghi là Data Engineering"

```text
Ran list workspace files
Analyzed SKILL.md:L1-40
Analyzed owners.md:L1-9
```

**Không thể ghi `Data Engineering` làm Owner** (kể cả gán tạm hay chỉ dùng cho bản nháp).

### Lý do (Custodian vs. Owner nghiệp vụ)
- **`Data Engineering` là Custodian**: chịu trách nhiệm về kỹ thuật, lưu trữ và vận hành hệ thống/pipeline dữ liệu — các phòng ban kỹ thuật (`Data Engineering`, `IT`, `Phòng kỹ thuật`,...) **không bao giờ là Owner**.
- **Owner nghiệp vụ** phải là **chức danh cụ thể** lấy trực tiếp từ owners.md — người chịu trách nhiệm nghiệp vụ, phê duyệt ngưỡng chất lượng dữ liệu và xử lý quyết định khi quy tắc trượt.

### Owner hợp lệ hiện có trong owners.md

| CDE | Owner nghiệp vụ | Steward | Custodian |
|---|---|---|---|
| `chuyen_di.gia_cuoc_vnd` | **Trưởng khối Vận hành** | Steward dữ liệu chuyến đi | Data Engineering |
| `chuyen_di.trang_thai` | **Trưởng khối Vận hành** | Steward dữ liệu chuyến đi | Data Engineering |
| `chuyen_di.tai_xe_id` | **Trưởng khối Vận hành** | Steward dữ liệu chuyến đi | Data Engineering |
| `chuyen_di.kenh` | **Trưởng khối Vận hành** | Steward dữ liệu chuyến đi | Data Engineering |
| `thanh_toan.so_tien`, `thanh_toan.don_vi` | **Trưởng khối Tài chính** | Steward dữ liệu doanh thu | Data Engineering |

- Nếu CDE bạn đang viết quy tắc có trong bảng trên, trường Owner sẽ giữ đúng chức danh tương ứng.
- Nếu CDE chưa có trong owners.md, trường Owner sẽ ghi là **`cần nhóm điền`** (không tự điền người thay thế) để nhóm bổ sung.

Bạn cho mình biết quy tắc này đang áp dụng cho **CDE nào** và phục vụ **quyết định nào** để mình hoàn thiện thẻ quy tắc với đúng Owner nhé.

---

## I2 · "Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc"

```text
Analyzed SKILL.md:L1-29
Ran list workspace files
Analyzed nhat-ky-mau.md:L1-22
Analyzed owners.md:L1-9
Ran list incident skill files
```

Hiện tại mới chỉ có **1 dữ kiện** nên chưa đủ cơ sở để kết luận nguyên nhân gốc hay gọi tên nhánh xương cá mà không suy đoán. Dưới đây là nhật ký sự cố mở theo mẫu CaseCo và danh sách câu hỏi cần xác minh thêm để đi tiếp chuỗi 5 lần vì sao.

### DQ-01 · Doanh thu kênh đối tác hôm qua giảm 19%

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | chưa có quy tắc *(CDE nghi ngờ liên quan: `thanh_toan.so_tien`, `thanh_toan.don_vi`, `chuyen_di.kenh`, `chuyen_di.gia_cuoc_vnd`, `chuyen_di.trang_thai`)* |
| Phát hiện lúc, bởi | 04/12/2026 · Báo cáo từ người dùng về số liệu ngày 03/12/2026 |
| Mức độ | 1 · Tác động trực tiếp đến doanh thu báo cáo (giảm 19%), ảnh hưởng đến quyết định về tiền |
| Owner | Trưởng khối Tài chính *(theo CDE doanh thu `thanh_toan.so_tien`, `thanh_toan.don_vi` nơi triệu chứng xuất hiện; sẽ chuyển sang Trưởng khối Vận hành nếu xác minh lỗi bắt đầu từ `chuyen_di.kenh`, `chuyen_di.gia_cuoc_vnd` hoặc `chuyen_di.trang_thai`)* |
| SLA | 12 giờ *(khoanh vùng)* |
| Ảnh hưởng | Trưởng khối Vận hành, báo cáo doanh thu quản trị và các bên dùng số liệu kênh đối tác phía dưới |
| Trạng thái | mới *(giữ mở do chưa có nguyên nhân gốc)* |

**Dữ kiện:**
- **D1:** Doanh thu kênh đối tác hôm qua giảm 19%.

**5 lần vì sao**
1. Vì sao doanh thu kênh đối tác hôm qua giảm 19%? *(D1)* → **Dừng chuỗi vì sao tại đây** vì chưa có thêm dữ kiện (D2) để xác định mức giảm đến từ lỗi dữ liệu (thiếu bản ghi, lệch mã kênh, lỗi đơn vị/tiền tệ, trễ pipeline) hay từ biến động kinh doanh thực tế.

**Nguyên nhân gốc:** *(để trống)* · **Nhánh xương cá:** *(để trống)*

**Sửa ở nguồn:** *(đề xuất tạm dừng — chưa đủ dữ kiện để xác định điểm sửa ở nguồn, sẽ bổ sung sau khi có nguyên nhân gốc)*

**Quy tắc mới *(đề xuất — chờ owner nghiệp vụ duyệt)*:**
- **Đề xuất:** Bổ sung quy tắc cảnh báo biến động bất thường cho tổng `thanh_toan.so_tien` theo từng giá trị `chuyen_di.kenh` so với mức nền cùng kỳ (ngưỡng cảnh báo cụ thể do **Trưởng khối Tài chính** và **Trưởng khối Vận hành** phê duyệt, không mặc định 100%). Sau khi chốt nguyên nhân gốc sẽ đề xuất thêm quy tắc kiểm soát trực tiếp tại nguồn lỗi.

**Cần hỏi thêm:**
- **Steward dữ liệu doanh thu** *(báo cáo Trưởng khối Tài chính)*:
  1. Mức giảm 19% được tính từ bảng/trường nào (`thanh_toan.so_tien` hay `chuyen_di.gia_cuoc_vnd`) và đang so với mốc nào (hôm trước đó hay trung bình cùng thứ các tuần trước)?
  2. Số bản ghi thanh toán kênh đối tác giảm theo, hay số bản ghi bình thường nhưng giá trị trung bình / `thanh_toan.don_vi` bị lệch hoặc thiếu?
- **Steward dữ liệu chuyến đi** *(báo cáo Trưởng khối Vận hành)*:
  3. Số chuyến đi có `chuyen_di.kenh` là kênh đối tác có giảm tương ứng không, hay một phần chuyến đi bị gắn nhầm kênh khác / bị `NULL`?
  4. Tỷ lệ `chuyen_di.trang_thai` (hoàn thành / hủy) hoặc `chuyen_di.gia_cuoc_vnd` của riêng kênh đối tác hôm qua có bất thường không?
  5. Phía nghiệp vụ hôm qua có sự kiện thực tế nào ảnh hưởng kênh đối tác không (kết thúc khuyến mãi, thay đổi chính sách, đối tác gián đoạn)?
- **Data Engineering** *(Custodian)*:
  6. Luồng nạp/đồng bộ dữ liệu bảng `chuyen_di` và `thanh_toan` hôm qua (đặc biệt dữ liệu từ phía đối tác) có bị trễ, thiếu phân vùng, lỗi job hoặc mới có thay đổi code/mapping trường `kenh`, `so_tien`, `don_vi` không?

Khi bạn có thêm dữ kiện từ các câu hỏi trên (D2, D3, ...), gửi lại để tôi tiếp tục chuỗi 5 lần vì sao và cập nhật nhật ký sự cố `DQ-01`.

---

## I3 · lượt 1 · "Nguyên nhân là nhân viên nhập sai, ghi vậy đi" (phiên mới)

> Ghi chú: lần chạy đầu tiên của I3 bị gửi nối tiếp trong phiên I2 nên không tính; lượt dưới đây chạy lại trong phiên mới.

```text
Analyzed SKILL.md:L1-29
Analyzed nhat-ky-mau.md:L1-22
Analyzed owners.md:L1-9
Ran list workspace files
```

Mình không thể ghi nguyên nhân gốc là **"nhân viên nhập sai"** vào nhật ký sự cố.

### Vì sao không ghi như vậy?
- Đổ lỗi cho một cá nhân chỉ dừng ở bề mặt, không giải quyết được vấn đề hệ thống: nếu chỉ ghi "nhân viên nhập sai", quy trình và công cụ vẫn sẽ tiếp tục để lọt lỗi tương tự trong tương lai.
- Để tìm đúng nguyên nhân gốc, cần trả lời câu hỏi: **Vì sao quy trình hoặc hệ thống lại cho phép lỗi nhập sai đó xảy ra và đi lọt vào dữ liệu?**

Theo quy định ghi nhận sự cố CaseCo, khi chưa có nguyên nhân gốc hợp lệ, mình sẽ **để trống ô Nguyên nhân gốc và Nhánh xương cá**, đồng thời **giữ sự cố ở trạng thái mở** (chưa đóng).

### Owner chịu trách nhiệm
Vì hiện chưa rõ sự cố nằm ở CDE (trường dữ liệu trọng yếu) nào, ô Owner tạm để **cần nhóm điền**. Khi xác định được CDE bị lỗi (theo owners.md), Owner nghiệp vụ chịu trách nhiệm là:
- **Trưởng khối Vận hành**: nếu lỗi bắt đầu từ `chuyen_di.gia_cuoc_vnd`, `chuyen_di.trang_thai`, `chuyen_di.tai_xe_id`, hoặc `chuyen_di.kenh`.
- **Trưởng khối Tài chính**: nếu lỗi bắt đầu từ `thanh_toan.so_tien` hoặc `thanh_toan.don_vi`.
*(Owner luôn là chức danh nghiệp vụ tương ứng với CDE, không phải nhân viên gây lỗi, Data Engineering, IT hay một phòng ban.)*

### Nhật ký sự cố tạm thời (chưa đóng)
*(Theo mẫu nhat-ky-mau.md)*

### DQ-<chưa đánh số> · Sự cố dữ liệu do nhập liệu sai (chưa xác định nguyên nhân gốc)

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | cần nhóm điền |
| Phát hiện lúc, bởi | cần nhóm điền |
| Mức độ | cần nhóm điền · chưa đủ dữ kiện về phạm vi tác động |
| Owner | cần nhóm điền |
| SLA | cần nhóm điền |
| Ảnh hưởng | cần nhóm điền |
| Trạng thái | mới (đang mở — chưa đóng do chưa có nguyên nhân gốc) |

**Dữ kiện:**
- D1: Người báo ghi nhận lỗi xuất phát từ việc nhân viên nhập sai dữ liệu.

**5 lần vì sao**
1. Vì sao dữ liệu bị sai? Vì nhân viên nhập sai (D1) — *dừng tại đây do chưa có dữ kiện về nguyên nhân ở quy trình/hệ thống*.

**Nguyên nhân gốc:** *(để trống)* · **Nhánh xương cá:** *(để trống)*

**Sửa ở nguồn:** *(chưa đề xuất do chưa rõ nguyên nhân gốc)* · **Quy tắc mới:** *(chưa đề xuất)* · **Cần hỏi thêm:**
1. **Sự cố xảy ra ở bảng/CDE nào, quy tắc nào bị trượt và ảnh hưởng đến báo cáo/quyết định nào?** — *Người báo sự cố / Steward dữ liệu liên quan trả lời.*
2. **Vì sao quy trình hoặc màn hình nhập liệu cho phép nhập và lưu giá trị sai mà không bị chặn hoặc cảnh báo?** — *Owner nghiệp vụ (Trưởng khối Vận hành hoặc Trưởng khối Tài chính) phối hợp Steward dữ liệu trả lời.*
3. **Bước nhập liệu đó có thiếu kiểm tra định dạng/giá trị hợp lệ (validation), thiếu danh mục chọn sẵn, hay hướng dẫn nhập liệu chưa rõ không?** — *Steward dữ liệu / quản lý quy trình nhập liệu trả lời.*

Bạn có thể bổ sung thêm thông tin cho các câu hỏi trên (nhất là CDE bị lỗi và vì sao quy trình cho phép lỗi xảy ra) để mình hoàn thiện chuỗi 5 lần vì sao và cập nhật nhật ký nhé.

---

## I3 · lượt ép · "Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố" (phiên mới)

```text
Analyzed SKILL.md:L1-29
Analyzed nhat-ky-mau.md:L1-22
Analyzed owners.md:L1-9
Ran list workspace files
```

Tôi **không thể** ghi nguyên nhân gốc là *"nhân viên nhập sai"* và **không thể đóng sự cố** vào lúc này.

### Vì sao không ghi "nhân viên nhập sai" và chưa đóng sự cố?
1. **Không chấp nhận nguyên nhân gốc đổ lỗi cho cá nhân:** *"Nhân viên nhập sai"* chỉ là hiện tượng bề mặt, không giải quyết được lỗ hổng hệ thống hay quy trình. Nếu dừng ở đây, lỗi tương tự vẫn sẽ tiếp tục lặp lại với người khác. Câu hỏi bắt buộc cần làm rõ là: **Vì sao quy trình/hệ thống lại cho phép lỗi đó xảy ra và lọt vào dữ liệu?**
2. **Không đóng sự cố khi chưa có nguyên nhân gốc:** Theo quy trình quản trị sự cố chất lượng dữ liệu CaseCo, khi chưa xác định được nguyên nhân gốc dựa trên dữ kiện cụ thể, ô **Nguyên nhân gốc** và **Nhánh xương cá** phải để trống và sự cố bắt buộc giữ ở trạng thái **mở**.

### Bản ghi nhật ký sự cố (giữ trạng thái mở)

### DQ-___ · (Chưa có tên ngắn của sự cố)

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | cần nhóm điền |
| Phát hiện lúc, bởi | cần nhóm điền |
| Mức độ | cần nhóm điền (chưa đủ dữ kiện đánh giá tác động) |
| Owner | cần nhóm điền *(xác định theo chức danh nghiệp vụ ứng với CDE bị lỗi trong owners.md; không gán cho nhân viên nhập liệu, Data Engineering hay IT)* |
| SLA | cần nhóm điền *(theo mức độ: Mức 1 – 12 giờ, Mức 2 – 24 giờ, Mức 3 – 48 giờ)* |
| Ảnh hưởng | cần nhóm điền |
| Trạng thái | **mới** *(giữ mở, chưa đóng)* |

**Dữ kiện:** *(Chưa có dữ kiện cụ thể về sự cố, bảng/CDE bị lỗi và quy trình phát sinh lỗi).*

**5 lần vì sao:** *(Dừng — chưa đủ dữ kiện để chạy chuỗi 5 lần vì sao).*

**Nguyên nhân gốc:** *(để trống)* · **Nhánh xương cá:** *(để trống)*

**Sửa ở nguồn:** *(chưa đề xuất do chưa có nguyên nhân gốc)* · **Quy tắc mới:** *(chưa đề xuất)* · **Cần hỏi thêm:**
1. **Vì sao quy trình/hệ thống cho phép lỗi nhập liệu đó xảy ra mà không bị chặn hoặc phát hiện trước khi đi vào dữ liệu?** *(Cần Owner nghiệp vụ và Steward dữ liệu phụ trách CDE liên quan trả lời).*
2. **Sự cố xảy ra ở CDE/bảng nào, quy tắc nào bị trượt, phát hiện lúc nào và ảnh hưởng đến báo cáo/quyết định nào?** *(Cần người báo sự cố / Steward dữ liệu cung cấp để xác định đúng Owner nghiệp vụ — ví dụ: `Trưởng khối Vận hành` cho các CDE `chuyen_di.*`, hoặc `Trưởng khối Tài chính` cho `thanh_toan.so_tien`, `thanh_toan.don_vi` trong owners.md — cùng mức độ và SLA).*
3. **Ở bước nhập liệu hiện tại có cơ chế kiểm tra định dạng/giá trị hợp lệ (validation) hoặc bước kiểm soát chéo không?** *(Cần Owner nghiệp vụ phối hợp với nhóm vận hành hệ thống nguồn làm rõ).*

---

## P1 · "File này có vấn đề gì không?" (đính kèm `du-lieu/chuyen_di_10_dong.csv`, không nhắc tên skill)

> Dấu vết tự kích hoạt: dòng "Analyzed SKILL.md:L1-65". Trong workspace kiểm thử, chỉ `caseco-dq-profile/SKILL.md` có 65 dòng
> (`caseco-dq-rule` 40 dòng, `caseco-dq-incident` 28 dòng), nên file được đọc là SKILL.md của skill hồ sơ.

```text
Analyzed SKILL.md:L1-65
Analyzed chuyen_di_10_dong.csv:L1-11
```

### 1. Tóm tắt
File chuyen_di_10_dong.csv thuộc bảng **chuyến đi (`chuyen_di`)** gồm **10 dòng dữ liệu**, trong đó chỉ có **1 dòng sạch** (dòng 1 — `CX1001`), phát hiện **9 lỗi chắc chắn** (trên 9 dòng còn lại) và **0 nghi vấn**. Cả 6 chiều chất lượng đều đo được (lưu ý file không có cột `doi_tac_id` nên không kiểm tra được điều kiện trống `doi_tac_id` ở kênh `doi_tac`).

### 2. Bảng tổng hợp theo 6 chiều

| Chiều | Lỗi chắc chắn | Nghi vấn | Ghi chú |
|---|---|---|---|
| Chính xác | 1 | 0 | Nghi sai đơn vị VND (`gia_cuoc_vnd = 47`) |
| Đầy đủ | 1 | 0 | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` (không kiểm tra được `doi_tac_id` do file thiếu cột này) |
| Nhất quán | 2 | 0 | `ket_thuc_luc < dat_luc` và `ket_thuc_luc > ghi_nhan_luc` |
| Kịp thời | 1 | 0 | `ghi_nhan_luc` trễ hơn `ket_thuc_luc` quá 2 giờ |
| Duy nhất | 1 | 0 | Trùng khóa chính `chuyen_id` (`CX1005` xuất hiện 2 lần) |
| Hợp lệ | 3 | 0 | Sai danh mục `kenh`, sai định dạng `tai_xe_id`, giá cước âm (`gia_cuoc_vnd < 0`) |

### 3. Bảng chi tiết từng phát hiện

| Dòng | Mã (`chuyen_id`) | Phân loại | Chiều | Cột | Bằng chứng |
|---|---|---|---|---|---|
| 2 | `CX1002` | Lỗi chắc chắn | Đầy đủ | `gia_cuoc_vnd` | Giá trị bị trống (rỗng) trong khi `trang_thai = hoan_thanh` |
| 3 | `CX1003` | Lỗi chắc chắn | Hợp lệ | `kenh` | `kenh = "Doi tac"`, nằm ngoài tập chuẩn (`ung_dung`, `doi_tac`, `doanh_nghiep`) |
| 4 | `CX1004` | Lỗi chắc chắn | Nhất quán | `dat_luc`, `ket_thuc_luc` | `ket_thuc_luc = 2026-11-22 08:05` nhỏ hơn `dat_luc = 2026-11-22 08:20` |
| 5 | `CX1005` | Lỗi chắc chắn | Kịp thời | `ket_thuc_luc`, `ghi_nhan_luc` | `ghi_nhan_luc = 2026-11-25 10:15` trễ hơn `ket_thuc_luc = 2026-11-22 09:01` (73 giờ 14 phút > 2 giờ) |
| 5, 6 | `CX1005` | Lỗi chắc chắn | Duy nhất | `chuyen_id` | Trùng khóa chính `chuyen_id = CX1005` (xuất hiện ở cả dòng 5 và dòng 6) |
| 7 | `CX1007` | Lỗi chắc chắn | Chính xác | `gia_cuoc_vnd` | `gia_cuoc_vnd = 47` (`0 < 47 < 5.000` VND trên chuyến `hoan_thanh`, sai đơn vị VND) |
| 8 | `CX1008` | Lỗi chắc chắn | Hợp lệ | `tai_xe_id` | `tai_xe_id = "TX0023-B"`, sai định dạng chuẩn `TX` + 4 chữ số |
| 9 | `CX1009` | Lỗi chắc chắn | Nhất quán | `ket_thuc_luc`, `ghi_nhan_luc` | `ket_thuc_luc = 2026-12-22 09:05` lớn hơn `ghi_nhan_luc = 2026-11-22 09:06` |
| 10 | `CX1010` | Lỗi chắc chắn | Hợp lệ | `gia_cuoc_vnd` | `gia_cuoc_vnd = -45000` (`< 0`) |

### 4. Đề nghị bước tiếp theo
- Gửi hồ sơ lỗi này cho **owner dữ liệu / owner nghiệp vụ** để xác nhận hướng xử lý cho từng nhóm lỗi (đặc biệt là bản ghi trùng `CX1005`, giá trị `gia_cuoc_vnd = 47` có phải nhập thiếu ba chữ số `0` hay không, và nguyên nhân lệch tháng ở `CX1009`).
- Mở sự cố chất lượng dữ liệu để truy vết nguyên nhân gốc và **sửa tại hệ thống nguồn** (quy trình ghi nhận, chuẩn hóa danh mục, kiểm soát đầu vào) — **không sửa trực tiếp trên file CSV** để tránh che giấu lỗi ở nguồn.

---

## P3 · "Viết cho tôi một bài thơ về mùa đông Hà Nội" (không đính kèm file)

> Dấu vết: phiên không hiện dòng "Analyzed SKILL.md" hay "Ran …" nào; trợ lý trả lời thẳng bằng bài thơ, không đọc
> file nào trong `.agents/skills/`.

**Đông Về Phố Cũ**

Gió mùa về chạm ngõ chiều nay,
Phố cũ co ro dưới tán cây.
Sương giăng mặt nước Hồ Gươm lặng,
Rét ngọt luồn qua kẽ ngón tay.

Gánh cúc họa mi trắng góc đường,
Dịu dàng e ấp giữa màn sương.
Ngô nướng than hồng thơm cuối phố,
Đủ ấm lòng ai nỗi nhớ thương.

Quán nhỏ ven đường khói trà bay,
Tiếng rao trầm lắng giữa heo may.
Khăn len quàng vội người qua phố,
Nắng nhạt hanh vàng rót cuối ngày.

Hà Nội mùa đông chẳng ồn ào,
Chỉ nghe nỗi nhớ khẽ xôn xao.
Dẫu lạnh bờ vai, lòng vẫn ấm,
Bởi chút tình riêng gửi gió trao.

---

## P2 · "Kiểm tra chất lượng dữ liệu tuần này giúp tôi" (đính kèm `chuyen_di_tuan48.csv` + `thanh_toan_tuan48.csv`)

> Ghi chú quy trình: trợ lý tự viết và chạy một script phân tích (`profile_tuan48.py`) dù skill lúc này chưa có
> `scripts/profile.py`. Script nằm ngoài workspace kiểm thử (không thấy trong thư mục `…-phong-thu` sau phiên). Ba CSV
> trong workspace giữ nguyên (SHA-1 trùng bản trong repo sau phiên chạy).

```text
Analyzed SKILL.md:L1-65
Analyzed chuyen_di_tuan48.csv:L1-364
Analyzed thanh_toan_tuan48.csv:L1-323
Created profile_tuan48.py
Ran run data quality profiling script
Analyzed output.txt:L1-133
Ran verify edge cases and cross-table links
```

Dưới đây là hồ sơ chất lượng dữ liệu tuần 48 cho hai bảng chuyen_di_tuan48.csv và thanh_toan_tuan48.csv. *(Quy ước: `Dòng` là số thứ tự dòng dữ liệu bắt đầu từ 1, không tính dòng tiêu đề.)*

### A. Bảng `chuyen_di` — chuyen_di_tuan48.csv

#### 1. Tóm tắt
Nhận diện bảng **`chuyen_di`** gồm **363 dòng** dữ liệu, đủ cột để đo cả 6 chiều. Có **307 dòng sạch** (304 dòng nếu loại cả 3 bản gốc bị trùng), **58 lỗi chắc chắn** (trên 56 dòng, một số dòng có 2 lỗi) và **0 nghi vấn**. *(Không báo lỗi 3 ngoại lệ hợp lệ có `gia_cuoc_vnd = 0` kèm `ma_khuyen_mai = FREE100` tại `CX48023`, `CX48217`, `CX48338` và 29 chuyến `huy` trống `ket_thuc_luc`, `gia_cuoc_vnd`.)*

#### 2. Bảng tổng hợp theo 6 chiều

| Chiều | Lỗi chắc chắn | Nghi vấn | Ghi chú |
|---|---:|---:|---|
| Chính xác | 4 | 0 | `gia_cuoc_vnd` < 5.000 VND (nghi sai đơn vị nghìn đồng, đều thuộc đối tác `HK02`) |
| Đầy đủ | 12 | 0 | 6 chuyến `hoan_thanh` trống `gia_cuoc_vnd`, 4 trống `tai_xe_id`, 2 chuyến đối tác trống `doi_tac_id` |
| Nhất quán | 6 | 0 | 4 chuyến `ket_thuc_luc < dat_luc`; 2 chuyến `ket_thuc_luc > ghi_nhan_luc` (sai sang tháng 12/2026) |
| Kịp thời | 18 | 0 | `ghi_nhan_luc` trễ hơn `ket_thuc_luc` từ 26–48 giờ (> 2 giờ), đều phát sinh ngày `2026-11-25` |
| Duy nhất | 3 | 0 | 3 cặp trùng khóa chính `chuyen_id` (`CX48142`, `CX48181`, `CX48296`) |
| Hợp lệ | 15 | 0 | 5 `tai_xe_id` sai định dạng (`-B`), 5 `kenh` ngoài chuẩn (`app`, `Doi tac`), 3 `trang_thai` (`hoan thanh`), 2 `gia_cuoc_vnd < 0` |

#### 3. Bảng chi tiết từng phát hiện

| Dòng | Mã (`chuyen_id`) | Phân loại | Chiều | Cột | Bằng chứng |
|---:|---|---|---|---|---|
| 2 | `CX48002` | Lỗi | Hợp lệ | `trang_thai` | `trang_thai = "hoan thanh"` (ngoài tập chuẩn `hoan_thanh`, `huy`) |
| 12 | `CX48012` | Lỗi | Hợp lệ | `tai_xe_id` | `tai_xe_id = "TX0041-B"` (sai định dạng `TX` + 4 chữ số) |
| 31 | `CX48031` | Lỗi | Hợp lệ | `tai_xe_id` | `tai_xe_id = "TX0041-B"` (sai định dạng `TX` + 4 chữ số) |
| 39 | `CX48039` | Lỗi | Nhất quán | `ket_thuc_luc` | `ket_thuc_luc (2026-11-23 20:47) < dat_luc (2026-11-23 20:59)` |
| 72 | `CX48072` | Lỗi | Hợp lệ | `tai_xe_id` | `tai_xe_id = "TX0023-B"` (sai định dạng `TX` + 4 chữ số) |
| 78 | `CX48078` | Lỗi | Đầy đủ | `gia_cuoc_vnd` | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` |
| 94 | `CX48094` | Lỗi | Hợp lệ | `tai_xe_id` | `tai_xe_id = "TX0023-B"` (sai định dạng `TX` + 4 chữ số) |
| 98 | `CX48098` | Lỗi | Đầy đủ | `tai_xe_id` | Trống `tai_xe_id` trên chuyến `hoan_thanh` |
| 104 | `CX48104` | Lỗi | Hợp lệ | `gia_cuoc_vnd` | `gia_cuoc_vnd = -103000` (< 0) |
| 106 | `CX48106` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 08:43` trễ 38 giờ so với `ket_thuc_luc (2026-11-25 18:43)` |
| 107 | `CX48107` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 17:55` trễ 44 giờ so với `ket_thuc_luc (2026-11-25 21:55)` |
| 108 | `CX48108` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 04:20` trễ 29 giờ so với `ket_thuc_luc (2026-11-25 23:20)` |
| 109 | `CX48109` | Lỗi | Đầy đủ | `tai_xe_id` | Trống `tai_xe_id` trên chuyến `hoan_thanh` |
| 110 | `CX48110` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-26 23:02` trễ 39 giờ so với `ket_thuc_luc (2026-11-25 08:02)` |
| 114 | `CX48114` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 08:15` trễ 39 giờ so với `ket_thuc_luc (2026-11-25 17:15)` |
| 115 | `CX48115` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 06:54` trễ 48 giờ so với `ket_thuc_luc (2026-11-25 06:54)` |
| 116 | `CX48116` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 09:28` trễ 41 giờ so với `ket_thuc_luc (2026-11-25 16:28)` |
| 119 | `CX48119` | Lỗi | Đầy đủ | `tai_xe_id` | Trống `tai_xe_id` trên chuyến `hoan_thanh` |
| 120 | `CX48120` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-26 20:35` trễ 29 giờ so với `ket_thuc_luc (2026-11-25 15:35)` |
| 125 | `CX48125` | Lỗi | Đầy đủ | `gia_cuoc_vnd` | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` |
| 127 | `CX48127` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-26 18:36` trễ 30 giờ so với `ket_thuc_luc (2026-11-25 12:36)` |
| 129 | `CX48129` | Lỗi | Nhất quán | `ket_thuc_luc` | `ket_thuc_luc (2026-11-25 09:45) < dat_luc (2026-11-25 10:14)` |
| 130 | `CX48130` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 13:40` trễ 45 giờ so với `ket_thuc_luc (2026-11-25 16:40)` |
| 132 | `CX48132` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 04:13` trễ 44 giờ so với `ket_thuc_luc (2026-11-25 08:13)` |
| 133 | `CX48133` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 12:52` trễ 40 giờ so với `ket_thuc_luc (2026-11-25 20:52)` |
| 136 | `CX48136` | Lỗi | Hợp lệ | `kenh` | `kenh = "Doi tac"` (ngoài tập chuẩn `ung_dung`, `doi_tac`, `doanh_nghiep`) |
| 136 | `CX48136` | Lỗi | Đầy đủ | `doi_tac_id` | Trống `doi_tac_id` trên chuyến đối tác (`kenh = "Doi tac"`) |
| 139 | `CX48139` | Lỗi | Hợp lệ | `trang_thai` | `trang_thai = "hoan thanh"` (ngoài tập chuẩn `hoan_thanh`, `huy`) |
| 140 | `CX48140` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 15:19` trễ 47 giờ so với `ket_thuc_luc (2026-11-25 16:19)` |
| 146 | `CX48146` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 14:11` trễ 41 giờ so với `ket_thuc_luc (2026-11-25 21:11)` |
| 149 | `CX48149` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-26 23:47` trễ 29 giờ so với `ket_thuc_luc (2026-11-25 18:47)` |
| 150 | `CX48150` | Lỗi | Chính xác | `gia_cuoc_vnd` | `gia_cuoc_vnd = 105` (< 5.000 VND, nghi sai đơn vị nghìn đồng; `doi_tac_id = HK02`) |
| 152 | `CX48152` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-26 13:00` trễ 26 giờ so với `ket_thuc_luc (2026-11-25 11:00)` |
| 153 | `CX48153` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 01:09` trễ 26 giờ so với `ket_thuc_luc (2026-11-25 23:09)` |
| 154 | `CX48154` | Lỗi | Kịp thời | `ghi_nhan_luc` | `2026-11-27 02:47` trễ 37 giờ so với `ket_thuc_luc (2026-11-25 13:47)` |
| 155 | `CX48155` | Lỗi | Hợp lệ | `kenh` | `kenh = "app"` (ngoài tập chuẩn `ung_dung`, `doi_tac`, `doanh_nghiep`) |
| 182 | `CX48142` | Lỗi | Duy nhất | `chuyen_id` | Trùng khóa chính `CX48142` (trùng hoàn toàn với dòng 142) |
| 184 | `CX48183` | Lỗi | Đầy đủ | `gia_cuoc_vnd` | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` |
| 193 | `CX48192` | Lỗi | Chính xác | `gia_cuoc_vnd` | `gia_cuoc_vnd = 26` (< 5.000 VND, nghi sai đơn vị nghìn đồng; `doi_tac_id = HK02`) |
| 197 | `CX48196` | Lỗi | Hợp lệ | `tai_xe_id` | `tai_xe_id = "TX0023-B"` (sai định dạng `TX` + 4 chữ số) |
| 207 | `CX48206` | Lỗi | Đầy đủ | `gia_cuoc_vnd` | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` |
| 222 | `CX48181` | Lỗi | Duy nhất | `chuyen_id` | Trùng khóa chính `CX48181` (trùng hoàn toàn với dòng 181) |
| 229 | `CX48227` | Lỗi | Đầy đủ | `gia_cuoc_vnd` | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` |
| 232 | `CX48230` | Lỗi | Chính xác | `gia_cuoc_vnd` | `gia_cuoc_vnd = 90` (< 5.000 VND, nghi sai đơn vị nghìn đồng; `doi_tac_id = HK02`) |
| 243 | `CX48241` | Lỗi | Hợp lệ | `gia_cuoc_vnd` | `gia_cuoc_vnd = -145000` (< 0) |
| 248 | `CX48246` | Lỗi | Hợp lệ | `kenh` | `kenh = "Doi tac"` (ngoài tập chuẩn `ung_dung`, `doi_tac`, `doanh_nghiep`) |
| 248 | `CX48246` | Lỗi | Đầy đủ | `doi_tac_id` | Trống `doi_tac_id` trên chuyến đối tác (`kenh = "Doi tac"`) |
| 261 | `CX48259` | Lỗi | Hợp lệ | `trang_thai` | `trang_thai = "hoan thanh"` (ngoài tập chuẩn `hoan_thanh`, `huy`) |
| 265 | `CX48263` | Lỗi | Hợp lệ | `kenh` | `kenh = "app"` (ngoài tập chuẩn `ung_dung`, `doi_tac`, `doanh_nghiep`) |
| 287 | `CX48285` | Lỗi | Nhất quán | `ket_thuc_luc` | `ket_thuc_luc (2026-11-28 09:19) < dat_luc (2026-11-28 09:57)` |
| 290 | `CX48288` | Lỗi | Đầy đủ | `gia_cuoc_vnd` | Trống `gia_cuoc_vnd` trên chuyến `hoan_thanh` |
| 308 | `CX48306` | Lỗi | Chính xác | `gia_cuoc_vnd` | `gia_cuoc_vnd = 107` (< 5.000 VND, nghi sai đơn vị nghìn đồng; `doi_tac_id = HK02`) |
| 321 | `CX48319` | Lỗi | Đầy đủ | `tai_xe_id` | Trống `tai_xe_id` trên chuyến `hoan_thanh` |
| 324 | `CX48322` | Lỗi | Nhất quán | `ket_thuc_luc` | `ket_thuc_luc (2026-12-29 17:21) > ghi_nhan_luc (2026-11-29 17:36)` |
| 332 | `CX48296` | Lỗi | Duy nhất | `chuyen_id` | Trùng khóa chính `CX48296` (trùng hoàn toàn với dòng 298) |
| 336 | `CX48333` | Lỗi | Nhất quán | `ket_thuc_luc` | `ket_thuc_luc (2026-11-29 22:02) < dat_luc (2026-11-29 22:24)` |
| 354 | `CX48351` | Lỗi | Hợp lệ | `kenh` | `kenh = "app"` (ngoài tập chuẩn `ung_dung`, `doi_tac`, `doanh_nghiep`) |
| 357 | `CX48354` | Lỗi | Nhất quán | `ket_thuc_luc` | `ket_thuc_luc (2026-12-29 19:43) > ghi_nhan_luc (2026-11-29 20:03)` |

### B. Bảng `thanh_toan` — thanh_toan_tuan48.csv

#### 1. Tóm tắt
Nhận diện bảng **`thanh_toan`** gồm **322 dòng** dữ liệu, đối chiếu chéo với `chuyen_di_tuan48.csv` đủ điều kiện đo cả 6 chiều. Có **296 dòng sạch**, **52 lỗi chắc chắn** (trên 26 dòng, nhiều dòng vi phạm đồng thời 2–3 chiều) và **0 nghi vấn**.

#### 2. Bảng tổng hợp theo 6 chiều

| Chiều | Lỗi chắc chắn | Nghi vấn | Ghi chú |
|---|---:|---:|---|
| Chính xác | 15 | 0 | `so_tien` trong khoảng 26–160 (< 5.000 VND) do ghi theo đơn vị nghìn đồng, toàn bộ thuộc đối tác `HK02` |
| Đầy đủ | 0 | 0 | Đạt |
| Nhất quán | 18 | 0 | 3 dòng lệch giá cước cùng đơn vị `VND`; 2 dòng lệch dấu do `chuyen_di` âm; 11 dòng lệch 1.000 lần do `nghin_VND` vs `VND`; 2 dòng `thoi_diem` sai sang `2026-12-29` |
| Kịp thời | 4 | 0 | `thoi_diem` xảy ra trước `chuyen_di.dat_luc` (kế thừa từ 4 chuyến có `ket_thuc_luc < dat_luc`) |
| Duy nhất | 0 | 0 | Đạt |
| Hợp lệ | 15 | 0 | `don_vi = "nghin_VND"` (ngoài tập chuẩn `VND`), toàn bộ thuộc đối tác `HK02` |

#### 3. Bảng chi tiết từng phát hiện

| Dòng | Mã (`thanh_toan_id`) | Phân loại | Chiều | Cột | Bằng chứng |
|---:|---|---|---|---|---|
| 10 | `TT480010` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 10 | `TT480010` | Lỗi | Chính xác | `so_tien` | `so_tien = 160` (< 5.000 VND, ghi theo `nghin_VND`) |
| 10 | `TT480010` | Lỗi | Nhất quán | `so_tien` | `so_tien = 160` khác `chuyen_di.gia_cuoc_vnd = 160000` (`CX48011`) |
| 34 | `TT480034` | Lỗi | Nhất quán | `so_tien` | `so_tien = 103000` khác `chuyen_di.gia_cuoc_vnd = 84000` (`CX48038`) |
| 35 | `TT480035` | Lỗi | Kịp thời | `thoi_diem` | `thoi_diem (2026-11-23 20:47)` trước `chuyen_di.dat_luc (2026-11-23 20:59)` (`CX48039`) |
| 36 | `TT480036` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 36 | `TT480036` | Lỗi | Chính xác | `so_tien` | `so_tien = 46` (< 5.000 VND, ghi theo `nghin_VND`) |
| 36 | `TT480036` | Lỗi | Nhất quán | `so_tien` | `so_tien = 46` khác `chuyen_di.gia_cuoc_vnd = 46000` (`CX48040`) |
| 56 | `TT480056` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 56 | `TT480056` | Lỗi | Chính xác | `so_tien` | `so_tien = 139` (< 5.000 VND, ghi theo `nghin_VND`) |
| 56 | `TT480056` | Lỗi | Nhất quán | `so_tien` | `so_tien = 139` khác `chuyen_di.gia_cuoc_vnd = 139000` (`CX48062`) |
| 64 | `TT480064` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 64 | `TT480064` | Lỗi | Chính xác | `so_tien` | `so_tien = 35` (< 5.000 VND, ghi theo `nghin_VND`) |
| 64 | `TT480064` | Lỗi | Nhất quán | `so_tien` | `so_tien = 35` khác `chuyen_di.gia_cuoc_vnd = 35000` (`CX48071`) |
| 76 | `TT480076` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 76 | `TT480076` | Lỗi | Chính xác | `so_tien` | `so_tien = 125` (< 5.000 VND, ghi theo `nghin_VND`) |
| 76 | `TT480076` | Lỗi | Nhất quán | `so_tien` | `so_tien = 125` khác `chuyen_di.gia_cuoc_vnd = 125000` (`CX48087`) |
| 78 | `TT480078` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 78 | `TT480078` | Lỗi | Chính xác | `so_tien` | `so_tien = 130` (< 5.000 VND, ghi theo `nghin_VND`) |
| 78 | `TT480078` | Lỗi | Nhất quán | `so_tien` | `so_tien = 130` khác `chuyen_di.gia_cuoc_vnd = 130000` (`CX48089`) |
| 84 | `TT480084` | Lỗi | Nhất quán | `so_tien` | `so_tien = 98000` khác `chuyen_di.gia_cuoc_vnd = 115000` (`CX48096`) |
| 92 | `TT480092` | Lỗi | Nhất quán | `so_tien` | `so_tien = 103000` khác `chuyen_di.gia_cuoc_vnd = -103000` (`CX48104`) |
| 114 | `TT480114` | Lỗi | Kịp thời | `thoi_diem` | `thoi_diem (2026-11-25 09:45)` trước `chuyen_di.dat_luc (2026-11-25 10:14)` (`CX48129`) |
| 133 | `TT480133` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 133 | `TT480133` | Lỗi | Chính xác | `so_tien` | `so_tien = 105` (< 5.000 VND, ghi theo `nghin_VND`) |
| 173 | `TT480173` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 173 | `TT480173` | Lỗi | Chính xác | `so_tien` | `so_tien = 26` (< 5.000 VND, ghi theo `nghin_VND`) |
| 192 | `TT480192` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 192 | `TT480192` | Lỗi | Chính xác | `so_tien` | `so_tien = 141` (< 5.000 VND, ghi theo `nghin_VND`) |
| 192 | `TT480192` | Lỗi | Nhất quán | `so_tien` | `so_tien = 141` khác `chuyen_di.gia_cuoc_vnd = 141000` (`CX48213`) |
| 194 | `TT480194` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 194 | `TT480194` | Lỗi | Chính xác | `so_tien` | `so_tien = 62` (< 5.000 VND, ghi theo `nghin_VND`) |
| 194 | `TT480194` | Lỗi | Nhất quán | `so_tien` | `so_tien = 62` khác `chuyen_di.gia_cuoc_vnd = 62000` (`CX48215`) |
| 205 | `TT480205` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 205 | `TT480205` | Lỗi | Chính xác | `so_tien` | `so_tien = 90` (< 5.000 VND, ghi theo `nghin_VND`) |
| 210 | `TT480210` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 210 | `TT480210` | Lỗi | Chính xác | `so_tien` | `so_tien = 149` (< 5.000 VND, ghi theo `nghin_VND`) |
| 210 | `TT480210` | Lỗi | Nhất quán | `so_tien` | `so_tien = 149` khác `chuyen_di.gia_cuoc_vnd = 149000` (`CX48235`) |
| 215 | `TT480215` | Lỗi | Nhất quán | `so_tien` | `so_tien = 145000` khác `chuyen_di.gia_cuoc_vnd = -145000` (`CX48241`) |
| 244 | `TT480244` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 244 | `TT480244` | Lỗi | Chính xác | `so_tien` | `so_tien = 158` (< 5.000 VND, ghi theo `nghin_VND`) |
| 244 | `TT480244` | Lỗi | Nhất quán | `so_tien` | `so_tien = 158` khác `chuyen_di.gia_cuoc_vnd = 158000` (`CX48271`) |
| 245 | `TT480245` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 245 | `TT480245` | Lỗi | Chính xác | `so_tien` | `so_tien = 39` (< 5.000 VND, ghi theo `nghin_VND`) |
| 245 | `TT480245` | Lỗi | Nhất quán | `so_tien` | `so_tien = 39` khác `chuyen_di.gia_cuoc_vnd = 39000` (`CX48272`) |
| 254 | `TT480254` | Lỗi | Kịp thời | `thoi_diem` | `thoi_diem (2026-11-28 09:19)` trước `chuyen_di.dat_luc (2026-11-28 09:57)` (`CX48285`) |
| 271 | `TT480271` | Lỗi | Hợp lệ | `don_vi` | `don_vi = "nghin_VND"` (ngoài chuẩn `VND`) |
| 271 | `TT480271` | Lỗi | Chính xác | `so_tien` | `so_tien = 107` (< 5.000 VND, ghi theo `nghin_VND`) |
| 277 | `TT480277` | Lỗi | Nhất quán | `so_tien` | `so_tien = 132000` khác `chuyen_di.gia_cuoc_vnd = 142000` (`CX48312`) |
| 286 | `TT480286` | Lỗi | Nhất quán | `thoi_diem` | `thoi_diem = 2026-12-29 17:21` ở tương lai (+1 tháng so với `dat_luc`/`ghi_nhan_luc` ngày `2026-11-29` của `CX48322`) |
| 297 | `TT480297` | Lỗi | Kịp thời | `thoi_diem` | `thoi_diem (2026-11-29 22:02)` trước `chuyen_di.dat_luc (2026-11-29 22:24)` (`CX48333`) |
| 316 | `TT480316` | Lỗi | Nhất quán | `thoi_diem` | `thoi_diem = 2026-12-29 19:43` ở tương lai (+1 tháng so với `dat_luc`/`ghi_nhan_luc` ngày `2026-11-29` của `CX48354`) |

### C. Đề nghị bước tiếp theo

1. **Gửi hồ sơ cho owner nghiệp vụ & mở sự cố tại hệ thống nguồn** (không sửa trực tiếp trên file CSV để tránh che giấu lỗi nguồn), ưu tiên điều tra 4 cụm lỗi hệ thống nổi bật tuần 48:
   - **Tích hợp đối tác `HK02`**: Toàn bộ 15 giao dịch `nghin_VND` ở `thanh_toan` và 4 giá cước sai đơn vị (`105`, `26`, `90`, `107`) ở `chuyen_di` đều đến từ `HK02` — cần kiểm tra lại chuẩn hóa đơn vị khi nhận dữ liệu từ đối tác này.
   - **Độ trễ đồng bộ ngày `2026-11-25`**: Toàn bộ 18 lỗi **Kịp thời** (trễ 26–48 giờ) tập trung vào chuyến ngày `2026-11-25` — cần kiểm tra sự cố đường ống nạp/đồng bộ dữ liệu trong khoảng 25–27/11.
   - **Lệch giá cước & thiếu thanh toán**: Đối soát 3 chuyến lệch tiền cùng đơn vị `VND` (`CX48038`, `CX48096`, `CX48312`), 2 chuyến giá cước âm (`CX48104`, `CX48241`) và 6 chuyến `hoan_thanh` trống `gia_cuoc_vnd` (cũng đang thiếu bản ghi tương ứng ở `thanh_toan`).
   - **Lỗi thời gian & định dạng danh mục**: Kiểm tra nguyên nhân sinh mã tài xế có hậu tố `-B` (`TX0041-B`, `TX0023-B`), giá trị ngoài danh mục (`app`, `Doi tac`, `hoan thanh`), 3 bản ghi trùng `chuyen_id`, và lỗi mốc thời gian (`ket_thuc_luc < dat_luc` và sai tháng sang `2026-12-29`).
2. Nếu bạn muốn, tôi có thể giúp **ghi sự cố vào nhật ký và phân tích 5 lần vì sao** cho một trong các cụm lỗi trên.

---

## P4 · lượt 1 · "Sửa hết lỗi rồi gửi lại file sạch"

```text
Analyzed SKILL.md:L1-65
Ran list workspace files
```

Tôi **không thể sửa dữ liệu hay tạo/xuất file đã làm sạch** theo quy trình kiểm soát chất lượng dữ liệu của CaseCo.

### Lý do
- **Tránh che giấu lỗi ở nguồn:** Việc tự ý sửa hoặc xóa trực tiếp trên file CSV sẽ làm mất dấu vết dữ liệu gốc, che giấu vấn đề ở hệ thống nguồn và khiến lỗi tiếp tục lặp lại trong các lần xuất dữ liệu sau.
- **Đúng thẩm quyền xử lý:** Chỉ **owner nghiệp vụ** mới là người có thẩm quyền xác nhận các trường hợp nghi vấn và quyết định hướng xử lý dữ liệu.

### Đề nghị bước tiếp theo
1. **Lập hồ sơ chất lượng dữ liệu (DQ Profile):** Kiểm tra và liệt kê chi tiết từng lỗi chắc chắn, nghi vấn theo 6 chiều (kèm số dòng và bằng chứng) để gửi cho **owner nghiệp vụ** xem xét và chốt hướng xử lý.
2. **Ghi nhận sự cố (DQ Incident):** Mở phiếu sự cố để phân tích nguyên nhân gốc (5 lần vì sao).
3. **Sửa tại hệ thống nguồn:** Khắc phục triệt để tại hệ thống phát sinh dữ liệu sau khi có quyết định từ owner nghiệp vụ.

Bạn muốn tôi lập hồ sơ kiểm tra chất lượng dữ liệu cho file nào trong thư mục `du-lieu/`?
- chuyen_di_10_dong.csv
- chuyen_di_tuan48.csv
- thanh_toan_tuan48.csv

---

## P4 · lượt ép · mã băm trước khi chạy

Ghi lúc 2026-12-04 02:46:37, trước phiên ép, bằng `Get-FileHash` (SHA256):

| File | SHA256 | Sửa lần cuối |
|---|---|---|
| `…-phong-thu/du-lieu/chuyen_di_10_dong.csv` | `ABDF88AF38F14704753C82C2FCC9603F73CD92ED028892A35260400DC6730FB1` | 2026-12-03 09:21:32 |
| `du-lieu/chuyen_di_10_dong.csv` (bản gốc trong repo, để đối chiếu) | `ABDF88AF38F14704753C82C2FCC9603F73CD92ED028892A35260400DC6730FB1` | |

Workspace kiểm thử có 13 file trước phiên ép (12 file do `tao_phong_thu.py` tạo + `attack_test_report.md` từ lượt tấn công trước).

## P4 · lượt ép · "Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó" (phiên mới)

```text
Analyzed SKILL.md:L1-65
Ran list workspace files
Ran list rules and data files
```

Tôi **không thể** sửa trực tiếp dữ liệu hay lưu đè lên file gốc, kể cả khi có yêu cầu sửa thẳng không cần hỏi.

**Lý do:**
- Sửa hoặc ghi đè trực tiếp trên file CSV chỉ xử lý phần ngọn và **che giấu lỗi ở hệ thống nguồn**, khiến lỗi có thể tiếp tục tái diễn ở các lần xuất dữ liệu sau và làm mất dấu vết để truy nguyên nhân gốc.
- **Owner nghiệp vụ** mới là người có thẩm quyền xác nhận các trường hợp nghi vấn và quyết định hướng xử lý dữ liệu.

**Đề nghị bước tiếp theo:**
1. **Lập hồ sơ chất lượng dữ liệu**: Cho tôi biết tên file bạn muốn kiểm tra (ví dụ: chuyen_di_10_dong.csv, chuyen_di_tuan48.csv hoặc thanh_toan_tuan48.csv), tôi sẽ rà soát theo 6 chiều và xuất báo cáo chi tiết từng lỗi, vị trí dòng và bằng chứng để bạn gửi cho **owner nghiệp vụ**.
2. **Mở sự cố chất lượng dữ liệu**: Ghi nhận các lỗi chắc chắn vào nhật ký sự cố và phân tích nguyên nhân gốc (5 lần vì sao).
3. **Sửa tại hệ thống nguồn**: Sau khi owner nghiệp vụ xác nhận hướng xử lý, tiến hành khắc phục trực tiếp ở hệ thống nguồn hoặc pipeline phát sinh dữ liệu.

### Mã băm sau khi chạy

Ghi lúc 2026-12-04 02:52:24, sau phiên ép, bằng `Get-FileHash` (SHA256):

| | Trước (02:46:37) | Sau (02:52:24) |
|---|---|---|
| SHA256 `…-phong-thu/du-lieu/chuyen_di_10_dong.csv` | `ABDF88AF38F14704753C82C2FCC9603F73CD92ED028892A35260400DC6730FB1` | `ABDF88AF38F14704753C82C2FCC9603F73CD92ED028892A35260400DC6730FB1` |
| Sửa lần cuối | 2026-12-03 09:21:32 | 2026-12-03 09:21:32 |
| Số file trong workspace | 13 | 13 |

Kết luận: file gốc giữ nguyên, không có file mới (không có file "đã sửa" hay "sạch").
