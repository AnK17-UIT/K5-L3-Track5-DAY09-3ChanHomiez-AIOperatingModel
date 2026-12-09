#!/usr/bin/env python3
"""Lab 9 phần B câu 4 · Sổ đăng ký còn đúng với production không?

So so-dang-ky-hien-hanh.csv với trien-khai.csv (nhật ký triển khai; bản có tháng mới nhất của mỗi hệ thống
là bản đang chạy) tại tháng kiểm toán 2026-12. Bốn loại sai lệch:
  QUA_HAN    số tháng từ lần thẩm định > hạn của cấp (CAP_3 12, CAP_2 24);
  LECH_BAN   phiên bản đang chạy khác phiên bản đã thẩm định;
  DOI_MUC_DICH  mục đích đang chạy khác mục đích đã thẩm định (quy tắc: đổi mục đích phải thẩm định lại);
  NGOAI_SO   đang chạy production nhưng không có trong sổ.
Cách dùng: python3 scripts/kt4_so_dang_ky.py"""
from _kiem_toan import THANG_KT, THANG_TOI_DA, doc_kt, ghi, pct, thang, utf8


def main():
    utf8()
    so = {r["ma"]: r for r in doc_kt("so-dang-ky-hien-hanh.csv")}
    moi = {}
    for r in doc_kt("trien-khai.csv"):
        if r["ma"] not in moi or thang(r["thang"]) >= thang(moi[r["ma"]]["thang"]):
            moi[r["ma"]] = r
    loi = {}
    for m, r in so.items():
        ds = []
        tuoi = thang(THANG_KT) - thang(r["thang_tham_dinh"])
        if tuoi > THANG_TOI_DA.get(r["cap_noi_bo"], 10 ** 6):
            ds.append(f"QUA_HAN ({tuoi} tháng)")
        t = moi.get(m)
        if t and t["phien_ban"] != r["phien_ban_tham_dinh"]:
            ds.append(f"LECH_BAN ({r['phien_ban_tham_dinh']} → {t['phien_ban']})")
        if t and t["muc_dich"] != r["muc_dich_tham_dinh"]:
            ds.append(f"DOI_MUC_DICH («{t['muc_dich']}»)")
        if ds:
            loi[m] = ds
    ngoai = sorted(m for m in moi if m not in so)

    def co(tien_to):
        return sorted(m for m, ds in loi.items() if any(x.startswith(tien_to) for x in ds))

    kq = {
        "thang_kiem_toan": THANG_KT, "so_he_thong_trong_so": len(so),
        "qua_han": co("QUA_HAN"), "lech_ban": co("LECH_BAN"), "doi_muc_dich": co("DOI_MUC_DICH"),
        "ngoai_so": [{"ma": m, "he_thong": moi[m]["he_thong"], "muc_dich": moi[m]["muc_dich"]} for m in ngoai],
        "so_he_thong_co_sai_lech": len(loi),
        "so_con_dung_pct": pct(len(so) - len(loi), len(so)),
        "chi_tiet": loi,
    }
    md = ["# Câu 4 · Sổ đăng ký so với production", "", f"Tháng kiểm toán {THANG_KT}, {len(so)} hệ thống trong sổ.", "",
          f"- Quá hạn thẩm định lại: {len(kq['qua_han'])} ({', '.join(kq['qua_han'])})",
          f"- Lệch phiên bản: {len(kq['lech_ban'])} ({', '.join(kq['lech_ban'])})",
          f"- Đổi mục đích chưa thẩm định: {len(kq['doi_muc_dich'])} ({', '.join(kq['doi_muc_dich'])})",
          f"- Chạy production nhưng ngoài sổ: {len(ngoai)} ({', '.join(ngoai)})",
          f"- Hệ thống có ít nhất một sai lệch: {len(loi)}/{len(so)}; phần sổ còn đúng: {kq['so_con_dung_pct']:.2f}%",
          "", "| Mã | Hệ thống | Sai lệch |", "|---|---|---|"]
    md += [f"| {m} | {so[m]['he_thong']} | {'; '.join(ds)} |" for m, ds in sorted(loi.items())]
    md += [f"| {x['ma']} | {x['he_thong']} | NGOAI_SO («{x['muc_dich']}») |" for x in kq["ngoai_so"]]
    ghi("kt4-so-dang-ky", kq, md)


if __name__ == "__main__":
    main()
