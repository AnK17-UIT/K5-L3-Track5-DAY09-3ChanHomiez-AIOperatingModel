# Khung quản trị AI của CaseCo

Phần thứ hai của capstone, nộp ở **Checkpoint 2 (Ngày 10)**. Thư mục này lớn dần qua các ngày:

| Ngày | Thêm vào thư mục này |
|---|---|
| 7 | `danh-muc-ai.csv`: danh mục hệ thống AI, ai bị ảnh hưởng, ai chịu trách nhiệm |
| 8 | `xep-loai-rui-ro.csv`: mức rủi ro theo EU AI Act và Luật 134/2025, nghĩa vụ chính, người chịu trách nhiệm tuân thủ, hạn |
| 9 | `so-dang-ky-ai.csv`: sổ đăng ký AI có cấp nội bộ, người phê duyệt, trạng thái, lịch thẩm định · `chinh-sach-ai.md`: bản phác thảo chính sách AI · `danh-gia-tac-dong.md`: đánh giá tác động cho hệ thống rủi ro cao nhất (xong trước Ngày 10) |
| 10 | Kiểm định công bằng và model card, ghép thành Khung quản trị AI hoàn chỉnh |

## Trước khi làm Ngày 9
`danh-muc-ai.csv` và `xep-loai-rui-ro.csv` trong repo này là **bản tham khảo của lớp** (đáp án Ngày 7, Ngày 8). Nếu nhóm đã có bản riêng ở fork Ngày 8,
chép đè bằng bản của nhóm, rồi sửa `so-dang-ky-ai.csv` cho khớp: mỗi hệ thống có `la_ai = CO` một dòng.

## Cách điền `so-dang-ky-ai.csv`
- Sáu cột đầu đã điền sẵn từ danh mục và bảng xếp loại. Sửa `chu_so_huu` nếu thấy chưa đúng vai.
- `cap_noi_bo`: `CAP_1`, `CAP_2`, `CAP_3` theo `du-lieu/quy-tac-phan-cap.md`; `quy_tac`: mọi quy tắc khớp, cách nhau bằng `;`.
- `nguoi_phe_duyet`: mã trong `du-lieu/nguoi-phe-duyet.csv`.
- `trang_thai`: `DANG_CHAY`, `CHO_PHE_DUYET`, `TAM_DUNG`, `NGUNG`.
- `kiem_dinh_gan_nhat`: tháng của lần kiểm định độc lập gần nhất (`2026-11`), hoặc `CHUA`.
- `tham_dinh_lai`: tháng thẩm định lại (`2027-09`), hoặc `KHI_DOI_MUC_DICH` cho cấp 1.

## Đánh giá tác động
Chọn hệ thống rủi ro cao nhất trong sổ (thường là hệ thống cấp 3 tác động tới nhiều người nhất mà chưa kiểm định), dùng lại DPIA Ngày 6 cho phần dữ liệu. `python3 -m labkit --capstone` chỉ nhắc (`!`) nếu file này chưa xong; hạn là Checkpoint 2.
