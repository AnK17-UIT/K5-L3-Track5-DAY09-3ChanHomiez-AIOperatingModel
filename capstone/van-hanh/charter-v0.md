# Charter quản trị dữ liệu CaseCo · v0 · Nhóm …

> Charter này lớn dần qua 13 ngày. Chép các mục đã điền ở Ngày 2–8 từ fork Ngày 8. Ngày 9 điền mục "Bộ máy quản trị AI". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Điền ở Ngày 5: chép bảng RACI nhóm làm ở Ngày 2 vào đây (bắt buộc cho Checkpoint 1). Ngày 12 rà lại.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4 (chép từ fork Ngày 4).

> Thay dòng "Điền ở Ngày 4." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Owner chương trình chất lượng dữ liệu (chức danh): <một chức danh, không phải đơn vị hay Data Engineering>
> - CDE trọng yếu và số quy tắc của mỗi CDE: <từ capstone/chat-luong/quy-tac-cde.md>
> - Mức sự cố 1/2/3 và SLA khoanh vùng: <từ capstone/chat-luong/sla.csv>
> - Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: <...>
> - Lineage cột và thay đổi nguồn nguy hiểm nhất: <link capstone/chat-luong/lineage-cot.md>
> - Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: <...>
> - Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): <một ví dụ của CaseCo>
> - Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): <...>
> - Nhịp rà quy tắc và ngưỡng: <...>

## Phân loại, truy cập và vòng đời

Điền ở Ngày 5.

> Thay dòng "Điền ở Ngày 5." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Bốn lớp dữ liệu của CaseCo và quy tắc xử lý tối thiểu của mỗi lớp (lưu, truyền, chia sẻ, dán vào công cụ AI): <...>
> - Cách lớp nội bộ khớp với phân loại pháp lý (dữ liệu cá nhân cơ bản, nhạy cảm; dữ liệu quan trọng, cốt lõi): <...>
> - Ai duyệt phân loại một trường mới, và trong bao lâu: <...>
> - Mô hình truy cập (RBAC, ABAC hay kết hợp) và một ví dụ điều kiện ABAC: <link ngay-05/ma-tran-truy-cap.csv>
> - Ai duyệt cấp quyền vào dữ liệu Hạn chế, và nhịp rà quyền: <...>
> - Kỹ thuật bảo vệ cho từng lớp khi lưu, khi hiển thị, khi đưa sang phân tích: <...>
> - Khóa token và khóa mã hóa do ai giữ, ở đâu: <...>
> - Lịch lưu giữ, người ký lệnh xóa, cách lưu bằng chứng xóa, và ai được đặt hoặc gỡ lệnh giữ pháp lý: <link ngay-05/lich-luu-giu.csv>
> - Một câu hỏi về căn cứ pháp lý đã gửi Pháp chế và đang chờ trả lời: <...>

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

> Thay dòng "Điền ở Ngày 6." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Cơ sở pháp lý cho ba hoạt động xử lý chính của CaseCo, theo Luật 91/2025 (Điều 9 hoặc Điều 19): <...>
> - Cách xin, lưu bằng chứng và cho rút lại sự đồng ý (theo từng mục đích, không mặc định): <...>
> - Quy trình yêu cầu của chủ thể: kênh nhận, cách xác minh, owner chịu hạn, thời hạn theo Nghị định 356 Điều 5: <link ngay-06/ban-do-muc-dich.csv>
> - Danh sách các chặng chuyển dữ liệu ra nước ngoài và tình trạng hồ sơ đánh giá: <...>
> - DPIA đã làm, kết luận, rủi ro còn lại và người ký: <link ngay-06/dpia.md>
> - Kỹ thuật tăng cường quyền riêng tư cho dữ liệu chia sẻ, công bố (k, l, ngưỡng gộp tối thiểu): <link ngay-06/khai-quat.json>
> - Nhân sự bảo vệ dữ liệu cá nhân và người nhận báo cáo vi phạm: <...>

## Quản trị AI

Điền ở Ngày 7.

