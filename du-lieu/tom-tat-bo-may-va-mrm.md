# Bộ máy quản trị AI và quản lý rủi ro mô hình · tóm tắt

> Diễn giải ngắn để dạy học, không chép nguyên văn, không phải tư vấn pháp lý. Kiểm lại văn bản gốc trước khi dùng cho việc thật. Cập nhật tháng 12/2026.

## 1. Ba tuyến

Mô hình **Ba tuyến** của Hiệp hội Kiểm toán viên nội bộ (IIA, bản cập nhật tháng 7/2020, trước đó gọi là Ba tuyến phòng thủ) chia vai như sau:

| Ai | Làm gì | Với AI ở CaseCo |
|---|---|---|
| Cơ quan quản trị (Hội đồng quản trị) | Chịu trách nhiệm cuối cùng trước cổ đông; đặt khẩu vị rủi ro; giám sát | Nhận báo cáo quý về hệ thống AI cấp 3 và kết quả kiểm toán |
| Tuyến 1 | Tạo sản phẩm, dịch vụ và **sở hữu rủi ro** của chúng | Chủ hệ thống (giám đốc nghiệp vụ) và nhóm phát triển |
| Tuyến 2 | Chuyên môn, hỗ trợ, giám sát và **thách thức** tuyến 1 | Phòng Rủi ro AI, Nhóm Kiểm định mô hình, Cán bộ bảo vệ dữ liệu cá nhân, Tuân thủ |
| Tuyến 3 | **Đảm bảo độc lập**, khách quan cho cơ quan quản trị | Kiểm toán nội bộ, báo cáo Ủy ban Kiểm toán |

Hai điểm hay sai: tuyến 1 **sở hữu** rủi ro chứ không chỉ “làm theo”; tuyến 2 **không** thay tuyến 1 làm việc, mà xem lại và thách thức. Kiểm toán nội bộ đánh giá cả tuyến 1 lẫn tuyến 2, nên phải báo cáo lên cơ quan quản trị, không báo cáo cho người mình kiểm toán.

**Ở Việt Nam, ngành ngân hàng:** Thông tư 83/2025/TT-NHNN (ban hành 31/12/2025, hiệu lực 1/7/2026, thay Thông tư 13/2018/TT-NHNN) yêu cầu ngân hàng thương mại có ba tuyến bảo vệ độc lập; tuyến 2 gồm tối thiểu bộ phận tuân thủ và bộ phận quản lý rủi ro; tuyến 3 là kiểm toán nội bộ. Các bài phân tích của ngành coi đây là văn bản đầu tiên đưa quản trị rủi ro mô hình thành nội dung riêng ở Việt Nam. CaseCo không phải ngân hàng, nhưng đối tác cho vay của PayLater thì có, và họ sẽ hỏi CaseCo câu hỏi tương tự.

## 2. Ủy ban Quản trị AI

Một ủy ban cấp điều hành, phê duyệt hệ thống rủi ro cao và chính sách AI. Thường do Giám đốc Rủi ro hoặc một lãnh đạo cấp cao chủ trì; thành viên gồm Pháp chế, DPO, Công nghệ, các giám đốc nghiệp vụ có hệ thống AI. Ủy ban AI nên **nối với Hội đồng quản trị dữ liệu** (Ngày 2): dùng chung danh mục, chung owner, chung lịch họp nếu được, để một hệ thống không phải xin hai lần.

Ủy ban chỉ làm được việc khi có ba thứ: **sổ đăng ký** để biết mình quản trị cái gì, **quy tắc phân cấp** để không phải xem mọi thứ, và **kiểm định độc lập** để không duyệt dựa trên niềm tin.

## 3. Quản lý rủi ro mô hình

**Rủi ro mô hình** là khả năng gây hại vì mô hình sai, hoặc vì mô hình đúng nhưng bị dùng sai chỗ.

Hướng dẫn **SR 11-7** của Cục Dự trữ Liên bang Mỹ (4/2011) là văn bản kinh điển về quản lý rủi ro mô hình ở ngân hàng. Ngày 17/4/2026, các cơ quan quản lý ngân hàng Mỹ ban hành **SR 26-2**, thay thế SR 11-7: giữ các nguyên tắc cốt lõi, nhấn mạnh cách làm theo mức rủi ro, thêm phần riêng về mô hình của bên thứ ba, và nói rõ đây là hướng dẫn chứ không phải yêu cầu cứng. Các ý dưới đây có trong cả hai.

- **Thách thức hiệu quả** (effective challenge): người có hiểu biết, khách quan, xem xét mô hình một cách phê phán. Cần đủ ba điều: **năng lực** (hiểu mô hình), **ảnh hưởng** (có quyền khiến người khác phải sửa), **động lực** (không bị thiệt khi nói “không”).
- **Kiểm định độc lập**: người kiểm định không xây mô hình và không báo cáo cho người xây. Kiểm định xem ba thứ: mô hình có đúng về khái niệm không, kết quả có khớp thực tế không, và có được theo dõi sau khi chạy không.
- **Tài liệu và danh mục**: mỗi mô hình có tài liệu đủ để người khác hiểu và kiểm lại; tổ chức có danh mục mọi mô hình đang dùng.

**Vụ London Whale (JPMorgan, 2012):** một mô hình VaR mới cho đơn vị đầu tư chạy trên bảng tính, dữ liệu phải chép tay; mô hình được duyệt chỉ trong vài ngày, đúng lúc hạn mức đang bị vượt; công thức chia cho tổng thay vì trung bình, làm VaR giảm khoảng một nửa (từ 132 xuống 66 triệu USD), nên rủi ro trông nhỏ hơn thực tế. Lỗ giao dịch lên tới khoảng 6,2 tỷ USD. Báo cáo nội bộ của ngân hàng (1/2013) chỉ ra mô hình được duyệt vội và không ai thách thức đủ mạnh.

## 4. Vụ trợ cấp chăm sóc trẻ ở Hà Lan

Cơ quan thuế Hà Lan dùng một **mô hình phân loại rủi ro** để chọn hồ sơ trợ cấp chăm sóc trẻ cần kiểm tra gian lận; **có hai quốc tịch** được dùng làm một dấu hiệu rủi ro. Hàng chục nghìn phụ huynh bị buộc tội gian lận sai. Nội các Hà Lan từ chức vào tháng 1/2021. Dữ liệu quốc tịch lẽ ra phải xóa từ 1/2014, nhưng đến 5/2018 vẫn còn khoảng 1,4 triệu người bị lưu. Ngày 7/12/2021, cơ quan bảo vệ dữ liệu Hà Lan phạt cơ quan thuế 2,75 triệu euro vì xử lý dữ liệu quốc tịch trái luật và phân biệt đối xử.

Bài học cho hôm nay: không có danh mục và đánh giá tác động, không ai ở cấp quản trị biết mô hình dùng biến gì, ảnh hưởng tới ai; không có kênh khiếu nại, người bị sai không có cách nào kêu.

## Nguồn

IIA, The IIA’s Three Lines Model (7/2020). Thông tư 83/2025/TT-NHNN. Federal Reserve, SR 11-7 (4/4/2011) và SR 26-2 (17/4/2026). JPMorgan Chase, Report of JPMorgan Chase & Co. Management Task Force Regarding 2012 CIO Losses (1/2013). Autoriteit Persoonsgegevens, quyết định phạt Belastingdienst (12/2021). Amnesty International, Xenophobic Machines (10/2021).
