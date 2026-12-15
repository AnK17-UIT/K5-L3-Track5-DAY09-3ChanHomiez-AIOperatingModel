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

## Kế hoạch làm song song

TV1–TV4 tương ứng với STT 1–4 trong bảng trên. Trước khi bắt đầu, mỗi người chạy:

```bash
git switch main
git pull --ff-only origin main
python3 check_setup.py
```

### Rà soát bản đã ghép trên main · dự kiến 25 phút

Các phần bên dưới đã có trên `main`. Giữ người phụ trách theo bảng thành viên và chỉ sửa phần còn thiếu hoặc sai. Các đợt 1–3 bên dưới là danh sách đối chiếu theo từng file.

**Phút 0–10** · Cả bốn chạy lại KT tương ứng ở đợt 3, gửi số liệu cho TV4 ngay khi có rồi rà chéo song song.

| Người rà | Đối chiếu | Gửi nhận xét cho |
|---|---|---|
| @AnK17-UIT | Charter và quyết định DriverFast v2 có khớp sơ đồ ba tuyến về quyền duyệt và kiểm định độc lập? | TV3 |
| @thbao4545 | Bốn dòng tiếp nhận và sổ đăng ký có khớp chính sách về cấp, người duyệt và bằng chứng? | TV1 |
| @Jay-Gabriel | Hai bản đánh giá tác động có đủ biện pháp, người chịu trách nhiệm và liên kết DPIA? | TV4 |
| @double-n-021 | Ba mục cấm có nhất quán với chính sách và ghi chép Lab 9? | TV2 |

**Phút 10–20** · Báo “đã rà” hoặc gửi tên file, dòng, căn cứ và đề xuất sửa. Chủ file sửa và chạy lệnh kiểm tương ứng. TV4 đối chiếu mục 5 với KT1–KT4, gửi TV1 sau khi nhóm thống nhất. TV1 ghép các thay đổi ở hai file chung.

**Phút 20–25** · Khi cả nhóm báo xong, TV1 kéo bản mới nhất, chạy `python3 -m labkit` và `python3 -m labkit --capstone`, đối chiếu phần B với `ngay-09/lab-9-kiem-toan/README.md`. Nếu còn lỗi, chuyển đúng chủ file rồi kiểm lại trước khi chốt.

> **Nguyên tắc chống conflict:** Mỗi file chỉ có **1 người chịu trách nhiệm commit**. Với 2 file dùng chung (`ngay-09/tiep-nhan.csv` và `ngay-09/lab-9-kiem-toan/tra-loi.md`), TV2–TV4 gửi phần của mình qua chat nhóm để **TV1 ghép và commit duy nhất**. Không sửa bất kỳ file nào trong `du-lieu/`.

### Đợt 1 · Ba chu trình + Lab 9 Phần A (70 điểm — làm song song ngay từ phút 0)

| Người | File sở hữu (commit trực tiếp) | Phần việc song song & lệnh tự kiểm | Bàn giao cho nhóm |
|---|---|---|---|
| **TV1** `@AnK17-UIT` | `ngay-09/ba-tuyen.csv`, `ngay-09/tiep-nhan.csv`, `ket-qua/so-dang-ky-lab.md` | Làm V1–V7 trong `ba-tuyen.csv`, kiểm `python3 scripts/kiem_ba_tuyen.py`. Làm dòng **T1 (BonusFit)** của `tiep-nhan.csv`. | Nhận T2–T4 từ TV2–TV4, ghép đủ `tiep-nhan.csv`, chạy `python3 scripts/kiem_tiep_nhan.py` (xuất `ket-qua/so-dang-ky-lab.md`), gửi cho TV2 viết `lab-9.md`. Chốt `python3 -m labkit`. |
| **TV2** `@thbao4545` | `ngay-09/cam-su-dung.md`, `ngay-09/lab-9.md` | Viết 3 mục cấm cụ thể trong `cam-su-dung.md`, kiểm `python3 scripts/kiem_cam.py`. Làm dòng **T2 (TomTat)** trên bản cục bộ. | Gửi dòng T2 (đủ 10 cột CSV) cho TV1 ghép. Khi có `ket-qua/so-dang-ky-lab.md`, viết 3 câu + nguồn trong `ngay-09/lab-9.md`. |
| **TV3** `@Jay-Gabriel` | `ngay-09/hoi-dong.md` | Đọc `du-lieu/ho-so-hoi-dong.md`, viết quyết định Ủy ban cho DriverFast v2 (chỉ rõ ≥3/5 bằng chứng cốt lõi còn thiếu), kiểm `python3 scripts/kiem_hoi_dong.py`. Làm dòng **T3 (SacDien)** trên bản cục bộ. | Gửi dòng T3 cho TV1 ghép. Rà chéo `ngay-09/danh-gia-tac-dong.md` của TV4 (đủ ≥3 tác hại, biện pháp, người chịu trách nhiệm, DPIA). |
| **TV4** `@double-n-021` | `ngay-09/danh-gia-tac-dong.md` | **Bắt đầu ngay từ phút 0** (mục nặng nhất 16đ): đọc phiếu BonusFit và `du-lieu/tom-tat-danh-gia-tac-dong.md`, viết đủ 6 mục trong `danh-gia-tac-dong.md`, kiểm `python3 scripts/kiem_danh_gia.py`. Làm dòng **T4 (GiongNoi)** trên bản cục bộ. | Gửi dòng T4 cho TV1 ghép. Chốt `danh-gia-tac-dong.md` sau khi TV3 rà chéo. |

