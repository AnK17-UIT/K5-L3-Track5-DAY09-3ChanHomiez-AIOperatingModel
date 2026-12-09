#!/usr/bin/env python3
"""Lab 9 phần B câu 2 · Ủy ban có thành nút thắt cổ chai không?

120 đề xuất đến trong năm 2026 (tiep-nhan-12-thang.csv). Mô phỏng tất định hai cách tổ chức:
  MOT_CUA  mọi đề xuất chờ Ủy ban AI họp 30 ngày một lần, mỗi phiên xử lý tối đa 6 hồ sơ, đến trước xử lý trước;
  PHAN_TANG  CAP_3 chờ Ủy ban (30 ngày, 6 hồ sơ); CAP_2 và CAM chờ Phòng Rủi ro AI họp 7 ngày một lần, 4 hồ sơ;
             CAP_1 do chủ hệ thống duyệt trong 2 ngày.
Phiên họp rơi vào ngày thứ 30, 60, ... (hoặc 7, 14, ...) tính từ 1/1/2026; hồ sơ nộp đúng ngày họp được xét luôn.
Thời hạn cam kết (SLA, ngày): CAP_3 45, CAP_2 21, CAP_1 7, CAM 14. Quét sức chứa phiên Ủy ban 6..14 cho MOT_CUA.
Cách dùng: python3 scripts/kt2_hang_doi.py"""
from datetime import date

from _kiem_toan import doc_kt, ghi, p90, pct, r2, utf8

SLA = {"CAP_3": 45, "CAP_2": 21, "CAP_1": 7, "CAM": 14}
CAP = ["CAP_3", "CAP_2", "CAP_1", "CAM"]
NGAY_CUOI_NAM = 365


def phien(den, chu_ky, suc_chua):
    """den: list (ngay_nop, ma) đã sắp. Trả {ma: ngày được xét}. Phiên ở ngày chu_ky, 2·chu_ky, ..."""
    cho, xong, i, ngay = [], {}, 0, chu_ky
    while len(xong) < len(den):
        while i < len(den) and den[i][0] <= ngay:
            cho.append(den[i])
            i += 1
        for d, m in cho[:suc_chua]:
            xong[m] = ngay
        cho = cho[suc_chua:]
        ngay += chu_ky
    return xong


def tom_tat(ho_so, xet):
    ra = {}
    for c in CAP + ["TONG"]:
        cho = [xet[m] - d for m, d, cap in ho_so if c in (cap, "TONG")]
        tre = sum(1 for m, d, cap in ho_so if c in (cap, "TONG") and xet[m] - d > SLA[cap])
        ra[c] = {"n": len(cho), "cho_tb": r2(sum(cho) / len(cho)), "p90": p90(cho), "qua_sla_pct": pct(tre, len(cho))}
    ra["ton_cuoi_nam"] = sum(1 for m, d, cap in ho_so if xet[m] > NGAY_CUOI_NAM)
    return ra


def mot_cua(ho_so, suc_chua):
    return phien(sorted((d, m) for m, d, _ in ho_so), 30, suc_chua)


def phan_tang(ho_so):
    xet = {}
    xet.update(phien(sorted((d, m) for m, d, c in ho_so if c == "CAP_3"), 30, 6))
    xet.update(phien(sorted((d, m) for m, d, c in ho_so if c in ("CAP_2", "CAM")), 7, 4))
    xet.update({m: d + 2 for m, d, c in ho_so if c == "CAP_1"})
    return xet


def main():
    utf8()
    goc = date(2026, 1, 1)
    ho_so = [(r["ma"], (date.fromisoformat(r["ngay_nop"]) - goc).days + 1, r["cap"]) for r in doc_kt("tiep-nhan-12-thang.csv")]
    a = tom_tat(ho_so, mot_cua(ho_so, 6))
    b = tom_tat(ho_so, phan_tang(ho_so))
    quet = {s: tom_tat(ho_so, mot_cua(ho_so, s))["TONG"]["qua_sla_pct"] for s in range(6, 15)}
    dat = [s for s, v in quet.items() if v <= 10]
    kq = {"so_ho_so": len(ho_so), "den_theo_cap": {c: sum(1 for x in ho_so if x[2] == c) for c in CAP}, "sla": SLA,
          "mot_cua": a, "phan_tang": b, "quet_suc_chua_mot_cua": quet,
          "suc_chua_toi_thieu_dat_10pct": dat[0] if dat else None,
          "qua_sla_thap_nhat_khi_quet": min(quet.values())}
    md = ["# Câu 2 · Hàng chờ phê duyệt", "", f"{len(ho_so)} hồ sơ: " + ", ".join(f"{c} {n}" for c, n in kq["den_theo_cap"].items()), ""]
    for ten, x in (("MỘT CỬA (mọi hồ sơ lên Ủy ban)", a), ("PHÂN TẦNG", b)):
        md += [f"## {ten}", "", "| Cấp | n | Chờ TB (ngày) | p90 | Quá SLA |", "|---|---|---|---|---|"]
        md += [f"| {c} | {x[c]['n']} | {x[c]['cho_tb']:.2f} | {x[c]['p90']} | {x[c]['qua_sla_pct']:.2f}% |" for c in CAP + ["TONG"]]
        md += ["", f"Hồ sơ còn tồn sau ngày 365: {x['ton_cuoi_nam']}", ""]
    md += ["## Tăng sức chứa phiên Ủy ban (một cửa)", "", "| Hồ sơ/phiên | Quá SLA chung |", "|---|---|"]
    md += [f"| {s} | {v:.2f}% |" for s, v in quet.items()]
    md += ["", "Sức chứa tối thiểu để quá SLA ≤ 10%: " + (str(kq["suc_chua_toi_thieu_dat_10pct"]) if dat else
           f"KHÔNG ĐẠT ở mức nào (tốt nhất {kq['qua_sla_thap_nhat_khi_quet']:.2f}%)")]
    ghi("kt2-hang-doi", kq, md)


if __name__ == "__main__":
    main()
