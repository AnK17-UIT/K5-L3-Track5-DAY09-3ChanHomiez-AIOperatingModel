#!/usr/bin/env python3
"""Lab 9: tiếp nhận và phân cấp bốn đề xuất, rồi ghi vào sổ đăng ký.

Đọc ngay-09/tiep-nhan.csv:
  ma, cam (CO/KHONG), cap (CAM, CAP_3, CAP_2, CAP_1), quy_tac (R0..R3c, cách nhau bằng ;),
  nguoi_phe_duyet (mã trong du-lieu/nguoi-phe-duyet.csv), bang_chung (mã trong du-lieu/bang-chung.csv),
  ket_qua (TIEP_NHAN, BO_SUNG, TU_CHOI), chu_so_huu (chức danh), tham_dinh_lai (YYYY-MM, KHI_DOI_MUC_DICH hoặc KHONG).
Ghi ket-qua/so-dang-ky-lab.md.
Cách dùng: python3 scripts/kiem_tiep_nhan.py"""
import sys

from _chung import (BC_TOI_THIEU, CAP, DUYET_TOI_THIEU, GOC, KET_QUA_TIEP_NHAN, QUY_TAC, THANG_TOI_DA, Bao, doc,
                    la_custodian, ma_tu, tach, thang, trong, utf8)

COT = ("cam", "cap", "quy_tac", "nguoi_phe_duyet", "bang_chung", "ket_qua", "chu_so_huu", "tham_dinh_lai")


def kiem_dong(b, m, r, dx, bc, npd):
    if r["cam"] not in ("CO", "KHONG"):
        b.x(f"{m}: cam phải là CO hoặc KHONG")
    if r["cap"] not in CAP:
        b.x(f"{m}: cap phải là {', '.join(CAP)}"); return
    if r["ket_qua"] not in KET_QUA_TIEP_NHAN:
        b.x(f"{m}: ket_qua phải là {', '.join(sorted(KET_QUA_TIEP_NHAN))}")
    qt = tach(r["quy_tac"])
    sai = [q for q in qt if q not in QUY_TAC]
    if sai:
        b.x(f"{m}: mã quy tắc không có: {', '.join(sai)} (dùng R0, R1, R2a, R2b, R2c, R3a, R3b, R3c)")
    cap = r["cap"]
    # Nhất quán giữa sàng lọc cấm, cấp và quy tắc
    if (r["cam"] == "CO") != (cap == "CAM"):
        b.x(f"{m}: cam = {r['cam']} nhưng cap = {cap}: hai cột phải khớp")
    if cap == "CAM" and r["ket_qua"] != "TU_CHOI":
        b.x(f"{m}: đề xuất bị cấm thì ket_qua là TU_CHOI")
    if cap != "CAM" and r["ket_qua"] == "TU_CHOI":
        b.w(f"{m}: từ chối một đề xuất không thuộc sử dụng bị cấm: quy tắc nào cho phép?")
    if cap == "CAM" and "R0" not in qt:
        b.x(f"{m}: cấp CAM phải có quy tắc R0")
    if cap == "CAP_3" and not any(q.startswith("R3") for q in qt):
        b.x(f"{m}: CAP_3 cần ít nhất một quy tắc R3a, R3b hay R3c")
    if cap == "CAP_2" and (any(q.startswith("R3") for q in qt) or not any(q.startswith("R2") for q in qt)):
        b.x(f"{m}: CAP_2 cần quy tắc R2 và không có R3 (có R3 thì là CAP_3)")
    if cap == "CAP_1" and qt != ["R1"]:
        b.x(f"{m}: CAP_1 chỉ khi không khớp quy tắc nào: ghi R1")
    # Người phê duyệt
    nd = tach(r["nguoi_phe_duyet"])
    sai = [x for x in nd if x not in npd]
    if sai:
        b.x(f"{m}: mã người phê duyệt không có: {', '.join(sai)}")
    thieu = DUYET_TOI_THIEU[cap] - set(nd)
    if thieu:
        b.x(f"{m}: {cap} cần người phê duyệt {', '.join(sorted(thieu))}")
    if "KD" in nd:
        b.w(f"{m}: Nhóm Kiểm định (KD) không phê duyệt; họ ký báo cáo kiểm định (EV-KD)")
    if cap in ("CAP_2", "CAP_3") and set(nd) <= {"CHU_HT"}:
        b.x(f"{m}: chủ hệ thống không tự phê duyệt hệ thống {cap}")
    co_dlcn = dx.get("du_lieu_ca_nhan") == "CO"
    if cap in ("CAP_2", "CAP_3") and co_dlcn and "DPO" not in nd:
        b.w(f"{m}: có dữ liệu cá nhân mà chưa có DPO đồng phê duyệt")
    # Bằng chứng
    bs = tach(r["bang_chung"])
    sai = [x for x in bs if x not in bc]
    if sai:
        b.x(f"{m}: mã bằng chứng không có: {', '.join(sai)}")
    can = set(BC_TOI_THIEU[cap])
    if cap in ("CAP_2", "CAP_3") and co_dlcn:
        can.add("EV-DPIA")
    if cap in ("CAP_2", "CAP_3") and dx.get("mo_hinh") == "BEN_THU_BA":
        can.add("EV-NCC")
    if cap == "CAP_2" and "R2b" in qt:
        can.add("EV-MB")
    thieu = sorted(can - set(bs))
    if thieu:
        b.w(f"{m}: {cap} còn thiếu bằng chứng tối thiểu {', '.join(thieu)}")
    # Chủ sở hữu và thẩm định lại
    if la_custodian(r["chu_so_huu"]):
        b.x(f"{m}: chu_so_huu “{r['chu_so_huu']}” là bên kỹ thuật; ghi chức danh nghiệp vụ")
    td = r["tham_dinh_lai"]
    if cap == "CAM":
        if td != "KHONG":
            b.w(f"{m}: đề xuất bị từ chối thì tham_dinh_lai là KHONG")
    elif td == "KHONG":
        b.x(f"{m}: KHONG chỉ dùng cho đề xuất bị cấm; {cap} cần tháng thẩm định lại")
    elif td == "KHI_DOI_MUC_DICH":
        if cap != "CAP_1":
            b.x(f"{m}: {cap} phải có tháng thẩm định lại cụ thể (YYYY-MM)")
    elif thang(td) is None:
        b.x(f"{m}: tham_dinh_lai phải là YYYY-MM, KHI_DOI_MUC_DICH hoặc KHONG")
    else:
        chay = thang(dx.get("ngay_chay", ""))
        if chay and cap in THANG_TOI_DA and thang(td) - chay > THANG_TOI_DA[cap]:
            b.w(f"{m}: {cap} thẩm định lại tối đa {THANG_TOI_DA[cap]} tháng sau khi chạy ({dx['ngay_chay']})")
        if chay and thang(td) <= chay:
            b.x(f"{m}: tháng thẩm định lại phải sau tháng chạy ({dx['ngay_chay']})")


