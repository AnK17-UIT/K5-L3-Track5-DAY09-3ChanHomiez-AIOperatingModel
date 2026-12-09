#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 9: Python, các file của lab, chạy thử sáu script. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/to-chuc.csv", "du-lieu/vai-tro.csv", "du-lieu/bang-chung.csv", "du-lieu/nguoi-phe-duyet.csv",
          "du-lieu/de-xuat-tiep-nhan.csv", "du-lieu/quy-tac-phan-cap.md", "du-lieu/ho-so-hoi-dong.md",
          "ngay-09/ba-tuyen.csv", "ngay-09/cam-su-dung.md", "ngay-09/hoi-dong.md", "ngay-09/tiep-nhan.csv",
          "ngay-09/danh-gia-tac-dong.md", "capstone/khung-ai/so-dang-ky-ai.csv", "capstone/khung-ai/chinh-sach-ai.md"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_ba_tuyen.py", "kiem_cam.py", "kiem_hoi_dong.py", "kiem_tiep_nhan.py", "kiem_danh_gia.py", "kiem_so_dang_ky.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
