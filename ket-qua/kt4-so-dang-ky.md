# Câu 4 · Sổ đăng ký so với production

Tháng kiểm toán 2026-12, 9 hệ thống trong sổ.

- Quá hạn thẩm định lại: 3 (A03, A08, A13)
- Lệch phiên bản: 3 (A05, A06, A11)
- Đổi mục đích chưa thẩm định: 2 (A05, A13)
- Chạy production nhưng ngoài sổ: 2 (A14, A15)
- Hệ thống có ít nhất một sai lệch: 6/9; phần sổ còn đúng: 33.33%

| Mã | Hệ thống | Sai lệch |
|---|---|---|
| A03 | Gợi ý điểm đến | QUA_HAN (26 tháng) |
| A05 | Phát hiện cuốc xe gian lận | LECH_BAN (fraud-v7 → fraud-v9); DOI_MUC_DICH («Chấm điểm bất thường, tự động khóa tài khoản tài xế») |
| A06 | Chatbot hỗ trợ khách | LECH_BAN (loigiai-2025-05 → loigiai-2026-09) |
| A08 | Điểm an toàn lái xe (SafeScore) | QUA_HAN (16 tháng) |
| A11 | Xác thực khuôn mặt tài xế (FaceCheck) | LECH_BAN (matnhan-3.1 → matnhan-3.4) |
| A13 | Xếp ca tự động | QUA_HAN (14 tháng); DOI_MUC_DICH («Gợi ý ca và ưu tiên cuốc cho tài xế nhận ca gợi ý») |
| A14 | Chấm điểm khiếu nại tài xế | NGOAI_SO («Chấm mức nghiêm trọng khiếu nại để quyết định tạm khóa tài xế») |
| A15 | Tóm tắt cuộc gọi tổng đài | NGOAI_SO («Tóm tắt cuộc gọi khách hàng bằng GhiAm AI») |