def main():
    utf8()
    b = Bao()
    dxs = ma_tu("du-lieu/de-xuat-tiep-nhan.csv")
    bc = ma_tu("du-lieu/bang-chung.csv")
    npd = ma_tu("du-lieu/nguoi-phe-duyet.csv")
    try:
        rows = {r.get("ma", ""): r for r in doc("ngay-09/tiep-nhan.csv")}
    except FileNotFoundError:
        print("✗ không thấy ngay-09/tiep-nhan.csv"); return 1
    so, xong = [], 0
    for m, dx in dxs.items():
        r = rows.get(m)
        if not r:
            b.x(f"{m}: thiếu dòng"); continue
        o = [c for c in COT if trong(r.get(c))]
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        xong += 1
        kiem_dong(b, m, r, dx, bc, npd)
        so.append(f"| {m} | {dx['ten']} | {r['cap']} | {r['quy_tac']} | {r['nguoi_phe_duyet']} | {r['ket_qua']} | {r['chu_so_huu']} | {r['tham_dinh_lai']} |")
        print(f"  {m} {dx['ten'][:40]:<40} {r['cap']:<6} {r['ket_qua']:<10} duyệt: {r['nguoi_phe_duyet']}")
    out = GOC / "ket-qua" / "so-dang-ky-lab.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("# Sổ đăng ký AI sau Lab 9 (script ghi ra)\n\n"
                   "| Mã | Hệ thống | Cấp | Quy tắc | Người phê duyệt | Kết quả | Chủ sở hữu | Thẩm định lại |\n"
                   "|---|---|---|---|---|---|---|---|\n" + "\n".join(so) + "\n", encoding="utf-8")
    print(f"\n{xong}/{len(dxs)} đề xuất đã tiếp nhận. Sổ ghi ở ket-qua/so-dang-ky-lab.md")
    return b.ket("tiep-nhan.csv")


if __name__ == "__main__":
    sys.exit(main())