> Thay dòng "Điền ở Ngày 7." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Số hệ thống AI trong danh mục, số hệ thống tác động cao, hệ thống ưu tiên quản trị trước và vì sao: <link capstone/khung-ai/danh-muc-ai.csv>
> - Kiểm soát của quản trị dữ liệu (Ngày 3–6) được dùng lại ở giai đoạn nào của vòng đời AI: <link ngay-07/vong-doi.csv>
> - Kiểm soát mới riêng cho AI và giai đoạn của nó (ví dụ kiểm định trước phát hành, giám sát trôi dạt): <...>
> - Quy tắc bắt buộc datasheet trước khi một tập dữ liệu được dùng để huấn luyện, và ai duyệt datasheet: <link ngay-07/datasheet.md>
> - Thuộc tính nhạy cảm được giữ riêng để kiểm định thay vì đưa vào mô hình: <link ngay-07/quyet-dinh-thuoc-tinh.csv>
> - Bốn yêu cầu kiểm được rút từ nguyên tắc AI của OECD (chỉ số, ngưỡng, owner, nhịp kiểm): <link ngay-07/yeu-cau-kiem-duoc.csv>

## Tuân thủ pháp luật về AI

Điền ở Ngày 8.

> Thay dòng "Điền ở Ngày 8." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Thị trường CaseCo hoạt động và luật về AI áp dụng ở mỗi nơi (Luật 134/2025; EU AI Act nếu có hệ thống dùng ở EU): <...>
> - Số hệ thống rủi ro cao theo từng luật, và hệ thống nào hai luật xếp khác nhau: <link capstone/khung-ai/xep-loai-rui-ro.csv>
> - Ai trong CaseCo tự phân loại hệ thống trước khi đưa vào sử dụng, và ai ký hồ sơ phân loại: <...>
> - Ba nghĩa vụ ưu tiên nhất và hạn hoàn thành (ví dụ trước 2/12/2027 cho hệ thống thuộc Phụ lục III): <...>
> - Khung quản lý dùng để tổ chức việc tuân thủ (NIST AI RMF, ISO/IEC 42001) và lý do chọn: <...>

## Bộ máy quản trị AI

- Ủy ban Quản trị AI: do Giám đốc Rủi ro (CRO) chủ trì; thành viên gồm Giám đốc Pháp chế (GC), Cán bộ bảo vệ dữ liệu cá nhân (DPO), Giám đốc Công nghệ (CTO), Trưởng phòng Rủi ro AI (điều phối hồ sơ) và các giám đốc nghiệp vụ sở hữu hệ thống AI cấp 3 (Giám đốc Vận hành, Giám đốc Vận hành tài xế, Trưởng phòng Tuyển dụng tài xế). Nhóm Kiểm định mô hình tham dự để trình bày báo cáo kiểm định và thách thức kỹ thuật nhưng không biểu quyết phê duyệt. Ủy ban họp định kỳ hằng tháng (và họp đột xuất khi có sự cố nghiêm trọng hoặc hồ sơ cấp 3 khẩn), phê duyệt/trả lại/từ chối hệ thống `CAP_3`, ban hành Chính sách AI, quyết định chấp nhận rủi ro mức cao hoặc cấp ngoại lệ có thời hạn tối đa 90 ngày (không ngoại lệ cho sử dụng bị cấm), có quyền dừng hệ thống đang chạy, và báo cáo quý lên Hội đồng quản trị. Ủy ban nối trực tiếp với Hội đồng quản trị dữ liệu (Ngày 2) qua việc dùng chung danh mục mã hệ thống (`A01`–`A11`), chung chức danh chủ sở hữu nghiệp vụ, đồng bộ lịch họp/báo cáo và kế thừa kiểm soát dữ liệu Ngày 3–6 (phân loại, lineage, DPIA, datasheet) để một hệ thống không phải xin phê duyệt hai lần.
- Ba tuyến cho AI (chi tiết 7 vai trò V1–V7 ở `ngay-09/ba-tuyen.csv`):
  - Cơ quan quản trị: Hội đồng quản trị (HDQT) đặt khẩu vị rủi ro AI và nhận báo cáo quý về hệ thống cấp 3; Ủy ban Kiểm toán thuộc HĐQT (`UB_KT`, báo cáo `HDQT`) giám sát kiểm toán nội bộ và hệ thống kiểm soát rủi ro.
  - Tuyến 1: Chủ hệ thống là các giám đốc nghiệp vụ dùng kết quả (ví dụ Giám đốc Vận hành tài xế báo cáo COO, Giám đốc Sản phẩm khách hàng, Giám đốc Vận hành, Giám đốc Chăm sóc khách hàng, Trưởng phòng Tuyển dụng tài xế) sở hữu rủi ro, lập phiếu tiếp nhận và chịu trách nhiệm khi hệ thống gây hại; Nhóm Khoa học dữ liệu (báo cáo CTO) xây mô hình và viết tài liệu kỹ thuật nhưng không sở hữu quyết định nghiệp vụ.
  - Tuyến 2: Phòng Rủi ro AI (báo cáo CRO) soạn chính sách, giữ sổ đăng ký, tiếp nhận, phân cấp, phê duyệt `CAP_2` và thách thức đánh giá của tuyến 1; Nhóm Kiểm định mô hình báo cáo trực tiếp cho Giám đốc Rủi ro (CRO), độc lập hoàn toàn với CTO và Nhóm Khoa học dữ liệu, thực hiện kiểm định độc lập (`EV-KD`) và không phê duyệt; Cán bộ bảo vệ dữ liệu cá nhân DPO (báo cáo GC) duyệt DPIA và đồng phê duyệt mọi hệ thống xử lý dữ liệu cá nhân; Pháp chế (báo cáo GC) cho ý kiến về luật áp dụng (`EV-PC`).
  - Tuyến 3: Kiểm toán nội bộ đánh giá độc lập cả Tuyến 1 lẫn Tuyến 2 hằng năm (bao gồm đối chiếu sổ đăng ký với production và tính thực chất của thách thức), báo cáo trực tiếp lên Ủy ban Kiểm toán thuộc HĐQT (`UB_KT`), không báo cáo cho Ban điều hành.