**Chốt Đợt 1 trước 2:10** · Nếu có sửa, commit đúng file mình sở hữu trên `main`. Khi thư mục làm việc sạch, chạy `git pull --rebase origin main && git push origin HEAD:main`. Nếu có người vừa push trước, kéo lại rồi push, không force push. TV1 pull đủ bài, chạy `python3 -m labkit` tới khi hiện `Sẵn sàng nộp`, push bản sạch kèm `ket-qua/so-dang-ky-lab.md`.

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

- Việc đã làm: viết ba mục cấm trong `ngay-09/cam-su-dung.md` (dữ liệu khách vào AI công cộng, dùng dữ liệu an toàn cho thưởng và điều phối, chatbot tự gửi quyết định bất lợi); dòng T2 TomTat (`CAP_2`, R2a;R2c) gửi TV1 ghép; ghi chép `ngay-09/lab-9.md`; chính sách AI phác thảo `capstone/khung-ai/chinh-sach-ai.md`; chạy KT2 (`ket-qua/kt2-hang-doi.*`) và trả lời Mục 2 gửi TV1. Có dùng trợ lý AI (Claude) để soạn nháp, nguồn ghi trong `lab-9.md`.
- Điều học được: một mục cấm chỉ có giá trị khi gọi tên dữ liệu, hệ thống cụ thể và nói rõ ai kiểm ở đâu (phiếu tiếp nhận, danh sách biến, nhật ký); "tôn trọng quyền riêng tư" thì không ai kiểm được. Mô phỏng hàng chờ cho thấy đưa mọi hồ sơ lên Ủy ban không an toàn hơn mà chỉ làm 96.67% hồ sơ quá hạn, vì chu kỳ họp 30 ngày dài hơn SLA của cấp thấp; phân tầng mới là cách để Ủy ban dồn thời gian cho hệ thống cấp 3.

### @Jay-Gabriel

- Việc đã làm: viết quyết định Ủy ban Quản trị AI trả lại hồ sơ DriverFast v2 trong `ngay-09/hoi-dong.md` (chỉ rõ đủ 5/5 bằng chứng cốt lõi còn thiếu cùng 4 bằng chứng cần cập nhật cho v2/Ba Lan và lộ trình nộp bổ sung); lập và tự kiểm dòng T3 SacDien (`CAP_1`, `R1`, `CHU_HT`, `EV-HS;EV-TDG`) gửi TV1 ghép vào `ngay-09/tiep-nhan.csv`; rà chéo `ngay-09/danh-gia-tac-dong.md` (BonusFit) cho TV4; hoàn thiện mục `## Bộ máy quản trị AI` trong `capstone/van-hanh/charter-v0.md` khớp Ba tuyến của TV1, Chính sách AI của TV2 và Sổ đăng ký AI; chạy `scripts/kt3_thach_thuc.py` xuất `ket-qua/kt3-thach-thuc.json` và `.md`, soạn Mục 3 (`Thách thức`) gửi TV1 ghép và gửi bảng số liệu KT3 đối chiếu báo cáo thường niên cho TV4 làm Mục 5.
- Điều học được: quản trị AI chỉ có hiệu lực khi bảo đảm tách nhiệm vụ thực chất (người kiểm định độc lập báo cáo CRO thay vì CTO, chủ hệ thống không tự duyệt hay tự chấp nhận rủi ro mức cao) và đo kết quả thách thức thay vì đếm số phiên họp hay số phát hiện trên giấy; trả lại hồ sơ thiếu bằng chứng là quyết định cần thiết để ngăn rủi ro đi vào vận hành.

### @double-n-021

- Việc đã làm: viết đánh giá tác động cho T1 BonusFit (`ngay-09/danh-gia-tac-dong.md`) và cho hệ thống rủi ro cao nhất A08 SafeScore ở phần capstone (`capstone/khung-ai/danh-gia-tac-dong.md`); sàng lọc và ghép dòng T4 GiongNoi (`CAM`, `R0`, `TU_CHOI` theo CM1) vào `ngay-09/tiep-nhan.csv`; chạy kiểm toán `scripts/kt4_so_dang_ky.py` xuất `ket-qua/kt4-so-dang-ky.*`, điền Mục 4 và chủ trì đối chiếu đủ 4 bộ số liệu KT1–KT4 để hoàn thiện Mục 5 (Governance theatre) trong `ngay-09/lab-9-kiem-toan/tra-loi.md`.
- Điều học được: hiểu rõ sự khác biệt giữa DPIA (tập trung quyền riêng tư dữ liệu) và đánh giá tác động AI (mở rộng sang bất công thu nhập, an toàn lao động/giao thông, quyền khiếu nại và khả năng đảo ngược); nhận diện các dạng governance theatre điển hình (sổ đăng ký chỉ còn đúng 33.33%, câu hỏi giảm 10.93 lần khi duyệt 100%, chuyển kiểm định về CTO, lập hội đồng đạo đức nhưng không họp).
