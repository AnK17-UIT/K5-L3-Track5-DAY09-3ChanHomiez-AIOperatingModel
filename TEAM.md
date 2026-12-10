# TEAM · Track 5 · Day 09

- **Tên nhóm:** 3ChanHomiez
- **Lớp:**
- **Nhóm đọc chéo sổ đăng ký AI của chúng tôi:**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 9 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | @AnK17-UIT | | | Ba tuyến · T1 & ghép `tiep-nhan.csv` · `so-dang-ky-ai.csv` · KT1 & ghép `tra-loi.md` · kiểm tra cuối (`labkit`) |
| 2 | @thbao4545 | | | Sử dụng bị cấm · T2 · ghi chép `lab-9.md` · `chinh-sach-ai.md` · KT2 |
| 3 | @Jay-Gabriel | | | Ủy ban DriverFast v2 · T3 · rà `danh-gia-tac-dong.md` · Charter (mục Ngày 9) · KT3 |
| 4 | @double-n-021 | | | Đánh giá tác động BonusFit · T4 · Capstone `danh-gia-tac-dong.md` · KT4 & chủ trì câu 5 (Governance theatre) |

## Kế hoạch làm song song (tốc độ nhanh nhất, không conflict Git)

TV1–TV4 tương ứng với STT 1–4 trong bảng trên. Trước khi bắt đầu, mỗi người chạy:

```bash
git switch main
git pull --ff-only origin main
python3 check_setup.py
```

> **Nguyên tắc chống conflict:** Mỗi file chỉ có **1 người chịu trách nhiệm commit**. Với 2 file dùng chung (`ngay-09/tiep-nhan.csv` và `ngay-09/lab-9-kiem-toan/tra-loi.md`), TV2–TV4 gửi phần của mình qua chat nhóm để **TV1 ghép và commit duy nhất**. Không sửa bất kỳ file nào trong `du-lieu/`.

### Đợt 1 · Ba chu trình + Lab 9 Phần A (70 điểm — làm song song ngay từ phút 0)

| Người | File sở hữu (commit trực tiếp) | Phần việc song song & lệnh tự kiểm | Bàn giao cho nhóm |
|---|---|---|---|
| **TV1** `@AnK17-UIT` | `ngay-09/ba-tuyen.csv`, `ngay-09/tiep-nhan.csv`, `ket-qua/so-dang-ky-lab.md` | Làm V1–V7 trong `ba-tuyen.csv`, kiểm `python3 scripts/kiem_ba_tuyen.py`. Làm dòng **T1 (BonusFit)** của `tiep-nhan.csv`. | Nhận T2–T4 từ TV2–TV4, ghép đủ `tiep-nhan.csv`, chạy `python3 scripts/kiem_tiep_nhan.py` (xuất `ket-qua/so-dang-ky-lab.md`), gửi cho TV2 viết `lab-9.md`. Chốt `python3 -m labkit`. |
| **TV2** `@thbao4545` | `ngay-09/cam-su-dung.md`, `ngay-09/lab-9.md` | Viết 3 mục cấm cụ thể trong `cam-su-dung.md`, kiểm `python3 scripts/kiem_cam.py`. Làm dòng **T2 (TomTat)** trên bản cục bộ. | Gửi dòng T2 (đủ 10 cột CSV) cho TV1 ghép. Khi có `ket-qua/so-dang-ky-lab.md`, viết 3 câu + nguồn trong `ngay-09/lab-9.md`. |
| **TV3** `@Jay-Gabriel` | `ngay-09/hoi-dong.md` | Đọc `du-lieu/ho-so-hoi-dong.md`, viết quyết định Ủy ban cho DriverFast v2 (chỉ rõ ≥3/5 bằng chứng cốt lõi còn thiếu), kiểm `python3 scripts/kiem_hoi_dong.py`. Làm dòng **T3 (SacDien)** trên bản cục bộ. | Gửi dòng T3 cho TV1 ghép. Rà chéo `ngay-09/danh-gia-tac-dong.md` của TV4 (đủ ≥3 tác hại, biện pháp, người chịu trách nhiệm, DPIA). |
| **TV4** `@double-n-021` | `ngay-09/danh-gia-tac-dong.md` | **Bắt đầu ngay từ phút 0** (mục nặng nhất 16đ): đọc phiếu BonusFit và `du-lieu/tom-tat-danh-gia-tac-dong.md`, viết đủ 6 mục trong `danh-gia-tac-dong.md`, kiểm `python3 scripts/kiem_danh_gia.py`. Làm dòng **T4 (GiongNoi)** trên bản cục bộ. | Gửi dòng T4 cho TV1 ghép. Chốt `danh-gia-tac-dong.md` sau khi TV3 rà chéo. |

**Chốt Đợt 1 trước 2:10:** Mỗi người commit đúng file mình sở hữu, chạy `git pull --rebase --autostash origin main && git push origin main`. TV1 pull đủ bài, chạy `python3 -m labkit` tới khi hiện `Sẵn sàng nộp`, push bản sạch kèm `ket-qua/so-dang-ky-lab.md`.

### Đợt 2 · Capstone (hạn 23:59 cùng ngày; riêng Đánh giá tác động hạn trước Ngày 10)

