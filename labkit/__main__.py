"""``python3 -m labkit [--capstone] [ĐƯỜNG_DẪN]``: kiểm hình thức bài Lab 9 trước khi đẩy lên fork.

Chỉ soát hình thức: đủ file, giá trị hợp lệ, script chạy không lỗi, không còn ô "…". Nội dung đúng hay sai do giảng viên chấm."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


class KQ:
    def __init__(self):
        self.loi, self.canh_bao, self.dat = [], [], []


def chay(g: Path, script: str, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", str(g / "scripts" / script), *args],
                       cwd=g, capture_output=True, encoding="utf-8", timeout=60)
    return r.returncode, r.stdout + r.stderr


def dong_loi(out: str, n=3):
    ds = [d.strip() for d in out.splitlines() if d.strip().startswith("✗")]
    return "; ".join(d[2:] for d in ds[:n]) + (f"; … và {len(ds) - n} lỗi khác" if len(ds) > n else "")


def kiem_script(g, k, script, ten, ok_msg, *args):
    ma, out = chay(g, script, *args)
    if "Traceback" in out:
        k.loi.append(f"{ten}: script {script} lỗi khi chạy; chạy riêng để xem chi tiết")
    elif ma:
        k.loi.append(f"{ten}: {dong_loi(out) or 'chạy python3 scripts/' + script + ' để xem'}")
    else:
        k.dat.append(ok_msg)
    return out


def kiem_trong(g: Path, k: KQ, rel: str):
    p = g / rel
    if not p.is_file():
        k.loi.append(f"thiếu {rel}")
        return
    # Dòng trích dẫn (">") là hướng dẫn của mẫu, có thể nhắc tới "…"; không tính là ô trống.
    s = "\n".join(d for d in p.read_text(encoding="utf-8").splitlines() if not d.lstrip().startswith(">"))
    n = s.count("…") + len(re.findall(r"<\.\.\.>|Điền ở Ngày [1-9]\b", s))
    if n:
        k.loi.append(f"{rel}: còn {n} chỗ chưa điền (…, <...> hoặc 'Điền ở Ngày')")
    else:
        k.dat.append(f"{rel}: đã điền đủ")


def kiem_charter(g: Path, k: KQ):
    p = g / "capstone/van-hanh/charter-v0.md"
    if not p.is_file():
        k.loi.append("thiếu capstone/van-hanh/charter-v0.md")
        return
    s = p.read_text(encoding="utf-8")
    a = s.find("## Bộ máy quản trị AI")
    if a < 0:
        k.loi.append("charter-v0.md thiếu mục 'Bộ máy quản trị AI'")
        return
    b = s.find("\n## ", a + 3)
    doan = "\n".join(d for d in s[a:b if b > 0 else None].splitlines() if not d.lstrip().startswith(">"))
    if re.search(r"Điền ở Ngày|…|<\.\.\.>|<link ", doan):
        k.loi.append("charter-v0.md: mục 'Bộ máy quản trị AI' chưa điền xong")
    else:
        k.dat.append("charter-v0.md: mục 'Bộ máy quản trị AI' đã điền")


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm hình thức bài Lab Ngày 9.")
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--capstone", action="store_true", help="kiểm thêm sổ đăng ký AI, chính sách AI và mục Ngày 9 của Charter")
    a = ap.parse_args(argv)
    g = Path(a.path).resolve()
    k = KQ()
    try:
        kiem_script(g, k, "kiem_ba_tuyen.py", "ba-tuyen.csv", "ba-tuyen.csv: đủ 7 vai, tuyến và người nhận báo cáo hợp lệ")
        kiem_script(g, k, "kiem_cam.py", "cam-su-dung.md", "cam-su-dung.md: đủ 3 mục cấm")
        kiem_script(g, k, "kiem_hoi_dong.py", "hoi-dong.md", "hoi-dong.md: có quyết định và bằng chứng còn thiếu")
        out = kiem_script(g, k, "kiem_tiep_nhan.py", "tiep-nhan.csv", "tiep-nhan.csv: đủ 4 đề xuất, giá trị hợp lệ")
        for d in out.splitlines():
            if d.startswith("! "):
                k.canh_bao.append("tiep-nhan: " + d[2:])
        kiem_script(g, k, "kiem_danh_gia.py", "danh-gia-tac-dong.md", "danh-gia-tac-dong.md: đủ sáu mục, ít nhất 3 tác hại")
        kiem_trong(g, k, "ngay-09/lab-9.md")
        if a.capstone:
            kiem_charter(g, k)
            out = kiem_script(g, k, "kiem_so_dang_ky.py", "sổ đăng ký AI", "so-dang-ky-ai.csv và chinh-sach-ai.md: đủ, hợp lệ")
            for d in out.splitlines():
                if d.startswith("! "):
                    k.canh_bao.append("sổ đăng ký: " + d[2:])
            ma, out = chay(g, "kiem_danh_gia.py", "capstone/khung-ai/danh-gia-tac-dong.md")
            if ma:
                k.canh_bao.append("capstone/khung-ai/danh-gia-tac-dong.md chưa xong: hạn là Checkpoint 2 (Ngày 10)")
            else:
                k.dat.append("capstone/khung-ai/danh-gia-tac-dong.md: đủ sáu mục")
    except (OSError, UnicodeError, subprocess.TimeoutExpired) as e:
        k.loi.append(f"Không chạy được bước kiểm tra: {e}")
    for s in k.dat:
        print("  ✓ " + s)
    for s in k.canh_bao:
        print("  ! " + s)
    for s in k.loi:
        print("  ✗ " + s)
    if k.loi:
        print(f"\nChưa đủ: {len(k.loi)} lỗi hình thức.")
        return 1
    print("\nSẵn sàng nộp" + (" cả phần capstone." if a.capstone else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
