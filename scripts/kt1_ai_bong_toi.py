#!/usr/bin/env python3
"""Lab 9++ câu 1 · AI bóng tối: sổ đăng ký có đủ không?

Ba nguồn độc lập về mặt kỹ thuật nhìn thấy công cụ AI bên ngoài mà nhân viên đang dùng:
chi-phi.csv (thẻ công ty), oauth.csv (đăng nhập bằng tài khoản công ty), dns.csv (truy vấn mạng 30 ngày).
bi-danh-cong-cu.csv đưa tên thô về một tên chuẩn và cho biết có phải AI không.
Công cụ đã ghi ở cột cong_cu của so-dang-ky-hien-hanh.csv là đã đăng ký, không tính.
Ước lượng bắt-thả-bắt lại (Chapman) từ hai nguồn chi phí và SSO, rồi so với số thật khi thêm DNS.
Cách dùng: python3 scripts/kt1_ai_bong_toi.py"""
from collections import defaultdict

from _kiem_toan import doc_kt, ghi, r2, utf8


def main():
    utf8()
    da_dk = {r["cong_cu"] for r in doc_kt("so-dang-ky-hien-hanh.csv") if r["cong_cu"] != "nội bộ"}
    bd = {r["bi_danh"]: r for r in doc_kt("bi-danh-cong-cu.csv")}
    nguon = {"chi_phi": ("chi-phi.csv", "nha_cung_cap"), "sso": ("oauth.csv", "ung_dung"), "dns": ("dns.csv", "ten_mien")}
    thay = {k: set() for k in nguon}
    phong, tien, chua_ro = {}, defaultdict(int), set()
    for k, (f, cot) in nguon.items():
        for r in doc_kt(f):
            b = bd.get(r[cot])
            if not b:
                chua_ro.add(r[cot])
                continue
            if b["la_ai"] != "CO" or b["cong_cu"] in da_dk:
                continue
            thay[k].add(b["cong_cu"])
            phong.setdefault(b["cong_cu"], r["phong_ban"])
            if k == "chi_phi":
                tien[b["cong_cu"]] += int(r["so_tien_vnd"])
    e, o, d = thay["chi_phi"], thay["sso"], thay["dns"]
    m = len(e & o)
    chapman = (len(e) + 1) * (len(o) + 1) / (m + 1) - 1
    lincoln = len(e) * len(o) / m if m else None
    tat_ca = e | o | d
    theo_phong = defaultdict(list)
    for c in sorted(tat_ca):
        theo_phong[phong[c]].append(c)
    phong_nhieu = max(sorted(theo_phong), key=lambda p: len(theo_phong[p]))
    ds = [{"cong_cu": c, "phong_ban": phong[c], "nguon": "+".join(k for k in nguon if c in thay[k]),
           "chi_phi_nam_vnd": tien.get(c, 0)} for c in sorted(tat_ca)]
    kq = {
        "da_dang_ky": sorted(da_dk),
        "so_thay_theo_nguon": {k: len(v) for k, v in thay.items()},
        "chi_phi_va_sso": m,
        "chapman": r2(chapman), "lincoln_petersen": r2(lincoln),
        "hop_chi_phi_sso": len(e | o), "chi_dns_moi_thay": len(d - e - o), "tong_tim_thay": len(tat_ca),
        "vuot_uoc_luong": len(tat_ca) > chapman,
        "theo_phong_ban": {p: len(v) for p, v in sorted(theo_phong.items())},
        "phong_nhieu_nhat": phong_nhieu,
        "tong_chi_phi_ai_chua_dk_vnd": sum(tien.values()),
        "ten_chua_ro": sorted(chua_ro),
        "danh_sach": ds,
    }
    md = ["# Câu 1 · AI bóng tối", "",
          f"Đã đăng ký (bên thứ ba): {', '.join(kq['da_dang_ky'])}", "",
          "| Nguồn | Số công cụ AI chưa đăng ký |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in kq["so_thay_theo_nguon"].items()]
    md += ["", f"- Thấy ở cả chi phí lẫn SSO: {m}",
           f"- Ước lượng Chapman từ chi phí + SSO: {kq['chapman']:.2f} (Lincoln–Petersen {kq['lincoln_petersen']:.2f})",
           f"- Hợp chi phí ∪ SSO: {kq['hop_chi_phi_sso']}; DNS thấy thêm: {kq['chi_dns_moi_thay']}; tổng tìm thấy: {kq['tong_tim_thay']}",
           f"- Tổng tìm thấy {'VƯỢT' if kq['vuot_uoc_luong'] else 'không vượt'} ước lượng Chapman",
           f"- Phòng có nhiều công cụ nhất: {phong_nhieu} ({len(theo_phong[phong_nhieu])})",
           f"- Tiền thẻ công ty trả cho AI chưa đăng ký trong năm: {kq['tong_chi_phi_ai_chua_dk_vnd']:,} đồng".replace(",", "."),
           "", "| Công cụ | Phòng | Nguồn thấy | Chi phí năm (đồng) |", "|---|---|---|---|"]
    md += [f"| {x['cong_cu']} | {x['phong_ban']} | {x['nguon']} | {x['chi_phi_nam_vnd']:,} |".replace(",", ".") for x in ds]
    if chua_ro:
        md += ["", f"! Tên thô không có trong bảng bí danh: {', '.join(sorted(chua_ro))}"]
    ghi("kt1-ai-bong-toi", kq, md)


if __name__ == "__main__":
    main()
