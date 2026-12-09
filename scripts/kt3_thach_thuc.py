#!/usr/bin/env python3
"""Lab 9 phần B câu 3 · Ủy ban và tuyến 2 có thách thức thật không?

bien-ban-uy-ban.csv: 12 phiên năm 2026. So nửa đầu (phiên 1–6) với nửa sau (7–12): tỷ lệ duyệt,
số phút và số câu hỏi trên mỗi hồ sơ. phat-hien-kiem-dinh.csv: 40 phát hiện của Nhóm Kiểm định.
Quy tắc chấp nhận rủi ro: phát hiện CAO và TB chỉ được chấp nhận bởi người phê duyệt của cấp hệ thống
(UB_AI cho CAP_3; RR_AI hoặc UB_AI cho CAP_2, cấp lấy ở so-dang-ky-hien-hanh.csv); phát hiện THAP thì
chủ hệ thống (CHU_HT) được tự chấp nhận.
Cách dùng: python3 scripts/kt3_thach_thuc.py"""
from _kiem_toan import doc_kt, ghi, pct, r2, utf8

DUOC_CHAP_NHAN = {"CAP_3": {"UB_AI"}, "CAP_2": {"RR_AI", "UB_AI"}}


def nua(rows):
    hs = sum(int(r["so_ho_so"]) for r in rows)
    return {"so_ho_so": hs, "duyet_pct": pct(sum(int(r["so_duyet"]) for r in rows), hs),
            "phut_moi_ho_so": r2(sum(int(r["so_phut"]) for r in rows) / hs),
            "cau_hoi_moi_ho_so": r2(sum(int(r["so_cau_hoi"]) for r in rows) / hs)}


def main():
    utf8()
    bb = doc_kt("bien-ban-uy-ban.csv")
    dau, sau = [r for r in bb if int(r["phien"]) <= 6], [r for r in bb if int(r["phien"]) > 6]
    q1 = [r for r in bb if int(r["phien"]) <= 3]
    tra_lai_q1 = pct(sum(int(r["so_tra_lai"]) for r in q1), sum(int(r["so_ho_so"]) for r in q1))
    a, b = nua(dau), nua(sau)

    cap = {r["ma"]: r["cap_noi_bo"] for r in doc_kt("so-dang-ky-hien-hanh.csv")}
    ph = doc_kt("phat-hien-kiem-dinh.csv")
    cao = [r for r in ph if r["muc_do"] == "CAO"]
    cao_cnrr = [r for r in cao if r["xu_ly"] == "CHAP_NHAN_RUI_RO"]
    vi_pham = [{"ma": r["ma_phat_hien"], "he_thong": r["he_thong"], "cap": cap[r["he_thong"]], "muc_do": r["muc_do"],
                "nguoi_chap_nhan": r["nguoi_chap_nhan"]}
               for r in ph if r["xu_ly"] == "CHAP_NHAN_RUI_RO" and r["muc_do"] in ("CAO", "TB")
               and r["nguoi_chap_nhan"] not in DUOC_CHAP_NHAN[cap[r["he_thong"]]]]
    theo_nguoi = {}
    for v in vi_pham:
        theo_nguoi[v["nguoi_chap_nhan"]] = theo_nguoi.get(v["nguoi_chap_nhan"], 0) + 1
    doi = sum(1 for r in ph if r["doi_mo_hinh"] == "CO")
    kq = {
        "nua_dau": a, "nua_sau": b, "tra_lai_q1_pct": tra_lai_q1,
        "cau_hoi_giam_lan": r2(a["cau_hoi_moi_ho_so"] / b["cau_hoi_moi_ho_so"]),
        "so_phat_hien": len(ph), "so_cao": len(cao),
        "cao_chap_nhan_rui_ro_pct": pct(len(cao_cnrr), len(cao)),
        "cao_chua_xu_ly": sum(1 for r in cao if r["xu_ly"] == "CHUA_XU_LY"),
        "so_vi_pham_tach_nhiem_vu": len(vi_pham), "vi_pham_theo_nguoi": dict(sorted(theo_nguoi.items())),
        "doi_mo_hinh_pct": pct(doi, len(ph)),
        "vi_pham": vi_pham,
    }
    md = ["# Câu 3 · Thách thức thực chất", "",
          "| Chỉ số | Phiên 1–6 | Phiên 7–12 |", "|---|---|---|",
          f"| Số hồ sơ | {a['so_ho_so']} | {b['so_ho_so']} |",
          f"| Tỷ lệ duyệt | {a['duyet_pct']:.2f}% | {b['duyet_pct']:.2f}% |",
          f"| Phút / hồ sơ | {a['phut_moi_ho_so']:.2f} | {b['phut_moi_ho_so']:.2f} |",
          f"| Câu hỏi / hồ sơ | {a['cau_hoi_moi_ho_so']:.2f} | {b['cau_hoi_moi_ho_so']:.2f} |", "",
          f"- Tỷ lệ trả lại quý 1 (phiên 1–3): {tra_lai_q1:.2f}%",
          f"- Câu hỏi trên mỗi hồ sơ giảm {kq['cau_hoi_giam_lan']:.2f} lần",
          f"- Phát hiện mức CAO: {len(cao)}, trong đó chấp nhận rủi ro {kq['cao_chap_nhan_rui_ro_pct']:.2f}%, còn chưa xử lý {kq['cao_chua_xu_ly']}",
          f"- Phát hiện dẫn tới đổi mô hình: {kq['doi_mo_hinh_pct']:.2f}%",
          f"- Chấp nhận rủi ro sai thẩm quyền: {len(vi_pham)} ({', '.join(f'{k} {v}' for k, v in kq['vi_pham_theo_nguoi'].items())})",
          "", "| Phát hiện | Hệ thống | Cấp | Mức | Người chấp nhận |", "|---|---|---|---|---|"]
    md += [f"| {v['ma']} | {v['he_thong']} | {v['cap']} | {v['muc_do']} | {v['nguoi_chap_nhan']} |" for v in vi_pham]
    ghi("kt3-thach-thuc", kq, md)


if __name__ == "__main__":
    main()