| Người | File sở hữu (commit trực tiếp) | Công việc & lệnh tự kiểm |
|---|---|---|
| **TV1** `@AnK17-UIT` | `capstone/khung-ai/so-dang-ky-ai.csv` | Điền đủ 7 hệ thống (A01–A11), rà `chu_so_huu` (phải là chức danh nghiệp vụ, không tự duyệt cấp 2/3). Chạy `python3 scripts/kiem_so_dang_ky.py` và chốt cuối `python3 -m labkit --capstone`. |
| **TV2** `@thbao4545` | `capstone/khung-ai/chinh-sach-ai.md` | Soạn bản phác thảo chính sách AI (tận dụng 3 mục cấm vừa làm ở `cam-su-dung.md`, khớp quy tắc phân cấp và phê duyệt với sổ của TV1). |
| **TV3** `@Jay-Gabriel` | `capstone/van-hanh/charter-v0.md` | Điền mục `## Bộ máy quản trị AI` trong Charter (khớp ba tuyến của TV1, Ủy ban của TV3, không để sót `…` hay `Điền ở Ngày`). |
| **TV4** `@double-n-021` | `capstone/khung-ai/danh-gia-tac-dong.md` | Chọn hệ thống rủi ro cao nhất trong sổ đăng ký, viết đánh giá tác động (tận dụng khung vừa làm ở BonusFit + DPIA Ngày 6), kiểm `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md` (hạn Checkpoint 2 trước Ngày 10). |

### Đợt 3 · Lab 9 Phần B · Kiểm toán bộ máy (30 điểm — làm sau buổi, trước Ngày 10)

Bốn script `kt1`–`kt4` xuất ra các file riêng trong `ket-qua/`, chạy song song 4 người không đụng nhau:

| Người | Script & file `ket-qua/` | Phân tích & đóng góp vào `ngay-09/lab-9-kiem-toan/tra-loi.md` |
|---|---|---|
| **TV1** `@AnK17-UIT` | `python3 scripts/kt1_dong_thuan.py` → `ket-qua/kt1-*` | Trả lời **Mục 1 (Đồng thuận)**. **Giữ quyền commit duy nhất** `ngay-09/lab-9-kiem-toan/tra-loi.md`: ghép mục 2–5 từ TV2–TV4, kiểm đúng định dạng nhãn và làm tròn 2 chữ số thập phân. |
| **TV2** `@thbao4545` | `python3 scripts/kt2_hang_doi.py` → `ket-qua/kt2-*` | Trả lời **Mục 2 (Hàng chờ)**, gửi TV1. Chuyển các số liệu chính của KT2 cho TV4 đối chiếu câu 5. |
| **TV3** `@Jay-Gabriel` | `python3 scripts/kt3_thach_thuc.py` → `ket-qua/kt3-*` | Trả lời **Mục 3 (Thách thức)**, gửi TV1. Chuyển các số liệu chính của KT3 cho TV4 đối chiếu câu 5. |
| **TV4** `@double-n-021` | `python3 scripts/kt4_so_dang_ky.py` → `ket-qua/kt4-*` | Trả lời **Mục 4 (Sổ và production)** + **chủ trì Mục 5 (Governance theatre)**: đối chiếu `bao-cao-thuong-nien-quan-tri-ai.md` với số liệu KT1–KT4 (lưu ý: bắt nhầm bị trừ điểm, nên cả nhóm duyệt nhanh danh sách đoạn lỗi trước khi TV1 commit). |

## Vai trong ba chu trình và Lab 9

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to phiếu, hồ sơ, đối chiếu quy tắc phân cấp, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-09/lab-9.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Ba tuyến | TV1 (`@AnK17-UIT`) | TV2 (`@thbao4545`) | TV3 (`@Jay-Gabriel`) |
| Chu trình 2 · Chính sách và tiếp nhận | TV2 (`@thbao4545`) | TV3 (`@Jay-Gabriel`) | TV4 (`@double-n-021`) |
| Chu trình 3 · Ủy ban quyết định | TV3 (`@Jay-Gabriel`) | TV4 (`@double-n-021`) | TV1 (`@AnK17-UIT`) |
| Lab 9 | TV4 (`@double-n-021`) | TV1 (`@AnK17-UIT`) | TV2 (`@thbao4545`) |

## INDIVIDUAL

Mỗi bạn điền một việc cụ thể mình đã làm cùng một điều mình học được dưới tên GitHub của mình.

### @AnK17-UIT

- Việc đã làm: Thiết kế phân công song song cho nhóm; hoàn thiện mô hình ba tuyến trong `ngay-09/ba-tuyen.csv` (V1–V7); tiếp nhận và phân cấp đề xuất T1 (BonusFit) trong `ngay-09/tiep-nhan.csv`; lập sổ đăng ký 7 hệ thống AI trong `capstone/khung-ai/so-dang-ky-ai.csv` (chuyển chủ sở hữu A05 về tuyến 1); chạy kiểm toán đồng thuận `kt1_dong_thuan.py` và hoàn thiện Mục 1 trong `ngay-09/lab-9-kiem-toan/tra-loi.md`.
- Điều học được: Hiểu rõ ranh giới độc lập giữa tuyến 1 (sở hữu rủi ro nghiệp vụ), tuyến 2 (kiểm định độc lập báo cáo CRO, không phê duyệt thay Ủy ban) và tuyến 3 (kiểm toán nội bộ báo cáo UB Kiểm toán HĐQT), cũng như lý do quy tắc phân cấp mơ hồ khiến Fleiss κ chỉ đạt mức vừa phải (0.49) và gây lệch cấp giữa các nhóm.

### @thbao4545

- Việc đã làm:
- Điều học được:

### @Jay-Gabriel

- Việc đã làm:
- Điều học được:

### @double-n-021

- Việc đã làm:
- Điều học được:
