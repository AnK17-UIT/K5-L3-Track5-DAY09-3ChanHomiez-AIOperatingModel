# Lab 9+ · Governance-as-code (module cộng thêm, ~90 phút)

Ở Lab 9, nhóm đã quyết định cấp, quy tắc, người duyệt và bằng chứng cho T1–T4. Module này biến các quy tắc trong [`du-lieu/quy-tac-phan-cap.md`](../du-lieu/quy-tac-phan-cap.md) thành một **cổng tự động**. Mỗi hồ sơ AI được kiểm bằng máy trước khi đến tay người duyệt. Module làm sau Lab 9, chấm riêng trên thang 100 và không thay đổi điểm Lab 9.

> Chưa quen dòng lệnh? Đọc [handout 24](../docs/handouts/24-huong-dan-gac-cho-nguoi-khong-lap-trinh.md): làm hoàn toàn trên trình duyệt bằng GitHub Codespaces, không cài gì.

## Cài OPA

```bash
brew install opa          # macOS; Linux/Windows: https://www.openpolicyagent.org/docs/#running-opa
opa version               # cần 1.x
```

## Các bước

| # | Việc | Lệnh | Phút |
|---|---|---|---|
| 1 | Điền xong `ngay-09/tiep-nhan.csv` (từ Lab 9), sinh hồ sơ AIBOM dạng CycloneDX | `python3 gac/tao_ho_so.py` | 10 |
| 2 | Đọc mục 1, 2, 4 trong `gac/policy/cong.rego` (đã viết sẵn làm mẫu) | — | 10 |
| 3 | Viết các mục TODO 3, 5, 6, 7: người duyệt, bằng chứng, chủ sở hữu, model card | `opa check gac/policy` | 35 |
| 4 | Viết thêm test trong `gac/policy/cong_test.rego`, mỗi quy tắc ít nhất một ca vi phạm và một ca hợp lệ ở ranh giới | `opa test gac/policy -v` | 20 |
| 5 | Chạy cổng; nếu đỏ thì sửa **hồ sơ** (tức `tiep-nhan.csv`), không sửa policy cho dễ qua | `python3 gac/cong.py` | 10 |
| 6 | Ghi gói bằng chứng, commit cả `gac/ho-so/` và `ket-qua/goi-bang-chung.json`, rồi push | `python3 gac/cong.py --goi` | 5 |

Mỗi lần push, GitHub Actions (`.github/workflows/governance-gate.yml`) chạy lại bước 4–6 để nhóm **tự kiểm**. Điểm chính thức do team chấm tính bằng cách kéo repo public của nhóm về và chạy lại trên máy của họ.

## Luật

- Mỗi vi phạm là `{"ma": ..., "chi_tiet": ...}`. Dùng **đúng mã** ghi trong TODO, vì máy chấm đọc mã, không đọc câu chữ.
- Hồ sơ `BO_SUNG` được phép còn vi phạm. `TIEP_NHAN` và `TU_CHOI` phải sạch.
- Không sửa `du-lieu/` và không sửa tên package `caseco.cong`.
- Sau khi chạy `--goi`, nếu sửa hồ sơ hay policy thì phải chạy lại `--goi`. Mã băm lệch với file thì mất điểm gói.

## Chấm điểm (100)

| Phần | Điểm | Cách chấm |
|---|---|---|
| Policy | 50 | Chạy policy của nhóm trên bộ ca ẩn (không công bố), so tập mã vi phạm với đáp án |
| Test | 25 | Test phải pass trên policy đúng (5 điểm). 20 điểm còn lại tính theo số bản policy cài lỗi sẵn mà test của nhóm phát hiện được |
| Cổng | 15 | Hồ sơ T1–T4 có kết quả đúng và qua cổng chuẩn |
| Gói bằng chứng | 10 | Có gói; mã băm khớp với file trong repo; `sha256_goi` hợp lệ |
