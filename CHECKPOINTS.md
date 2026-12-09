# Các chặng và điểm tự kiểm · Ngày 9

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:30 | Chu trình 1 · Ba tuyến | `ngay-09/ba-tuyen.csv`: V1–V7 có tuyến, người nhận báo cáo, lý do | `python3 scripts/kiem_ba_tuyen.py` không còn `✗`; nhóm nói được vì sao Nhóm Kiểm định không báo cáo cho CTO |
| 0:30–0:50 | Chu trình 2 · Chính sách và tiếp nhận | `ngay-09/cam-su-dung.md`: ba mục cấm, mỗi mục ba ý | `python3 scripts/kiem_cam.py` không còn `✗`; mỗi `!` về độ cụ thể đã được nhóm sửa hay giải thích |
| 0:50–1:10 | Chu trình 3 · Ủy ban quyết định | `ngay-09/hoi-dong.md`: quyết định, bằng chứng còn thiếu, hai lý do | `python3 scripts/kiem_hoi_dong.py` không còn `✗` |
| 1:20–1:28 | Lab 9 · Bước 1 · Sàng lọc cấm | Cột `cam` cho T1–T4 | Nhóm chỉ ra mục CM nào khớp với đề xuất bị cấm |
| 1:28–1:38 | Lab 9 · Bước 2 · Phân cấp | `cap`, `quy_tac` | Không còn `✗` về quy tắc và cấp không khớp |
| 1:38–1:48 | Lab 9 · Bước 3 · Phê duyệt, bằng chứng | `nguoi_phe_duyet`, `bang_chung`, `ket_qua` | Không còn `!` “thiếu bằng chứng tối thiểu” hay “chưa có DPO” |
| 1:48–1:54 | Lab 9 · Bước 4 · Ghi sổ | `chu_so_huu`, `tham_dinh_lai` | `python3 scripts/kiem_tiep_nhan.py` không còn `✗`; đọc `ket-qua/so-dang-ky-lab.md` |
| 1:54–2:06 | Lab 9 · Bước 5 · Đánh giá tác động | `ngay-09/danh-gia-tac-dong.md` cho BonusFit | `python3 scripts/kiem_danh_gia.py` không còn `✗`; mỗi tác hại có biện pháp |
| 2:06–2:10 | Lab 9 · Bước 6 · Ghi chép | `ngay-09/lab-9.md` | `python3 -m labkit` in `Sẵn sàng nộp` |
| 2:10–2:45 | Capstone | `capstone/khung-ai/so-dang-ky-ai.csv`, `chinh-sach-ai.md`; mục “Bộ máy quản trị AI” trong Charter | `python3 -m labkit --capstone` |
| Trước Ngày 10 | Capstone · Đánh giá tác động | `capstone/khung-ai/danh-gia-tac-dong.md` cho hệ thống rủi ro cao nhất | `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md` |
