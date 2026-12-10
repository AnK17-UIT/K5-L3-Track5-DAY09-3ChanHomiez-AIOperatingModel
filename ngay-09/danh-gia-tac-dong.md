# Đánh giá tác động · T1 BonusFit · Lab 9 bước 5

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Chạy `python3 scripts/kiem_danh_gia.py`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: Dự báo độ nhạy của từng tài xế đối với tiền thưởng dựa trên lịch sử chuyến, thu nhập theo tuần, giờ trực tuyến và tỷ lệ nhận cuốc, từ đó thiết lập mục tiêu số chuyến và mức thưởng tuần riêng cho từng tài xế (`CAP_3`, quy tắc `R3a;R3b;R2a;R2b`).
- Ai dùng kết quả, có người duyệt trước không: Hệ thống thưởng tự động gửi mục tiêu trực tiếp vào ứng dụng tài xế mỗi sáng thứ Hai; hiện tại không có nhân sự phê duyệt hoặc rà soát trước cho từng mức mục tiêu cá nhân hóa. Chủ hệ thống là Giám đốc Vận hành tài xế.
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: Khoảng 42.000 tài xế đang hoạt động tại Việt Nam và đội ngũ tài xế tại Ba Lan (EU) khi CaseCo mở dịch vụ (dự kiến vận hành từ tháng 2027-03); gián tiếp ảnh hưởng đến hành khách và người tham gia giao thông nếu tài xế chạy quá giờ.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): Dùng lại bản đồ luồng dữ liệu cá nhân tài xế (mã tài xế, lịch sử chuyến, thu nhập tuần, giờ trực tuyến, tỷ lệ nhận cuốc), cơ sở pháp lý xử lý dữ liệu theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 tại Việt Nam và GDPR tại Ba Lan/EU, thời hạn lưu trữ, cơ chế phân quyền truy cập và các biện pháp bảo mật hệ thống.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: Tác động phân bổ thu nhập và nguy cơ bất công khi cá nhân hóa mức thưởng giữa các tài xế thực hiện công việc tương đương; nguy cơ thúc đẩy tài xế kéo dài thời gian lái xe vượt ngưỡng an toàn (tiệm cận hành vi bị cấm CM5); sai lệch mục tiêu khi tài xế gặp sự cố khách quan; và yêu cầu giám sát của con người, giải thích tiêu chí và quyền khiếu nại quyết định tự động theo EU AI Act Phụ lục III điểm 4(b) và GDPR Điều 22.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| Đặt mục tiêu cao hơn với tài xế phụ thuộc thu nhập, gây bất công thu nhập và phân biệt đối xử gián tiếp | Tài xế toàn thời gian tại VN (khoảng 42.000 người) và Ba Lan | 3 | 3 | MOT_PHAN |
| Thúc đẩy tài xế kéo dài giờ lái để đạt ngưỡng thưởng tuần, gây mệt mỏi và mất an toàn giao thông (tiệm cận CM5) | Tài xế, hành khách và người tham gia giao thông | 3 | 2 | KHONG |
| Đặt mục tiêu bất khả thi sau tuần nghỉ ốm hoặc bảo dưỡng xe do gửi tự động không qua người duyệt, làm sụt giảm thu nhập tức thì | Tài xế gặp biến cố cá nhân hoặc gián đoạn đột xuất | 2 | 3 | CO |
| Mô hình huấn luyện từ hành vi tại VN bị lệch phân phối khi áp dụng sang Ba Lan và thiếu cơ chế giải thích, khiếu nại quyết định tự động | Tài xế tại thị trường Ba Lan (EU) | 3 | 2 | MOT_PHAN |

## 4. Quyền và lợi ích bị chạm tới

- Quyền được trả công và hưởng chính sách thưởng công bằng, không bị phân biệt đối xử gián tiếp giữa các tài xế có hoàn cảnh tương đồng.
- Quyền được bảo đảm sức khỏe lao động và an toàn giao thông, không bị áp lực thuật toán đẩy vượt ngưỡng giờ lái an toàn.
- Quyền được giải thích tiêu chí thiết lập mục tiêu cá nhân hóa, được con người xem xét lại và khiếu nại đối với quyết định tự động ảnh hưởng đến thu nhập (GDPR Điều 22 và EU AI Act).
- Quyền riêng tư và bảo vệ dữ liệu cá nhân đối với thông tin hành vi lái xe, giờ trực tuyến và thu nhập cá nhân.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| Đặt mục tiêu cao hơn với tài xế phụ thuộc thu nhập (bất công thu nhập) | Thiết lập biên độ chênh lệch tối đa giữa mục tiêu cá nhân hóa và mức chuẩn khu vực; thực hiện kiểm định công bằng (`EV-CB`) và kiểm định độc lập (`EV-KD`) theo nhóm giờ chạy, khu vực và thâm niên trước khi chạy và định kỳ hằng quý | Giám đốc Vận hành tài xế |
| Thúc đẩy tài xế kéo dài giờ lái gây mệt mỏi và mất an toàn giao thông (tiệm cận CM5) | Khóa trần mục tiêu số chuyến theo ngưỡng giờ lái an toàn tối đa của pháp luật và chính sách CaseCo; tách thưởng thành nhiều bậc nhỏ thay vì ngưỡng dốc đứng; Phòng Rủi ro AI rà soát sàng lọc CM5 trước mỗi đợt điều chỉnh thuật toán | Phòng Rủi ro AI |
| Đặt mục tiêu bất khả thi sau tuần nghỉ ốm/bảo dưỡng xe do thiếu người duyệt | Bổ sung quy tắc ngoại lệ cho tuần nghỉ ốm hoặc bảo dưỡng xe, cơ chế kiểm duyệt mẫu trước mỗi thứ Hai và kênh khiếu nại để Trưởng nhóm Vận hành tài xế xem xét, hoàn thưởng trong 48 giờ (`EV-CN`) | Giám đốc Vận hành tài xế |
| Mô hình huấn luyện tại VN lệch phân phối tại Ba Lan và vi phạm nghĩa vụ pháp lý EU | Chỉ triển khai ở Việt Nam trước; yêu cầu dữ liệu hiệu chuẩn và kiểm định độc lập riêng trước khi mở Ba Lan (`EV-DS`, `EV-KD`); công bố giải thích dễ hiểu cách tính thưởng (`EV-MB`); hoàn tất cập nhật `EV-DPIA` và ý kiến Pháp chế (`EV-PC`) cho GDPR Điều 22 và EU AI Act | Giám đốc Pháp chế (phối hợp Cán bộ bảo vệ dữ liệu cá nhân DPO) |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Mức trung bình; vẫn tồn tại nguy cơ trôi phân phối hành vi theo mùa vụ và chênh lệch cục bộ giữa các nhóm tài xế nếu không giám sát liên tục sau triển khai.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: Chỉ trình Ủy ban Quản trị AI (`UB_AI`) và `DPO` phê duyệt khi nộp đầy đủ bộ bằng chứng `CAP_3` (`EV-HS`, `EV-AIIA`, `EV-DPIA`, `EV-DS`, `EV-KD` do Nhóm Kiểm định mô hình độc lập ký, `EV-CB`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC`, `EV-MB`); áp dụng thí điểm giới hạn tại Việt Nam với trần giờ lái an toàn và kênh khiếu nại hoạt động trước khi mở rộng toàn đội xe, đồng thời tách riêng hồ sơ thẩm định trước khi triển khai tại Ba Lan.
