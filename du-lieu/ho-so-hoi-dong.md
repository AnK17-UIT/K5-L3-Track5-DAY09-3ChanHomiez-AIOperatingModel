# Hồ sơ trình Ủy ban Quản trị AI · DriverFast v2

> Hồ sơ hư cấu cho chu trình 3. Nhóm đóng vai Ủy ban Quản trị AI, có 7 phút để **duyệt**, **từ chối** hoặc **trả lại** hồ sơ. Quyết định phải dựa trên bằng chứng có trong hồ sơ. Không sửa file này.

## Đề xuất

| Mục | Nội dung |
|---|---|
| Hệ thống | DriverFast v2, duyệt nhanh hồ sơ ứng tuyển tài xế (A10 trong danh mục AI) |
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế |
| Thay đổi so với v1 | 1. Hồ sơ có điểm dưới 0,2 (khoảng 18% hồ sơ) bị **tự động từ chối**, không còn qua nhân viên tuyển dụng. 2. Mở cho ứng viên ở **Ba Lan** từ tháng 3/2027 |
| Lý do | Giảm thời gian xử lý hồ sơ từ 4 ngày xuống 1 ngày; nhân viên tuyển dụng v1 chỉ đảo đề xuất của mô hình ở 2% hồ sơ |
| Cấp nội bộ | `CAP_3` (R3a: EU AI Act Phụ lục III điểm 4(a); R3b: quyết định về việc làm) |

## Bằng chứng nộp kèm

| Mã | Bằng chứng | Tình trạng |
|---|---|---|
| `EV-HS` | Phiếu tiếp nhận | Có, điền đủ |
| `EV-DS` | Datasheet dữ liệu huấn luyện | Có, bản 11/2026; chỉ có 977 hồ sơ ở Việt Nam, chưa có hồ sơ Ba Lan |
| `EV-DPIA` | DPIA | Có, bản 6/2026, viết cho DriverFast v1 ở Việt Nam; chưa cập nhật cho từ chối tự động và cho Ba Lan |
| `EV-KD` | Báo cáo kiểm định | Có, nhưng **do chính Nhóm Khoa học dữ liệu viết**: AUC 0,81 trên tập kiểm tra của năm 2026 |
| `EV-CB` | Kiểm định công bằng | Có, theo giới tính (chênh tỷ lệ duyệt 3 điểm phần trăm); chưa xét theo tuổi |
| `EV-MC` | Model card | Bản nháp, chưa có phần giới hạn sử dụng |
| `EV-AIIA` | Đánh giá tác động của hệ thống AI | Chưa có |
| `EV-GS` | Kế hoạch giám sát sau triển khai | Chưa có |
| `EV-CN` | Thiết kế giám sát của con người | v2 bỏ bước nhân viên quyết định cuối cho nhóm điểm thấp; chưa có kênh khiếu nại cho ứng viên bị từ chối |
| `EV-PC` | Ý kiến Pháp chế | Chưa có. Ngày 8 đã xác định CaseCo là nhà cung cấp theo EU AI Act khi dùng ở Ba Lan |

## Ba câu Ủy ban thường hỏi

1. Ai đã kiểm tra mô hình, và người đó có độc lập với người xây không?
2. Khi mô hình sai với một ứng viên, ai phát hiện, và ứng viên làm gì được?
3. Bằng chứng nào còn thiếu, và ai phải nộp, trước ngày nào?

## Ủy ban được phép

- `DUYET`: cho chạy, có thể kèm điều kiện.
- `TU_CHOI`: không cho chạy thay đổi này.
- `TRA_LAI`: chưa đủ bằng chứng để quyết định; ghi rõ bằng chứng còn thiếu và ai nộp. Trả lại là một kết quả hợp lệ, không phải thất bại.
