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

- Tỷ lệ duyệt nửa đầu và nửa sau (%): …
- Câu hỏi trên mỗi hồ sơ giảm bao nhiêu lần: …
- Số lần chấp nhận rủi ro sai thẩm quyền: …
- Tỷ lệ phát hiện dẫn tới đổi mô hình (%): …
- Thách thức thật hay đóng dấu, dựa vào số nào: …

## 4 · Sổ và production

- Hệ thống quá hạn thẩm định lại (mã, cách nhau dấu phẩy): …
- Hệ thống lệch phiên bản (mã): …
- Hệ thống chạy production ngoài sổ (mã): …
- Phần sổ còn đúng (%): …

## 5 · Governance theatre

- Các đoạn có lỗi (số, cách nhau dấu phẩy): …
- Lý do ngắn cho từng đoạn: …
