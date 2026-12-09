"""Sinh hồ sơ AI (AIBOM dạng CycloneDX 1.6) cho từng đề xuất, từ bài Lab 9 của nhóm.

    python3 gac/tao_ho_so.py

Đọc ngay-09/tiep-nhan.csv (quyết định của nhóm) và du-lieu/de-xuat-tiep-nhan.csv (dữ kiện phiếu),
ghi gac/ho-so/<ma>.json. Các trường quản trị nằm trong metadata.properties với tên "caseco:*",
theo cách CycloneDX cho phép gắn thuộc tính riêng. Chỉ dùng thư viện chuẩn.
"""
import csv
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
RA = GOC / "gac" / "ho-so"


def doc(rel):
    with open(GOC / rel, encoding="utf-8-sig", newline="") as f:
        return {r["ma"].strip(): {k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)}


def ho_so(nhom, phieu):
    """Ghép quyết định của nhóm với dữ kiện phiếu thành một AIBOM."""
    tu_xay = phieu["mo_hinh"] == "TU_XAY"
    thuoc_tinh = {
        "cam": nhom["cam"] if nhom["cam"] not in {"KHONG", "-"} else "",
        "cap": nhom["cap"],
        "quy_tac": nhom["quy_tac"],
        "nguoi_phe_duyet": nhom["nguoi_phe_duyet"],
        "bang_chung": nhom["bang_chung"],
        "ket_qua": nhom["ket_qua"],
        "chu_so_huu": nhom["chu_so_huu"],
        "tham_dinh_lai": nhom["tham_dinh_lai"],
        # Dữ kiện từ phiếu: nhóm không sửa ở đây
        "du_lieu_ca_nhan": phieu["du_lieu_ca_nhan"],
        "sinh_trac": phieu["sinh_trac"],
        "ben_thu_ba": "CO" if phieu["mo_hinh"] == "BEN_THU_BA" else "KHONG",
        "tuong_tac": phieu["tuong_tac_nguoi_dung"],
        "thi_truong": phieu["thi_truong"],
    }
    mo_hinh = {"type": "machine-learning-model", "name": f"{nhom['ten'].lower()}-model",
               "supplier": {"name": "CaseCo" if tu_xay else "Nhà cung cấp bên ngoài"}}
    if tu_xay:
        mo_hinh["modelCard"] = {"modelParameters": {"task": phieu["muc_dich"]},
                                "considerations": {"users": [phieu["ai_dung_ket_qua"]]}}
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "metadata": {
            "component": {"type": "application", "name": nhom["ten"], "description": phieu["ten"]},
            "properties": [{"name": f"caseco:{k}", "value": v} for k, v in thuoc_tinh.items()],
        },
        "components": [mo_hinh],
    }


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    nhom, phieu = doc("ngay-09/tiep-nhan.csv"), doc("du-lieu/de-xuat-tiep-nhan.csv")
    RA.mkdir(parents=True, exist_ok=True)
    for ma, dong in nhom.items():
        if "…" in "".join(dong.values()):
            print(f"✗ {ma}: tiep-nhan.csv còn ô '…', bỏ qua")
            continue
        p = RA / f"{ma}.json"
        p.write_text(json.dumps(ho_so(dong, phieu[ma]), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"✓ {p.relative_to(GOC)}")


if __name__ == "__main__":
    main()
