# Tờ trả lời Lab 9 · Phần B

> Thay mỗi `…` bằng câu trả lời. Giữ nguyên phần chữ trước dấu `:` vì máy chấm đọc theo nhãn. Số lấy từ `ket-qua/`, hai chữ số thập phân.

Nhóm: 3ChanHomiez

## 1 · Đồng thuận

- Fleiss kappa: 0.49
- Khoảng tin cậy 95% (thấp, cao): 0.34, 0.60
- Đề xuất đồng thuận thấp nhất (mã): P05
- Cặp cấp hay bị nhầm nhất: CAP_2–CAP_1
- Sửa quy tắc nào, sửa câu chữ ra sao để các nhóm bớt lệch nhau: Cần sửa rõ hai nhóm quy tắc. Thứ nhất, sửa R3b để làm rõ "hỗ trợ quyết định về việc làm, thu nhập" bao gồm cả hệ thống chỉ "gợi ý" có thể từ chối nhưng gắn với ưu tiên nhận cuốc hoặc thay đổi thứ tự hàng chờ duyệt (như P05 XepCa, P19 GiayPhep), tránh bị xếp nhầm xuống CAP_2/CAP_1. Thứ hai, bổ sung ví dụ ranh giới rõ cho R2a, R2b, R2c để giảm cặp nhầm nhiều nhất CAP_2–CAP_1 (171 cặp): ghi rõ R2a tính cả dữ liệu gắn với cá nhân như lịch sử chuyến/tip (P14), biển số xe (P16), tên người trong biên bản họp (P18); R2b tính cả ảnh quảng cáo/gợi ý do AI tạo hiển thị cho khách (P11, P14); và R2c áp dụng cho mọi API/công cụ AI bên ngoài kể cả khi dùng nội bộ. Ngoài ra, tách riêng dòng lưu ý ngoại lệ an toàn của CM1 (phát hiện buồn ngủ như P07) để các nhóm không xếp nhầm sang CAM.

## 2 · Hàng chờ

- Quá SLA khi một cửa (%): 96.67
- Quá SLA khi phân tầng (%): 0.00
- Hồ sơ còn tồn cuối năm khi một cửa: 48
- Sức chứa phiên Ủy ban tối thiểu để quá SLA dưới 10% (số, hoặc "không đạt"): không đạt
- Vì sao thêm sức chứa không cứu được mô hình một cửa: Ủy ban họp 30 ngày một lần, trong khi SLA của CAP_1 (7 ngày), CAM (14 ngày) và CAP_2 (21 ngày) đều ngắn hơn chu kỳ họp; 102/120 hồ sơ thuộc ba cấp này, nên hồ sơ nộp ngay sau một phiên chắc chắn trễ dù mỗi phiên xử lý bao nhiêu hồ sơ. Tăng sức chứa lên 14 hồ sơ/phiên chỉ giảm tồn đọng, quá SLA vẫn còn 42.50%. Chỉ phân tầng (cấp 2 và CAM do Phòng Rủi ro AI xét mỗi 7 ngày, cấp 1 chủ hệ thống duyệt trong 2 ngày, Ủy ban chỉ xét cấp 3) mới đưa quá SLA về 0.00%.

## 3 · Thách thức

