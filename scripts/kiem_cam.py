#!/usr/bin/env python3
"""Chu trình 2: ba sử dụng bị cấm cho chính sách AI của CaseCo.

Đọc ngay-09/cam-su-dung.md: ba mục '## Cấm 1', '## Cấm 2', '## Cấm 3', mỗi mục có
'- Không được:', '- Vì sao:', '- Kiểm bằng cách:'.
Cách dùng: python3 scripts/kiem_cam.py"""
import re
import sys

from _chung import GOC, Bao, dong_gach, muc, trong, utf8

CU_THE = re.compile(r"dữ liệu|mô hình|hệ thống|biến|thuộc tính|khuôn mặt|giọng|cảm xúc|sinh trắc|vị trí|GPS|dân tộc|tôn giáo|"
                    r"quốc tịch|tuổi|giới tính|quê|tự động|camera|điểm|khóa tài khoản|thưởng|tuyển|hồ sơ|khách hàng|tài xế|"
                    r"nhân viên|ảnh|bản ghi|DriverFast|SafeScore|FaceCheck|PayLater|chatbot|mạng xã hội|danh bạ", re.I)
CHUNG_CHUNG = re.compile(r"phi đạo đức|vô đạo đức|gây hại|không phù hợp|sai mục đích|có trách nhiệm|tôn trọng", re.I)
CACH_KIEM = re.compile(r"phiếu|tiếp nhận|sổ đăng ký|kiểm định|danh sách biến|danh sách|rà soát|nhật ký|log|kiểm toán|"
                       r"kiểm tra|đối chiếu|xem lại|quét|báo cáo|duyệt", re.I)


def main():
    utf8()
    b = Bao()
    p = GOC / "ngay-09/cam-su-dung.md"
    if not p.is_file():
        print("✗ không thấy ngay-09/cam-su-dung.md"); return 1
    s = p.read_text(encoding="utf-8")
    xong = 0
    for i in (1, 2, 3):
        d = muc(s, f"Cấm {i}")
        if d is None:
            b.x(f"thiếu mục '## Cấm {i}'"); continue
        kd, vs, kt = (dong_gach(d, n) for n in ("Không được", "Vì sao", "Kiểm bằng cách"))
        o = [n for n, v in (("Không được", kd), ("Vì sao", vs), ("Kiểm bằng cách", kt)) if trong(v)]
        if o:
            b.x(f"Cấm {i}: còn trống {', '.join(o)}"); continue
        xong += 1
        if len(kd.split()) < 8:
            b.w(f"Cấm {i}: “Không được” quá ngắn để kiểm; gọi tên dữ liệu, quyết định hay hệ thống")
        if not CU_THE.search(kd):
            b.w(f"Cấm {i}: chưa gọi tên dữ liệu, quyết định hay hệ thống cụ thể")
        elif CHUNG_CHUNG.search(kd) and len(kd.split()) < 14:
            b.w(f"Cấm {i}: còn từ chung chung (“{CHUNG_CHUNG.search(kd).group(0)}”); ai kiểm được điều này?")
        if not CACH_KIEM.search(kt):
            b.w(f"Cấm {i}: “Kiểm bằng cách” chưa nói kiểm ở đâu (phiếu tiếp nhận, kiểm định, nhật ký, kiểm toán…)")
        print(f"  Cấm {i}: {kd[:90]}")
    print(f"\n{xong}/3 mục cấm đã viết đủ ba ý.")
    return b.ket("cam-su-dung.md")


if __name__ == "__main__":
    sys.exit(main())
