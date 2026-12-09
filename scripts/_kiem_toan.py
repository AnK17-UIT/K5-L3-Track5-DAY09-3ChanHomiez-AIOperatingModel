"""Hàm dùng chung cho Lab 9 phần B (kiểm toán bộ máy quản trị AI). Chỉ thư viện chuẩn Python.

Mọi phép ngẫu nhiên dùng hạt giống HAT_GIONG: chạy lại ra đúng số cũ."""
import json
import math

from _chung import DUYET_TOI_THIEU, GOC, THANG_TOI_DA, doc, thang, utf8  # noqa: F401  (dùng lại ở các script kt*)

HAT_GIONG = 9
SO_BOOTSTRAP = 1000
KT = "du-lieu/kiem-toan/"
KET_QUA = GOC / "ket-qua"
THANG_KT = "2026-12"  # tháng kiểm toán
THU_TU_CAP = {"CAM": 4, "CAP_3": 3, "CAP_2": 2, "CAP_1": 1}  # càng lớn càng chặt


def doc_kt(ten):
    return doc(KT + ten)


def r2(x):
    return None if x is None else round(x, 2)


def pct(a, b):
    return r2(100 * a / b) if b else None


def p90(xs):
    """Phân vị 90 kiểu hạng gần nhất: phần tử thứ ceil(0,9·n) của dãy đã sắp."""
    s = sorted(xs)
    return s[math.ceil(0.9 * len(s)) - 1] if s else None


def ghi(ten_file, du_lieu, md):
    KET_QUA.mkdir(exist_ok=True)
    (KET_QUA / f"{ten_file}.json").write_text(json.dumps(du_lieu, ensure_ascii=False, indent=1), encoding="utf-8")
    (KET_QUA / f"{ten_file}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"\nĐã ghi ket-qua/{ten_file}.json và .md")