- Chính sách AI (bản phác thảo tại `capstone/khung-ai/chinh-sach-ai.md`): do Giám đốc Rủi ro sở hữu, Phòng Rủi ro AI soạn và rà soát ít nhất mỗi 12 tháng (lần rà soát tiếp theo: `2027-12`), Ủy ban Quản trị AI phê duyệt. Ngoài 5 mục cấm nền tảng CM1–CM5 (suy luận cảm xúc từ sinh trắc trừ phát hiện buồn ngủ vì an toàn; dùng dân tộc/tôn giáo/quốc tịch hoặc biến thay thế; chấm điểm xã hội ngoài nền tảng; thu thập ảnh khuôn mặt không chọn lọc; thao túng gây hại), ba sử dụng bị cấm trọng tâm được kiểm soát ngay tại CaseCo là: (1) CM6 — không đưa dữ liệu cá nhân của khách hàng, tài xế (khiếu nại, số điện thoại, biển số, GPS, ghi âm, ảnh khuôn mặt) vào AI công cộng hoặc mô hình bên thứ ba chưa đăng ký, chưa có `EV-NCC` và điều khoản cấm dùng dữ liệu để huấn luyện; (2) CM7 — không dùng dữ liệu thu cho an toàn, xác thực (GPS/gia tốc SafeScore ngoài giờ chở khách, ảnh/vector FaceCheck, ghi âm tổng đài) làm biến đầu vào cho mô hình thưởng, ưu tiên cuốc, định giá hay tiếp thị; (3) CM8 — không để chatbot, TomTat hay mô hình ngôn ngữ tự gửi quyết định từ chối hoàn tiền, bác khiếu nại, giữ tiền cuốc hoặc kỷ luật khi chưa có nhân viên đọc và duyệt.
- Sổ đăng ký AI (`capstone/khung-ai/so-dang-ky-ai.csv`): hiện theo dõi 7 hệ thống AI thuộc danh mục `A01`–`A11`, gồm 4 hệ thống `CAP_3` (`A05` Phát hiện cuốc xe gian lận, `A08` SafeScore, `A10` DriverFast đang `CHO_PHE_DUYET`, `A11` FaceCheck), 2 hệ thống `CAP_2` (`A03` Gợi ý điểm đến, `A06` Chatbot hỗ trợ khách) và 1 hệ thống `CAP_1` (`A01` ETA). Phòng Rủi ro AI giữ sổ, cập nhật ngay khi có phiếu tiếp nhận mới, đổi mục đích, đổi phiên bản chính hoặc kết quả kiểm định, và đối chiếu hằng quý với nhật ký triển khai production để phát hiện hệ thống ngoài sổ hay lệch phiên bản. Với 3 hệ thống `CAP_3` đang chạy nhưng chưa có kiểm định độc lập (`A05`, `A08`, `A11`), Nhóm Kiểm định mô hình phải hoàn tất kiểm định bù (`EV-KD`) và trình Ủy ban thẩm định lại chậm nhất trước tháng `2027-09` (ưu tiên `A08` trong quý 1/2027, tiếp theo là `A05` và `A11`); `A10` giữ trạng thái `CHO_PHE_DUYET` cho đến khi nộp đủ bằng chứng `CAP_3`.
- Quy trình tiếp nhận và phê duyệt (theo `du-lieu/quy-tac-phan-cap.md` và `capstone/khung-ai/chinh-sach-ai.md`): mọi hệ thống AI mới hoặc thay đổi mục đích phải nộp phiếu tiếp nhận (`EV-HS`) cho Phòng Rủi ro AI sàng lọc cấm (`R0`), phân cấp từ cao xuống (`R3a`–`R3c`, `R2a`–`R2c`, `R1`) và ghi sổ trong 5 ngày làm việc với kết quả `TIEP_NHAN`, `BO_SUNG` hoặc `TU_CHOI`. Thẩm quyền phê duyệt và bằng chứng tối thiểu theo cấp:
  - `CAM` (`R0`): từ chối ngay; Trưởng phòng Rủi ro AI (`RR_AI`) ghi nhận với `EV-HS` và báo Ủy ban.
  - `CAP_3` (`R3a`, `R3b`, `R3c`): Ủy ban Quản trị AI (`UB_AI`) phê duyệt sau khi Nhóm Kiểm định (`KD`) ký `EV-KD`, thêm `DPO` nếu có dữ liệu cá nhân; bằng chứng tối thiểu gồm `EV-HS`, `EV-AIIA`, `EV-DS`, `EV-KD`, `EV-MC`, `EV-GS`, `EV-CN`, `EV-PC`, bổ sung `EV-DPIA` (nếu có dữ liệu cá nhân), `EV-NCC` (nếu dùng bên thứ ba) và `EV-CB` (với hệ thống quyết định về con người); thẩm định lại mỗi 12 tháng hoặc khi đổi mục đích.
  - `CAP_2` (`R2a`, `R2b`, `R2c`): Trưởng phòng Rủi ro AI (`RR_AI`) phê duyệt, thêm `DPO` nếu khớp `R2a`; bằng chứng tối thiểu gồm `EV-HS`, `EV-TDG`, bổ sung `EV-DPIA` (`R2a`), `EV-MB` (`R2b`), `EV-NCC` (`R2c`) và `EV-PC` (nếu chuyển dữ liệu ra nước ngoài); thẩm định lại mỗi 24 tháng hoặc khi đổi mục đích.
  - `CAP_1` (`R1`): Chủ hệ thống (`CHU_HT`) tự phê duyệt với `EV-HS`, `EV-TDG`; thẩm định lại `KHI_DOI_MUC_DICH`.
  - Tách nhiệm vụ bắt buộc: chủ hệ thống phải là chức danh nghiệp vụ (không phải IT, Kỹ thuật dữ liệu hay Nhóm Khoa học dữ liệu), không tự phê duyệt hệ thống `CAP_2`/`CAP_3` và không tự chấp nhận rủi ro mức cao; Nhóm Kiểm định mô hình không phê duyệt.
