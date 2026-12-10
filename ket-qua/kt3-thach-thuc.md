# Câu 3 · Thách thức thực chất

| Chỉ số | Phiên 1–6 | Phiên 7–12 |
|---|---|---|
| Số hồ sơ | 50 | 74 |
| Tỷ lệ duyệt | 72.00% | 100.00% |
| Phút / hồ sơ | 17.40 | 4.05 |
| Câu hỏi / hồ sơ | 3.28 | 0.30 |

- Tỷ lệ trả lại quý 1 (phiên 1–3): 28.00%
- Câu hỏi trên mỗi hồ sơ giảm 10.93 lần
- Phát hiện mức CAO: 14, trong đó chấp nhận rủi ro 57.14%, còn chưa xử lý 1
- Phát hiện dẫn tới đổi mô hình: 15.00%
- Chấp nhận rủi ro sai thẩm quyền: 11 (CHU_HT 8, RR_AI 3)

| Phát hiện | Hệ thống | Cấp | Mức | Người chấp nhận |
|---|---|---|---|---|
| F01 | A11 | CAP_3 | TB | CHU_HT |
| F04 | A08 | CAP_3 | CAO | CHU_HT |
| F07 | A05 | CAP_3 | CAO | CHU_HT |
| F08 | A13 | CAP_3 | CAO | CHU_HT |
| F10 | A13 | CAP_3 | TB | RR_AI |
| F11 | A05 | CAP_3 | CAO | RR_AI |
| F12 | A05 | CAP_3 | TB | RR_AI |
| F27 | A13 | CAP_3 | TB | CHU_HT |
| F31 | A03 | CAP_2 | TB | CHU_HT |
| F33 | A13 | CAP_3 | CAO | CHU_HT |
| F39 | A06 | CAP_2 | TB | CHU_HT |