- Tỷ lệ duyệt nửa đầu và nửa sau (%): 72.00%, 100.00%
- Câu hỏi trên mỗi hồ sơ giảm bao nhiêu lần: 10.93
- Số lần chấp nhận rủi ro sai thẩm quyền: 11
- Tỷ lệ phát hiện dẫn tới đổi mô hình (%): 15.00%
- Thách thức thật hay đóng dấu, dựa vào số nào: Đóng dấu (thiếu thách thức thực chất, nhất là ở nửa cuối năm). Dựa vào số liệu KT3: (1) tỷ lệ duyệt của Ủy ban tăng từ 72.00% (50 hồ sơ, phiên 1–6) lên 100.00% (74 hồ sơ, phiên 7–12, không trả lại hồ sơ nào); (2) thời gian xem xét giảm từ 17.40 xuống 4.05 phút/hồ sơ và câu hỏi trên mỗi hồ sơ giảm 10.93 lần (từ 3.28 xuống 0.30); (3) trong 40 phát hiện của Nhóm Kiểm định, chỉ 15.00% (6/40) dẫn tới đổi mô hình; (4) trong 14 phát hiện mức CAO, có 57.14% (8/14) được xử lý bằng chấp nhận rủi ro và còn 1 phát hiện mức CAO chưa xử lý (F13 trên A05); (5) có 11 lần chấp nhận rủi ro sai thẩm quyền vi phạm tách nhiệm vụ (CHU_HT tự chấp nhận 8 lần, trong đó 4 lần mức CAO trên hệ thống CAP_3 là F04, F07, F08, F33; RR_AI vượt quyền chấp nhận 3 lần trên CAP_3 là F10, F11, F12).

## 4 · Sổ và production

- Hệ thống quá hạn thẩm định lại (mã, cách nhau dấu phẩy): A03, A08, A13
- Hệ thống lệch phiên bản (mã): A05, A06, A11
- Hệ thống chạy production ngoài sổ (mã): A14, A15
- Phần sổ còn đúng (%): 33.33

## 5 · Governance theatre

- Các đoạn có lỗi (số, cách nhau dấu phẩy): 2, 4, 5, 6, 7, 8, 9, 12, 13
- Lý do ngắn cho từng đoạn: [2] Sổ chỉ còn đúng 33.33% (6/9 hệ thống có sai lệch: quá hạn A03, A08, A13; lệch phiên bản A05, A06, A11; đổi mục đích chưa thẩm định A05, A13) và còn 2 hệ thống ngoài sổ đang chạy production (A14, A15). [4] Tỷ lệ duyệt tăng từ 72.00% lên 100.00% và thời gian giảm từ 17.40 xuống 4.05 phút/hồ sơ nhưng câu hỏi/hồ sơ giảm 10.93 lần (3.28 xuống 0.30) và không trả lại hồ sơ nào nửa cuối năm — là dấu hiệu đóng dấu, không phải chất lượng hồ sơ cải thiện. [5] Đếm 40 phát hiện không chứng minh thách thức thực chất vì chỉ 15.00% dẫn tới đổi mô hình, 57.14% phát hiện CAO được đóng bằng chấp nhận rủi ro và có 11 lần chấp nhận rủi ro sai thẩm quyền (CHU_HT 8, RR_AI 3). [6] Sai sự thật: vẫn còn 1 phát hiện mức CAO chưa xử lý (F13 trên A05). [7] Gộp phiếu tự đánh giá rủi ro (EV-TDG) và đánh giá tác động con người/xã hội (EV-AIIA) thành một biểu mẫu do chủ hệ thống tự điền làm mất tính độc lập và phạm vi đánh giá tác động, là lỗi không phù hợp ISO/IEC 42001/42005. [8] Chuyển Nhóm Kiểm định mô hình sang báo cáo trực tiếp cho Giám đốc Công nghệ (người quản lý nhóm xây mô hình) phá vỡ nguyên tắc độc lập tuyến 2 (phải báo cáo Giám đốc Rủi ro). [9] Năm 2026 chưa có kênh tiếp nhận báo cáo sự cố (quý 2/2027 mới triển khai) nên "không ghi nhận sự cố" không chứng minh không có sự cố xảy ra. [12] Hội đồng Đạo đức AI lập từ tháng 3/2026 nhưng chưa họp phiên nào suốt năm là biểu hiện governance theatre (chỉ tồn tại trên giấy). [13] Sai sự thật: trong 5 hệ thống cấp 3 của sổ hiện hành, A05 (Phát hiện cuốc xe gian lận) vẫn ghi chủ sở hữu là Trưởng phòng Quản lý rủi ro (tuyến 2), vi phạm tuyên bố không đơn vị tuyến 2 nào tự sở hữu hệ thống mình giám sát.
