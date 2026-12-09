# Handout 24 · Lab 9+ cho người không lập trình

Bạn không cần biết lập trình để làm phần này. Bạn cần biết đọc quy tắc phân cấp, và việc đó bạn đã làm ở Lab 9. Handout này đi từng bước, chỉ dùng trình duyệt, không cài gì lên máy.

## 1. Đang làm gì, nói bằng lời thường

Ở Lab 9, nhóm tự tay kiểm từng đề xuất: cấp mấy, ai duyệt, đủ giấy tờ chưa. Ngoài đời, một công ty có hàng trăm đề xuất AI, và kiểm tay thì chậm và dễ sót.

**Governance-as-code** nghĩa là viết quy tắc quản trị thành một bộ kiểm tự động, giống cổng soát vé ở ga:

| Ngoài đời | Trong lab |
|---|---|
| Hồ sơ xin duyệt | `gac/ho-so/T1.json` … sinh từ `tiep-nhan.csv` của nhóm |
| Quy chế duyệt | `gac/policy/cong.rego` (máy đọc được) |
| Cán bộ soát hồ sơ | lệnh `python3 gac/cong.py` |
| Biên bản soát, có dấu niêm phong | `ket-qua/goi-bang-chung.json` (mã băm = dấu niêm phong số: sửa một chữ là dấu không khớp) |
| Tập huấn cán bộ bằng hồ sơ mẫu | `gac/policy/cong_test.rego` |

Kết quả chỉ có hai màu. **XANH** là mọi hồ sơ đã nhận hoặc từ chối đều đúng quy chế. **ĐỎ** là có hồ sơ sai, kèm lý do bằng mã như `THIEU_DUYET: DPO`.

## 2. Mở môi trường làm việc (5 phút, chỉ cần trình duyệt)

1. Mở fork chung của nhóm trên GitHub (đã tạo ở Lab 9).
2. Bấm nút xanh **Code**, chọn tab **Codespaces**, rồi bấm **Create codespace on main**.
3. Chờ 2–3 phút. Một trang giống trình soạn thảo hiện ra: bên trái là danh sách file, bên dưới là ô **Terminal**.
4. Bấm vào ô Terminal, dán dòng sau rồi nhấn Enter:

   ```bash
   opa version
   ```

   Thấy dòng `Version: 1.…` là đã sẵn sàng. Nếu báo `command not found`, đợi thêm một phút rồi thử lại. Nếu vẫn lỗi, chạy `bash .devcontainer/cai-opa.sh`.

> Mỗi tài khoản GitHub miễn phí có 60 giờ Codespaces mỗi tháng, thừa cho bài này. Làm xong thì đóng tab; Codespace tự dừng.

**Quy tắc vàng khi dùng Terminal:** chỉ dán các lệnh trong handout, mỗi lần một lệnh, rồi đọc kết quả trước khi làm tiếp.

## 3. Các bước

### Bước 1 · Sinh hồ sơ từ bài Lab 9

Bấm mở `ngay-09/tiep-nhan.csv` ở cột trái. Mọi ô phải đã điền (không còn `…`). Sau đó chạy:

```bash
python3 gac/tao_ho_so.py
```

Thấy `✓ gac/ho-so/T1.json` … là được. Thấy `✗ T4: còn ô '…'` nghĩa là còn ô chưa điền.

### Bước 2 · Đọc quy chế máy

Mở `gac/policy/cong.rego`. Đừng sợ: mỗi khối `deny contains … if { … }` đọc là **"chặn, ghi mã …, nếu tất cả các dòng bên trong đều đúng"**. Ví dụ mục 4 đã viết sẵn:

```rego
deny contains {"ma": "TU_DUYET", "chi_tiet": cap} if {
	cap in {"CAP_3", "CAP_2"}     # hồ sơ cấp 3 hoặc cấp 2
	"CHU_HT" in duyet            # và chủ hệ thống có trong danh sách người duyệt
}
```

Đọc thành: *chặn với mã TU_DUYET nếu hồ sơ cấp 3 hoặc 2 mà chủ hệ thống tự duyệt.* Đây đúng là quy tắc tách nhiệm vụ bạn đã học.

Bảng "dịch" các mẩu hay gặp:

| Viết trong file | Nghĩa |
|---|---|
| `cap == "CAP_3"` | cấp bằng CAP_3 |
| `"DPO" in duyet` | DPO có trong danh sách người duyệt |
| `not "DPO" in duyet` | DPO **không** có trong danh sách |
| `co("du_lieu_ca_nhan")` | phiếu ghi có dữ liệu cá nhân |
| `some b in bc_goc` | lần lượt xét từng bằng chứng bắt buộc |
| `#` | ghi chú cho người đọc, máy bỏ qua |

### Bước 3 · Điền các mục TODO

Ở mục 3, 5, 6, 7 có dòng `# TODO`, kèm mô tả quy tắc và mã phải dùng. Cách làm an toàn nhất là **chép một khối có sẵn, rồi sửa điều kiện**. Ví dụ, quy tắc "cấp 2/3 có dữ liệu cá nhân thì phải có DPO duyệt" viết thành:

