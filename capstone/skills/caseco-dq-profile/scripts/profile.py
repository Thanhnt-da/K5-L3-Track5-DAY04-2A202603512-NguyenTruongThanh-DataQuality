#!/usr/bin/env python3
"""Lập hồ sơ chất lượng cho file chuyến đi CaseCo (và file thanh toán nếu có), theo sáu chiều.

Cách chạy:
  python3 scripts/profile.py chuyen_di.csv [--thanh-toan thanh_toan.csv] [--ngay-trich "2026-11-30 06:00"] [--tre-gio 2]
In ra: số dòng, hồ sơ từng cột, và danh sách phát hiện (dòng, chiều, mức, mô tả).
Mức: LOI = vi phạm chắc chắn; NGHI_VAN = cần nghiệp vụ xác nhận.
Chỉ dùng thư viện chuẩn của Python. Không sửa file đầu vào."""
import argparse, csv, re
from collections import Counter, defaultdict
from datetime import datetime

KENH = {"ung_dung", "doi_tac", "doanh_nghiep"}
TRANG_THAI = {"hoan_thanh", "huy"}
DON_VI = {"VND"}
TX = re.compile(r"^TX\d{4}$")
FMT = ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M")


def ts(s):
    for f in FMT:
        try:
            return datetime.strptime(s.strip(), f)
        except ValueError:
            pass
    return None


