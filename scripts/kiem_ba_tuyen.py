#!/usr/bin/env python3
"""Chu trình 1: đặt bảy vai vào ba tuyến và ghi mỗi vai báo cáo cho ai.

Đọc ngay-09/ba-tuyen.csv (ma, vai, tuyen, bao_cao_cho, ly_do).
tuyen: TUYEN_1, TUYEN_2, TUYEN_3, QUAN_TRI. bao_cao_cho: một mã trong du-lieu/to-chuc.csv.
Cách dùng: python3 scripts/kiem_ba_tuyen.py"""
import sys

from _chung import TUYEN, Bao, doc, ma_tu, trong, utf8


def main():
    utf8()
    b = Bao()
    vt = ma_tu("du-lieu/vai-tro.csv")
    tc = ma_tu("du-lieu/to-chuc.csv")
    try:
        rows = {r.get("ma", ""): r for r in doc("ngay-09/ba-tuyen.csv")}
    except FileNotFoundError:
        print("✗ không thấy ngay-09/ba-tuyen.csv"); return 1
    xong = 0
    for m in vt:
        r = rows.get(m)
        if not r:
            b.x(f"{m}: thiếu dòng"); continue
        o = [c for c in ("tuyen", "bao_cao_cho", "ly_do") if trong(r.get(c))]
        if o:
            b.x(f"{m} ({vt[m]['vai']}): còn trống {', '.join(o)}"); continue
        if r["tuyen"] not in TUYEN:
            b.x(f"{m}: tuyen phải là {', '.join(TUYEN)}"); continue
        if r["bao_cao_cho"] not in tc:
            b.x(f"{m}: bao_cao_cho “{r['bao_cao_cho']}” không có trong du-lieu/to-chuc.csv"); continue
        xong += 1
        print(f"  {m} {vt[m]['vai'][:36]:<36} {r['tuyen']:<9} báo cáo cho {tc[r['bao_cao_cho']]['chuc_danh']}")
    # Độc lập: người kiểm định và kiểm toán không báo cáo cho người mình xem xét
    nguoi_xay = rows.get("V1", {}).get("bao_cao_cho")
    for m in ("V3", "V6"):
        r = rows.get(m, {})
        if r.get("bao_cao_cho") and nguoi_xay and r["bao_cao_cho"] == nguoi_xay and not trong(nguoi_xay):
            b.x(f"{m}: báo cáo cho cùng người quản lý với nhóm xây mô hình ({nguoi_xay}): mất độc lập")
    if rows.get("V3", {}).get("tuyen") == "TUYEN_1":
        b.w("V3: người kiểm định ở tuyến 1 thì ai thách thức tuyến 1?")
    v6 = rows.get("V6", {}).get("bao_cao_cho", "")
    if v6 and not trong(v6) and v6 not in ("UB_KT", "HDQT"):
        b.w("V6: kiểm toán nội bộ đánh giá cả ban điều hành; thường báo cáo lên cơ quan quản trị")
    print(f"\n{xong}/{len(vt)} vai đã đặt vào tuyến.")
    return b.ket("ba-tuyen.csv")


if __name__ == "__main__":
    sys.exit(main())