- Hệ thống làm đánh giá tác động trước Checkpoint 2 (`capstone/khung-ai/danh-gia-tac-dong.md`): chọn `A08` Điểm an toàn lái xe (SafeScore) vì là hệ thống rủi ro cao nhất đang vận hành (`CAP_3`, bậc EU `CAO`, đang chạy trên khoảng 42.000 tài xế, tác động trực tiếp đến thưởng và kỷ luật nhưng chưa qua kiểm định độc lập). Phần dùng lại từ DPIA Ngày 6 gồm bản đồ luồng dữ liệu cảm biến phanh gấp/tăng tốc/tốc độ/định vị gắn mã tài xế, cơ sở pháp lý theo Luật 91/2025/QH15 và GDPR, biện pháp mã hóa, phân quyền truy cập và cơ chế quyền của chủ thể dữ liệu; phần đánh giá tác động AI bổ sung các tác hại ngoài quyền riêng tư (sai số cảm biến gây cắt thưởng hoặc kỷ luật oan, thiên lệch theo mật độ giao thông nội đô/giờ cao điểm, nguy cơ đóng dấu tự động khi kỷ luật, lạm dụng dữ liệu sang mục đích ngoài an toàn), quyền giải thích/khiếu nại và kế hoạch giám sát của con người.
