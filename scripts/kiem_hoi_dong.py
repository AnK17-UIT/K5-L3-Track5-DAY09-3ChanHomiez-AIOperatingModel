#!/usr/bin/env python3
"""Chu trình 3: Ủy ban Quản trị AI quyết định hồ sơ DriverFast v2.

Đọc ngay-09/hoi-dong.md với các dòng '- Quyết định:', '- Bằng chứng còn thiếu:', '- Lý do 1:', '- Lý do 2:',
'- Việc phải làm hoặc điều kiện:'. Mã bằng chứng lấy trong du-lieu/bang-chung.csv.
Cách dùng: python3 scripts/kiem_hoi_dong.py"""
import sys

from _chung import GOC, QUYET_DINH_UB, Bao, dong_gach, ma_tu, tach, trong, utf8


def main():
    utf8()
    b = Bao()
    p = GOC / "ngay-09/hoi-dong.md"
    if not p.is_file():
        print("✗ không thấy ngay-09/hoi-dong.md"); return 1
    s = p.read_text(encoding="utf-8")
    bc = ma_tu("du-lieu/bang-chung.csv")
    v = {n: dong_gach(s, n) for n in ("Quyết định", "Bằng chứng còn thiếu", "Lý do 1", "Lý do 2", "Việc phải làm hoặc điều kiện")}
    o = [n for n, x in v.items() if trong(x)]
    if o:
        b.x(f"còn trống: {', '.join(o)}")
        return b.ket("hoi-dong.md")
    qd = v["Quyết định"].split()[0].strip(".,;")
    if qd not in QUYET_DINH_UB:
        b.x(f"Quyết định phải là {', '.join(sorted(QUYET_DINH_UB))}")
    ma = tach(v["Bằng chứng còn thiếu"].replace(",", ";"))
    sai = [m for m in ma if m not in bc and m.upper() != "KHONG"]
    if sai:
        b.x(f"mã bằng chứng không có trong du-lieu/bang-chung.csv: {', '.join(sai)}")
    if qd in ("TRA_LAI", "TU_CHOI") and len([m for m in ma if m in bc]) < 2:
        b.x("trả lại hay từ chối thì ghi ít nhất hai bằng chứng còn thiếu")
    if qd == "DUYET":
        b.w("hồ sơ ghi báo cáo kiểm định do chính nhóm phát triển viết: Ủy ban duyệt dựa trên bằng chứng nào?")
    if qd == "DUYET" and "EV-KD" in ma:
        b.x("vừa duyệt vừa ghi thiếu kiểm định độc lập (EV-KD): hai ý mâu thuẫn")
    print(f"  Quyết định: {qd}\n  Thiếu: {', '.join(ma) or 'không'}")
    return b.ket("hoi-dong.md")


if __name__ == "__main__":
    sys.exit(main())
