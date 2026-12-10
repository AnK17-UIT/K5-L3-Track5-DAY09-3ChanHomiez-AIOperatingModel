# Ba sử dụng bị cấm cho chính sách AI của CaseCo · chu trình 2

> Mỗi mục trả lời ba câu: không được làm gì, vì sao, kiểm bằng cách nào. Gọi tên dữ liệu, quyết định hay hệ thống cụ thể của CaseCo.
> Xem ví dụ “chưa dùng được” và “dùng được” trong `du-lieu/khung-chinh-sach-ai.md`. Chạy `python3 scripts/kiem_cam.py`.

## Cấm 1

- Không được: đưa nội dung khiếu nại, họ tên, số điện thoại, biển số xe, vị trí GPS, bản ghi âm tổng đài hay ảnh khuôn mặt của khách hàng và tài xế vào công cụ AI công cộng (bản miễn phí hoặc tài khoản cá nhân của ChatGPT, Gemini, Claude) hay vào mô hình của bên thứ ba chưa có trong sổ đăng ký AI, chưa qua đánh giá nhà cung cấp (`EV-NCC`) và chưa có hợp đồng cấm nhà cung cấp dùng dữ liệu của CaseCo để huấn luyện mô hình.
- Vì sao: dữ liệu đã gửi đi thì không thu hồi được. Phần lớn công cụ công cộng đặt máy chủ ở nước ngoài, nên mỗi lần dán dữ liệu vào là một lần chuyển dữ liệu cá nhân ra nước ngoài mà không có hồ sơ đánh giá tác động như Luật 91/2025 yêu cầu (bài học từ DPIA FaceCheck Ngày 6: chính điều khoản “dùng ảnh để cải thiện mô hình” của nhà cung cấp là rủi ro lớn nhất). Với TomTat, nội dung khiếu nại của khoảng 9.000 vụ mỗi tháng sẽ nằm trên máy chủ ở Singapore.
- Kiểm bằng cách: (1) ở bước tiếp nhận, phiếu nào có `mo_hinh = BEN_THU_BA` mà thiếu `EV-NCC` thì Phòng Rủi ro AI trả lại; (2) cổng mạng của công ty chặn và ghi nhật ký mọi lần tải tệp hay dán văn bản lên tên miền AI công cộng từ máy công ty, Phòng Rủi ro AI xem báo cáo nhật ký hằng tháng; (3) mỗi quý, Phòng Rủi ro AI đối chiếu danh sách nhà cung cấp AI trong sổ đăng ký với hóa đơn mua phần mềm của Phòng Tài chính, nhà cung cấp nào có hóa đơn mà không có trong sổ thì ghi thành phát hiện.

## Cấm 2

- Không được: dùng dữ liệu thu thập cho mục đích an toàn hay xác thực, gồm GPS và gia tốc của SafeScore ghi lúc tài xế không chở khách, ảnh và vector khuôn mặt của FaceCheck, bản ghi âm cuộc gọi tổng đài, làm biến đầu vào cho bất kỳ mô hình nào đặt thưởng, xếp ưu tiên cuốc, định giá hay tiếp thị.
- Vì sao: tài xế chấp nhận cho thu những dữ liệu này vì an toàn và chống mượn tài khoản, và họ không thật sự từ chối được (màn hình C ở Ngày 6: không đồng ý thì không nhận được cuốc). Đem cùng dữ liệu đó sang quyết định thu nhập là vi phạm nguyên tắc đúng mục đích, và biến công cụ an toàn thành công cụ giám sát người lao động.
- Kiểm bằng cách: (1) datasheet (`EV-DS`) của mọi mô hình phải liệt kê nguồn của từng biến; khi kiểm định, Nhóm Kiểm định đối chiếu danh sách biến với lineage của kho tài xế và báo cáo mọi biến lấy từ bảng FaceCheck, SafeScore hay ghi âm; (2) quyền đọc các bảng này chỉ cấp cho tài khoản dịch vụ của FaceCheck và SafeScore, Phòng Rủi ro AI rà nhật ký truy cập mỗi quý; (3) Kiểm toán nội bộ lấy mẫu mô hình thưởng và điều phối trong đợt kiểm toán hằng năm.

## Cấm 3

- Không được: để chatbot hỗ trợ khách (A06), TomTat hay bất kỳ mô hình ngôn ngữ lớn nào tự gửi cho khách hàng hoặc tài xế một quyết định từ chối hoàn tiền, bác khiếu nại, giữ tiền cuốc hay thông báo kỷ luật, khi chưa có nhân viên Chăm sóc khách hàng hoặc Vận hành tài xế đọc và duyệt bằng tài khoản của mình.
- Vì sao: mô hình ngôn ngữ có thể bịa chi tiết hoặc tóm tắt sai, và những quyết định này chạm tới tiền và quyền dùng dịch vụ của một người cụ thể. Người nhận phải biết ai chịu trách nhiệm và khiếu nại được với một con người, không phải với một bản tóm tắt.
- Kiểm bằng cách: (1) phiếu tiếp nhận ghi rõ “ai dùng kết quả, dùng thế nào”; phiếu nào cho mô hình gửi thẳng tới người dùng thì Phòng Rủi ro AI xếp lại theo R3b; (2) hệ thống CSKH chỉ cho gửi những loại tin này khi có mã nhân viên duyệt, và ghi nhật ký người duyệt; (3) mỗi tháng Phòng Rủi ro AI lấy mẫu 50 tin đã gửi, đối chiếu với nhật ký duyệt, tin nào thiếu người duyệt thì ghi thành sự cố.