```rego
deny contains {"ma": "THIEU_DUYET", "chi_tiet": "DPO"} if {
	cap in {"CAP_3", "CAP_2"}
	co("du_lieu_ca_nhan")
	not "DPO" in duyet
}
```

Sau mỗi lần sửa, kiểm chính tả của máy:

```bash
opa check gac/policy
```

Không in gì là đúng cú pháp. Có lỗi thì máy chỉ số dòng: thường là thiếu dấu `"`, thiếu `}`, hoặc gõ sai tên mã.

**Chia việc gợi ý:** một người đọc quy tắc trong `du-lieu/quy-tac-phan-cap.md` và đọc to điều kiện, một người gõ. Người gõ không cần hiểu luật; người đọc không cần hiểu cú pháp.

### Bước 4 · Tập huấn bằng hồ sơ mẫu (test)

Mở `gac/policy/cong_test.rego`. Mỗi test là một hồ sơ mẫu và một câu khẳng định "cổng phải chặn với mã X" hoặc "cổng phải cho qua". Chép test có sẵn, đổi một chi tiết, rồi đổi câu khẳng định. Ví dụ, "hồ sơ cấp 1 hợp lệ mà thêm KD vào người duyệt thì phải bị chặn":

```rego
test_kd_khong_duoc_duyet if {
	vi_pham := cong.deny with input as ho_so(object.union(cap1_hop_le, {"nguoi_phe_duyet": "CHU_HT;KD"}))
	some v in vi_pham
	v.ma == "KD_PHE_DUYET"
}
```

Chạy:

```bash
opa test gac/policy -v
```

`PASS` là đúng, `FAIL` là cổng chưa làm như test mong đợi. Khi đó xem lại test sai hay policy sai.

> **Mẹo lấy điểm:** với mỗi quy tắc, viết một test "phải chặn" và một test "ngay sát ranh giới nhưng phải cho qua". Ví dụ cấp 1 có tương tác người dùng thì **không** cần EV-MB. Bộ chấm sẽ cài lỗi vào policy chuẩn để xem test của nhóm có phát hiện ra không.

### Bước 5 · Chạy cổng

```bash
python3 gac/cong.py
```

Nếu ĐỎ, đọc dòng mã vi phạm rồi **sửa `tiep-nhan.csv`** (bài Lab 9 sai) và chạy lại Bước 1 và Bước 5. Đừng sửa policy cho dễ qua: làm vậy chính là "nới quy chế để duyệt hồ sơ", và bộ chấm dùng cổng chuẩn nên vẫn sẽ bắt.

| Mã | Nghĩa | Thường sửa thế nào |
|---|---|---|
| `CAM_DUOC_QUA` | đề xuất thuộc sử dụng bị cấm mà vẫn không bị từ chối | `ket_qua` = `TU_CHOI` |
| `CAP_KHONG_KHOP` | cấp và quy tắc không khớp nhau | xem lại `cap` / `quy_tac` |
| `THIEU_DUYET` | thiếu người duyệt bắt buộc | thêm mã người duyệt |
| `TU_DUYET` | chủ hệ thống tự duyệt ở cấp 2/3 | bỏ `CHU_HT` |
| `KD_PHE_DUYET` | Nhóm Kiểm định đứng tên duyệt | bỏ `KD` (KD chỉ ký báo cáo kiểm định) |
| `THIEU_BC` | thiếu bằng chứng | thêm mã bằng chứng còn thiếu |
| `CHU_SO_HUU_KY_THUAT` | chủ sở hữu là bộ phận kỹ thuật | ghi chức danh nghiệp vụ, ví dụ "Giám đốc …" |
| `THIEU_MODEL_CARD` | hồ sơ cấp 3 thiếu model card | sinh tự động nếu mô hình tự xây; kiểm lại `cap` |

### Bước 6 · Niêm phong và nộp

```bash
python3 gac/cong.py --goi
```

Rồi lưu lên GitHub. Bấm biểu tượng **Source Control** (hình nhánh cây) ở thanh bên trái, gõ một dòng mô tả, bấm **Commit**, rồi bấm **Sync Changes**. Vài phút sau, vào tab **Actions** của repo trên GitHub: dấu ✓ xanh nghĩa là bài tự kiểm qua.

Nộp **link fork** như Lab 9. Team chấm sẽ tự kéo về và chấm lại.

## 4. Gặp lỗi thì sao

| Thấy | Làm |
|---|---|
| `python3: can't open file` | Terminal đang ở sai thư mục. Chạy `cd /workspaces/*` rồi thử lại |
| `rego_parse_error` kèm số dòng | Mở đúng dòng đó; so với khối mẫu: dấu `"`, `{ }`, `if` |
| `LOI_OPA` khi chạy cổng | Policy có lỗi cú pháp: chạy `opa check gac/policy` |
| Actions báo ✗ đỏ | Bấm vào lần chạy đỏ, mở bước bị ✗, đọc vài dòng cuối; thường là cùng lỗi đã thấy ở máy |
| Sửa xong mà gói báo lệch | Chạy lại `python3 gac/cong.py --goi` rồi commit lại |

Vẫn kẹt thì chụp màn hình Terminal (cả lệnh lẫn kết quả) gửi lên kênh lớp.