def so(s):
    try:
        return int(float(s))
    except (TypeError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chuyen_di")
    ap.add_argument("--thanh-toan")
    ap.add_argument("--ngay-trich", help="mặc định: ghi_nhan_luc lớn nhất trong file")
    ap.add_argument("--tre-gio", type=float, default=2.0, help="ngưỡng kịp thời, giờ")
    a = ap.parse_args()

    rows = list(csv.DictReader(open(a.chuyen_di, encoding="utf-8-sig")))
    cols = rows[0].keys() if rows else []
    out = []  # (dòng, chiều, mức, cột, mô tả)

    def add(line, chieu, muc, cot, mo_ta):
        out.append((line, chieu, muc, cot, mo_ta))

    ghi = [ts(r.get("ghi_nhan_luc", "")) for r in rows if r.get("ghi_nhan_luc")]
    trich = ts(a.ngay_trich) if a.ngay_trich else (max(g for g in ghi if g) if ghi else None)

    print(f"# Hồ sơ: {a.chuyen_di}")
    print(f"Số dòng: {len(rows)} · Thời điểm trích dùng để so: {trich:%Y-%m-%d %H:%M}" if trich else f"Số dòng: {len(rows)}")
    print("\n## Hồ sơ cột")
    print("| cột | rỗng | số giá trị khác nhau | min | max |")
    print("|---|---|---|---|---|")
    for c in cols:
        v = [r[c] for r in rows]
        ne = [x for x in v if x.strip()]
        nums = [so(x) for x in ne if so(x) is not None]
        mn, mx = (min(nums), max(nums)) if nums and len(nums) == len(ne) else (min(ne, default=""), max(ne, default=""))
        print(f"| {c} | {len(v) - len(ne)} | {len(set(ne))} | {mn} | {mx} |")

    seen = {}
    for i, r in enumerate(rows, start=1):
        g = lambda k: (r.get(k) or "").strip()
        xong = g("trang_thai") == "hoan_thanh"
        # Duy nhất
        cid = g("chuyen_id")
        if cid in seen:
            add(i, "Duy nhất", "LOI", "chuyen_id", f"{cid} trùng với dòng {seen[cid]}")
        else:
            seen[cid] = i
        tx = g("tai_xe_id")
        if tx and not TX.match(tx):
            add(i, "Duy nhất", "LOI", "tai_xe_id", f"{tx} không đúng mẫu TX + 4 số; hậu tố -B thường là tài xế đăng ký hai lần")
        # Hợp lệ
        if "kenh" in r and g("kenh") not in KENH:
            add(i, "Hợp lệ", "LOI", "kenh", f"'{g('kenh')}' ngoài danh sách {sorted(KENH)}")
        if "trang_thai" in r and g("trang_thai") not in TRANG_THAI:
            add(i, "Hợp lệ", "LOI", "trang_thai", f"'{g('trang_thai')}' ngoài danh sách {sorted(TRANG_THAI)}")
            xong = g("trang_thai").replace(" ", "_") == "hoan_thanh"
        gia = so(g("gia_cuoc_vnd"))
        if gia is not None and gia < 0:
            add(i, "Hợp lệ", "LOI", "gia_cuoc_vnd", f"giá cước âm ({gia})")
        dat, ket, gn = ts(g("dat_luc")), ts(g("ket_thuc_luc")), ts(g("ghi_nhan_luc"))
        if ket and trich and ket > trich:
            add(i, "Hợp lệ", "LOI", "ket_thuc_luc", f"{g('ket_thuc_luc')} ở tương lai so với lúc trích")
        # Đầy đủ
        if xong:
            for c in ("gia_cuoc_vnd", "tai_xe_id", "ket_thuc_luc"):
                if c in r and not g(c):
                    add(i, "Đầy đủ", "LOI", c, f"chuyến hoàn thành thiếu {c}")
        # Chính xác
        if gia is not None and 0 < gia < 5000:
            add(i, "Chính xác", "NGHI_VAN", "gia_cuoc_vnd", f"giá {gia} quá nhỏ; nhiều khả năng ghi theo nghìn đồng ({g('doi_tac_id') or g('kenh')})")
        if gia == 0 and xong:
            if g("ma_khuyen_mai"):
                add(i, "Chính xác", "GHI_CHU", "gia_cuoc_vnd", f"giá 0 có mã {g('ma_khuyen_mai')}: có vẻ hợp lệ, không tính là lỗi")
            else:
                add(i, "Chính xác", "NGHI_VAN", "gia_cuoc_vnd", "giá 0 không có mã khuyến mãi")
        # Nhất quán
        if dat and ket and ket < dat:
            add(i, "Nhất quán", "LOI", "ket_thuc_luc", f"kết thúc {g('ket_thuc_luc')} trước lúc đặt {g('dat_luc')}")
        # Kịp thời
        moc = ket or dat
        if gn and moc and (gn - moc).total_seconds() > a.tre_gio * 3600:
            add(i, "Kịp thời", "LOI", "ghi_nhan_luc", f"vào kho trễ {(gn - moc).total_seconds() / 3600:.1f} giờ (ngưỡng {a.tre_gio:g} giờ)")

    if a.thanh_toan:
        tts = list(csv.DictReader(open(a.thanh_toan, encoding="utf-8-sig")))
        gia_theo = {}
        for r in rows:
            gia_theo.setdefault(r.get("chuyen_id", ""), so(r.get("gia_cuoc_vnd")))
        for j, t in enumerate(tts, start=1):
            dv = (t.get("don_vi") or "").strip()
            st = so(t.get("so_tien"))
            if dv not in DON_VI:
                add(f"TT:{j}", "Hợp lệ", "LOI", "don_vi", f"thanh toán {t.get('chuyen_id')} ghi đơn vị '{dv}', không phải VND")
                continue
            g0 = gia_theo.get(t.get("chuyen_id"))
            if g0 and g0 >= 5000 and st is not None and abs(st - g0) > 1000:
                add(f"TT:{j}", "Nhất quán", "LOI", "so_tien", f"{t.get('chuyen_id')}: thanh toán {st} lệch giá cước {g0}")

    print("\n## Phát hiện theo chiều")
    c = Counter((x[1], x[2]) for x in out)
    for chieu in ["Chính xác", "Đầy đủ", "Nhất quán", "Kịp thời", "Duy nhất", "Hợp lệ"]:
        print(f"- {chieu}: {c[(chieu, 'LOI')]} lỗi, {c[(chieu, 'NGHI_VAN')]} nghi vấn")
    print("\n## Chi tiết (số dòng dữ liệu, không tính dòng tiêu đề; TT: là file thanh toán)")
    print("| dòng | chiều | mức | cột | mô tả |")
    print("|---|---|---|---|---|")
    for x in out:
        print("| " + " | ".join(str(v) for v in x) + " |")


if __name__ == "__main__":
    main()
