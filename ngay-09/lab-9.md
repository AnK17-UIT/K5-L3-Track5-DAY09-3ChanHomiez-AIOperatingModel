# Ghi chép Lab 9

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng ví dụ từ `ngay-09/tiep-nhan.csv` hoặc `ket-qua/so-dang-ky-lab.md`.

## Ba câu

- Đề xuất nào nhóm phân cấp khác nhau lúc đầu, và quy tắc nào giải quyết: T2 TomTat. Một cách đọc muốn đẩy lên `CAP_3` vì nội dung khiếu nại nhạy cảm và dữ liệu đi Singapore; cách đọc kia cho là `CAP_2`. Đọc lại R3b thì TomTat không ra hay hỗ trợ quyết định về việc làm, thu nhập hay tài khoản (nhân viên tự quyết cách xử lý), cũng không có sinh trắc, nên không khớp R3 nào; khớp R2a (dữ liệu cá nhân) và R2c (mô hình bên thứ ba) nên là `CAP_2`, duyệt bởi `RR_AI;DPO`. Rủi ro chuyển dữ liệu ra nước ngoài được xử lý bằng bằng chứng (`EV-DPIA`, `EV-NCC`, thêm `EV-PC`), không phải bằng cách nâng cấp.
- Nếu Ủy ban Quản trị AI chỉ có 30 phút mỗi tháng, sổ đăng ký và quy tắc phân cấp giúp Ủy ban thế nào: quy tắc phân cấp lọc bớt việc: trong bốn đề xuất, T4 GiongNoi bị từ chối ngay ở R0, T2 do Phòng Rủi ro AI và DPO duyệt, T3 do chủ hệ thống tự duyệt, nên chỉ BonusFit cần lên Ủy ban. Sổ đăng ký cho Ủy ban biết mình đang quản trị cái gì và hệ thống nào sắp tới hạn thẩm định lại. Mô phỏng hàng chờ ở phần B cho thấy rõ: nếu đưa cả 120 hồ sơ một năm lên Ủy ban thì 96,67% quá SLA, còn phân tầng thì 0%.
- Với BonusFit, bằng chứng nào khó có nhất, và vì sao: báo cáo kiểm định độc lập (`EV-KD`) và đánh giá tác động (`EV-AIIA`). Mô hình đoán “độ nhạy với tiền thưởng” của từng tài xế thì khó kiểm định, vì không có nhãn đúng sai, chỉ thấy tài xế phản ứng sau khi đã nhận mức thưởng. Muốn biết tài xế cần tiền hơn có bị trả thấp hơn hay không thì phải theo dõi thu nhập theo nhóm sau khi chạy, nên cả kế hoạch giám sát (`EV-GS`) cũng chưa thể có đầy đủ trước khi phê duyệt.

## Nguồn đã kiểm lại

- Quy tắc R0–R3c, người phê duyệt và bằng chứng tối thiểu theo cấp: `du-lieu/quy-tac-phan-cap.md`, `du-lieu/nguoi-phe-duyet.csv`, `du-lieu/bang-chung.csv`; dòng T2 đã chạy `python3 scripts/kiem_tiep_nhan.py`, không có `✗` hay `!`.
- Mục cấm CM1–CM5 và cách viết mục cấm kiểm được: `du-lieu/quy-tac-phan-cap.md`, `du-lieu/khung-chinh-sach-ai.md`; ba mục cấm của nhóm đã chạy `python3 scripts/kiem_cam.py`.
- Ba tuyến, vai trò của Ủy ban, Nhóm Kiểm định, SR 11-7 và SR 26-2: `du-lieu/tom-tat-bo-may-va-mrm.md`.
- Bậc EU, mức Việt Nam (QĐ 33/2026/QĐ-TTg, NĐ 142/2026 Điều 9) của các hệ thống trong sổ: `capstone/khung-ai/xep-loai-rui-ro.csv`; chỉ dẫn chiếu như trong tài liệu lớp, chưa đối chiếu văn bản gốc.
- Số liệu hàng chờ (96,67% và 0% quá SLA): `ket-qua/kt2-hang-doi.json`, do `scripts/kt2_hang_doi.py` sinh ra.
- Trợ lý AI (Claude) đã soạn nháp `cam-su-dung.md`, `chinh-sach-ai.md`, dòng T2 và ghi chép này. Mọi mã quy tắc, mã bằng chứng, số điều luật đã được đối chiếu lại với các file trong `du-lieu/` nêu trên, không lấy từ trí nhớ của trợ lý. Câu hỏi về thời hạn lập hồ sơ chuyển dữ liệu sang Singapore cho TomTat để mở cho Pháp chế.
