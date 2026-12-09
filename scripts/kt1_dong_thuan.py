#!/usr/bin/env python3
"""Lab 9 phần B câu 1 · Quy tắc phân cấp có cho cùng một đáp án không?

12 nhóm cùng phân cấp 20 đề xuất (phan-cap-cac-nhom.csv) theo cùng quy-tac-phan-cap.md.
Tính Fleiss kappa, khoảng tin cậy 95% bootstrap theo đề xuất (hạt giống 9, 1000 lần),
kappa theo từng cấp, độ đồng thuận P_i của từng đề xuất và cặp cấp hay bị nhầm với nhau.
Cách dùng: python3 scripts/kt1_dong_thuan.py"""
import random
from collections import Counter, defaultdict
from itertools import combinations

from _kiem_toan import HAT_GIONG, SO_BOOTSTRAP, THU_TU_CAP, doc_kt, ghi, pct, r2, utf8

CAP = sorted(THU_TU_CAP, key=THU_TU_CAP.get, reverse=True)  # CAM, CAP_3, CAP_2, CAP_1


def landis_koch(k):
    for nguong, nhan in ((0.0, "kém"), (0.20, "nhẹ"), (0.40, "khá"), (0.60, "vừa phải"), (0.80, "đáng kể")):
        if k <= nguong:
            return nhan
    return "gần như hoàn toàn"


def fleiss(bang):
    """bang: list các Counter (mỗi đề xuất một Counter cấp -> số nhóm), mọi đề xuất cùng số người chấm."""
    N, n = len(bang), sum(bang[0].values())
    P = [(sum(v * v for v in c.values()) - n) / (n * (n - 1)) for c in bang]
    p = {j: sum(c[j] for c in bang) / (N * n) for j in CAP}
    Pb, Pe = sum(P) / N, sum(x * x for x in p.values())
    return (Pb - Pe) / (1 - Pe) if Pe < 1 else 1.0, P, p


def main():
    utf8()
    de_xuat = {r["ma"]: r for r in doc_kt("de-xuat-20.csv")}
    phieu = defaultdict(Counter)
    for r in doc_kt("phan-cap-cac-nhom.csv"):
        phieu[r["ma"]][r["cap"]] += 1
    ma = sorted(phieu)
    bang = [phieu[m] for m in ma]
    n = sum(bang[0].values())
    assert all(sum(c.values()) == n for c in bang), "mỗi đề xuất phải có cùng số nhóm chấm"
    k, P, p = fleiss(bang)

    rng = random.Random(HAT_GIONG)
    mau = sorted(fleiss([rng.choice(bang) for _ in bang])[0] for _ in range(SO_BOOTSTRAP))
    ci = (mau[int(0.025 * SO_BOOTSTRAP)], mau[int(0.975 * SO_BOOTSTRAP) - 1])

    N = len(bang)
    k_cap = {}
    for j in CAP:
        mau_so = N * n * (n - 1) * p[j] * (1 - p[j])
        k_cap[j] = r2(1 - sum(c[j] * (n - c[j]) for c in bang) / mau_so) if mau_so else None

    nham = Counter()
    for c in bang:
        for a, b in combinations(CAP, 2):
            nham[f"{a}–{b}"] += c[a] * c[b]
    cap_nham, _ = nham.most_common(1)[0]
    tung = [{"ma": m, "ten": de_xuat[m]["ten"], "tham_chieu": de_xuat[m]["cap_tham_chieu"],
             "phieu": {j: phieu[m][j] for j in CAP if phieu[m][j]}, "P_i": r2(P[i]),
             "khop_tham_chieu": phieu[m][de_xuat[m]["cap_tham_chieu"]]} for i, m in enumerate(ma)]
    thap = min(tung, key=lambda x: (x["P_i"], x["ma"]))
    khop = sum(x["khop_tham_chieu"] for x in tung)
    kq = {
        "so_de_xuat": N, "so_nhom": n,
        "fleiss_kappa": r2(k), "ci95": [r2(ci[0]), r2(ci[1])], "muc_landis_koch": landis_koch(k),
        "kappa_theo_cap": k_cap,
        "de_xuat_dong_thuan_thap_nhat": thap["ma"], "P_i_thap_nhat": thap["P_i"],
        "cap_hay_nham_nhat": cap_nham, "so_cap_phieu_nham": dict(nham.most_common()),
        "ty_le_phieu_khop_tham_chieu": pct(khop, N * n),
        "tung_de_xuat": tung,
    }
    md = ["# Câu 1 · Đồng thuận phân cấp giữa 12 nhóm", "",
          f"- Fleiss κ = {k:.2f}, khoảng tin cậy 95% bootstrap [{ci[0]:.2f}; {ci[1]:.2f}] → mức «{kq['muc_landis_koch']}» (Landis–Koch)",
          f"- Phiếu khớp cấp tham chiếu: {kq['ty_le_phieu_khop_tham_chieu']:.2f}%",
          f"- Đề xuất đồng thuận thấp nhất: {thap['ma']} {thap['ten']} (P_i = {thap['P_i']:.2f})",
          f"- Cặp cấp hay bị nhầm nhất: {cap_nham}", "",
          "| Cấp | κ riêng cấp |", "|---|---|"]
    md += [f"| {j} | {v:.2f} |" for j, v in k_cap.items()]
    md += ["", "| Mã | Tên | Tham chiếu | Phiếu 12 nhóm | P_i |", "|---|---|---|---|---|"]
    md += [f"| {x['ma']} | {x['ten']} | {x['tham_chieu']} | {', '.join(f'{a} {b}' for a, b in x['phieu'].items())} | {x['P_i']:.2f} |"
           for x in sorted(tung, key=lambda x: x["P_i"])]
    ghi("kt1-dong-thuan", kq, md)


if __name__ == "__main__":
    main()
