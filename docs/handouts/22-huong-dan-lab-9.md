# Handout 22 · Chu trình và Lab 9 từng bước

Mọi bài hôm nay là sửa một file trong `ngay-09/` rồi chạy một script. Mã viết hoa phải chép đúng. Nhiều giá trị trong một ô thì nối bằng `;`.
Đọc trước: `du-lieu/tom-tat-bo-may-va-mrm.md`.

## Mã dùng chung

| Cột | Giá trị |
|---|---|
| `tuyen` | `TUYEN_1` (sở hữu rủi ro) · `TUYEN_2` (chuyên môn, thách thức) · `TUYEN_3` (đảm bảo độc lập) · `QUAN_TRI` (cơ quan quản trị) |
| `bao_cao_cho` | mã trong `du-lieu/to-chuc.csv`, ví dụ `CRO`, `UB_KT` |
| `cap` | `CAM` · `CAP_3` · `CAP_2` · `CAP_1` |
| `quy_tac` | `R0` · `R3a` · `R3b` · `R3c` · `R2a` · `R2b` · `R2c` · `R1` (xem `du-lieu/quy-tac-phan-cap.md`) |
| `nguoi_phe_duyet` | `CHU_HT` · `RR_AI` · `DPO` · `UB_AI` (mã trong `du-lieu/nguoi-phe-duyet.csv`) |
| `bang_chung` | mã trong `du-lieu/bang-chung.csv`, ví dụ `EV-HS;EV-DPIA` |
| `ket_qua` | `TIEP_NHAN` · `BO_SUNG` · `TU_CHOI` |

## Chu trình 1 · Ba tuyến (7 phút)
Mở `ngay-09/ba-tuyen.csv`. Mỗi vai V1–V7 trong `du-lieu/vai-tro.csv`: tuyến, báo cáo cho ai (`du-lieu/to-chuc.csv`), một câu lý do.
Câu hỏi kiểm: người kiểm định có báo cáo cho người quản lý của người xây mô hình không?

```bash
python3 scripts/kiem_ba_tuyen.py
```

## Chu trình 2 · Ba sử dụng bị cấm (7 phút)
Mở `ngay-09/cam-su-dung.md`. Mỗi mục: **Không được** (gọi tên dữ liệu, quyết định hay hệ thống), **Vì sao**, **Kiểm bằng cách** (ở phiếu tiếp nhận, kiểm định, nhật ký hay kiểm toán).
Ví dụ dùng được và chưa dùng được: `du-lieu/khung-chinh-sach-ai.md`.

```bash
python3 scripts/kiem_cam.py
```

## Chu trình 3 · Ủy ban quyết định (7 phút)
Đọc `du-lieu/ho-so-hoi-dong.md`. Nhóm là Ủy ban Quản trị AI: `DUYET`, `TU_CHOI` hay `TRA_LAI`, bằng chứng còn thiếu, hai lý do, việc phải làm.

```bash
python3 scripts/kiem_hoi_dong.py
```

## Lab 9 · Tiếp nhận và sổ đăng ký (50 phút)

**Bước 1 · Sàng lọc cấm (8′).** Đọc bốn phiếu trong `du-lieu/de-xuat-tiep-nhan.md`. Đối chiếu với CM1–CM5 trong `du-lieu/quy-tac-phan-cap.md`. Cột `cam`: `CO` hay `KHONG`.

**Bước 2 · Phân cấp (10′).** Xét từ cấp cao xuống. Ghi mọi quy tắc khớp vào `quy_tac`. Với bậc EU, dùng lại cách xếp của Ngày 8: tài xế ở Ba Lan được coi là người lao động.

**Bước 3 · Phê duyệt và bằng chứng (10′).** Theo bảng bước 3 của quy tắc: người phê duyệt, bằng chứng tối thiểu, kết quả tiếp nhận.

**Bước 4 · Ghi sổ (6′).** Chủ hệ thống (chức danh nghiệp vụ) và tháng thẩm định lại, tính từ tháng chạy trong phiếu.

```bash
python3 scripts/kiem_tiep_nhan.py
```

Đọc `ket-qua/so-dang-ky-lab.md`: nếu Ủy ban chỉ có 30 phút, họ xem dòng nào?

**Bước 5 · Đánh giá tác động cho BonusFit (12′).** `ngay-09/danh-gia-tac-dong.md`. Lấy luồng dữ liệu, cơ sở pháp lý từ DPIA Ngày 6; thêm ít nhất ba tác hại tới người, mỗi tác hại một biện pháp và một người chịu trách nhiệm. Đọc `du-lieu/tom-tat-danh-gia-tac-dong.md`.

```bash
python3 scripts/kiem_danh_gia.py
```

**Bước 6 · Ghi chép và tự kiểm (4′).** `ngay-09/lab-9.md`, rồi `python3 -m labkit`.
