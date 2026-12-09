"""Cổng tiếp nhận chạy bằng OPA: mỗi hồ sơ trong gac/ho-so/ phải qua cổng mới được đi tiếp.

    python3 gac/cong.py          # chạy cổng, in vi phạm; mã thoát 1 nếu có hồ sơ bị chặn
    python3 gac/cong.py --goi    # chạy cổng rồi ghi gói bằng chứng ket-qua/goi-bang-chung.json

Cần lệnh `opa` (OPA 1.x). Hồ sơ BO_SUNG được phép còn vi phạm (đã trả lại người đề xuất);
hồ sơ TIEP_NHAN hay TU_CHOI thì không. Chỉ dùng thư viện chuẩn.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
POLICY = GOC / "gac" / "policy"
HO_SO = GOC / "gac" / "ho-so"
GOI = GOC / "ket-qua" / "goi-bang-chung.json"


def opa_deny(ho_so: Path, policy: Path = POLICY) -> list[dict]:
    """Chạy data.caseco.cong.deny trên một hồ sơ; lỗi OPA được coi là chặn (mặc định từ chối)."""
    r = subprocess.run(["opa", "eval", "-f", "json", "-d", str(policy), "-i", str(ho_so), "data.caseco.cong.deny"],
                       capture_output=True, text=True, timeout=60)
    if r.returncode:
        return [{"ma": "LOI_OPA", "chi_tiet": (r.stderr or r.stdout).strip().splitlines()[0][:200]}]
    kq = json.loads(r.stdout).get("result") or []
    if not kq:
        return [{"ma": "LOI_OPA", "chi_tiet": "deny không xác định"}]
    return sorted(kq[0]["expressions"][0]["value"], key=lambda v: (v["ma"], str(v["chi_tiet"])))


def ket_qua(ho_so: Path) -> str:
    props = json.loads(ho_so.read_text(encoding="utf-8"))["metadata"]["properties"]
    return next((p["value"] for p in props if p["name"] == "caseco:ket_qua"), "")


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ghi_goi(bao_cao: dict):
    """Gói bằng chứng: băm hồ sơ, policy và kết quả cổng, để người duyệt biết mình duyệt đúng bản nào."""
    tep = sorted([*HO_SO.glob("*.json"), *POLICY.glob("*.rego")])
    opa_v = subprocess.run(["opa", "version"], capture_output=True, text=True).stdout.splitlines()[0]
    goi = {
        "thoi_diem": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "opa": opa_v,
        "tep": {str(p.relative_to(GOC)): sha256(p) for p in tep},
        "cong": bao_cao,
    }
    goi["sha256_goi"] = hashlib.sha256(json.dumps(goi, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    GOI.parent.mkdir(exist_ok=True)
    GOI.write_text(json.dumps(goi, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"→ đã ghi {GOI.relative_to(GOC)} (sha256_goi {goi['sha256_goi'][:12]}…)")


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Cổng tiếp nhận CaseCo (OPA).")
    ap.add_argument("--goi", action="store_true", help="ghi gói bằng chứng sau khi chạy cổng")
    a = ap.parse_args()
    if not shutil.which("opa"):
        sys.exit("✗ chưa có lệnh opa: xem gac/README.md mục Cài OPA")
    ds = sorted(HO_SO.glob("*.json"))
    if not ds:
        sys.exit("✗ gac/ho-so/ trống: chạy python3 gac/tao_ho_so.py trước")
    bao_cao, chan = {}, 0
    for p in ds:
        vi_pham, kq = opa_deny(p), ket_qua(p)
        bao_cao[p.stem] = {"ket_qua": kq, "vi_pham": vi_pham}
        bi_chan = bool(vi_pham) and kq != "BO_SUNG"
        chan += bi_chan
        print(f"{'✗' if bi_chan else '✓'} {p.stem} [{kq}] {len(vi_pham)} vi phạm")
        for v in vi_pham:
            print(f"    {v['ma']}: {v['chi_tiet']}")
    print(f"\n{'Cổng ĐỎ' if chan else 'Cổng XANH'}: {chan}/{len(ds)} hồ sơ bị chặn")
    if a.goi:
        ghi_goi(bao_cao)
    sys.exit(1 if chan else 0)


if __name__ == "__main__":
    main()
