# Lab 9 · Phần B · Kiểm toán bộ máy quản trị AI (30 điểm, ~75 phút, làm sau buổi)

Phần A trên lớp (70 điểm), nhóm dựng bộ máy: ba tuyến, sử dụng bị cấm, Ủy ban, quy tắc phân cấp, người phê duyệt, sổ đăng ký. Phần B đổi vai: nhóm là **kiểm toán nội bộ** (tuyến 3) của CaseCo vào cuối năm 2026. Việc của nhóm là kiểm tra bộ máy đó có chạy thật không, hay chỉ đẹp trên giấy. Phần B nộp trên cùng fork, trước Ngày 10. Hai phần cộng lại thành **100 điểm của Lab 9**.

| # | Câu hỏi | Kỹ thuật | Lệnh | Phút |
|---|---|---|---|---|
| 1 | Cùng một quy tắc phân cấp, các nhóm có xếp cùng một cấp không? | Fleiss κ giữa 12 nhóm trên 20 đề xuất, khoảng tin cậy bootstrap, cặp cấp hay bị nhầm | `python3 scripts/kt1_dong_thuan.py` | 15 |
| 2 | Đưa mọi hồ sơ lên Ủy ban thì có an toàn hơn không? | Mô phỏng hàng chờ một năm, so một cửa với phân tầng, quét sức chứa | `python3 scripts/kt2_hang_doi.py` | 15 |
| 3 | Ủy ban và tuyến 2 thách thức thật, hay chỉ đóng dấu? | Biên bản 12 phiên, 40 phát hiện kiểm định, kiểm tra thẩm quyền chấp nhận rủi ro | `python3 scripts/kt3_thach_thuc.py` | 15 |
| 4 | Sổ đăng ký còn khớp với những gì đang chạy production không? | Đối chiếu sổ với nhật ký triển khai: quá hạn, lệch phiên bản, đổi mục đích, ngoài sổ | `python3 scripts/kt4_so_dang_ky.py` | 10 |
| 5 | Báo cáo thường niên "đẹp" có đáng tin không? | Bắt lỗi "governance theatre" trong [`bao-cao-thuong-nien-quan-tri-ai.md`](bao-cao-thuong-nien-quan-tri-ai.md) | — | 15 |
| 6 | Ghi tờ trả lời, commit `ket-qua/kt*` và [`tra-loi.md`](tra-loi.md), push | | | 5 |

Dữ liệu nằm ở `du-lieu/kiem-toan/` và đều hư cấu. Không sửa `du-lieu/`. Mọi phép ngẫu nhiên đã cố định hạt giống, nên chạy lại sẽ ra đúng số cũ. Mỗi script ghi vào `ket-qua/` hai file: `.json` cho team chấm và `.md` cho nhóm đọc.

## Đọc kết quả

- **Fleiss κ** đo mức các nhóm đồng ý với nhau, sau khi trừ phần trùng do ngẫu nhiên. Theo thang Landis–Koch, 0,41–0,60 là "vừa phải". Nếu người dùng quy tắc chỉ đồng ý ở mức vừa phải, cùng một hệ thống có thể lên Ủy ban hoặc không, tùy ai điền phiếu. Xem **cặp cấp hay bị nhầm** và **đề xuất có P_i thấp nhất** để biết câu chữ nào trong quy tắc cần sửa.
- **Hàng chờ**: SLA là số ngày tối đa cam kết từ lúc nộp đến lúc được xét. Ủy ban họp 30 ngày một lần thì không bao giờ đạt SLA 7 ngày cho hồ sơ cấp 1, dù mỗi phiên xử lý bao nhiêu hồ sơ. Thêm sức chứa chỉ giải quyết được tồn đọng, còn chu kỳ họp vẫn vậy.
- **Thách thức thực chất** (effective challenge), theo SR 11-7 và SR 26-2 của Fed, là phân tích phản biện do người độc lập thực hiện: đủ hiểu biết và **đủ quyền buộc thay đổi**. Nhiều phát hiện chưa chứng minh được gì. Cần xem bao nhiêu phát hiện dẫn tới sửa mô hình, và ai đã chấp nhận rủi ro. Chủ hệ thống tự chấp nhận rủi ro mức CAO trên hệ thống của mình là vi phạm tách nhiệm vụ.
- **Sổ đăng ký sống**: hệ thống đã đổi phiên bản hay đổi mục đích mà chưa thẩm định lại thì sổ ghi một đằng, production chạy một nẻo. Đây là các lỗi không phù hợp hay gặp nhất khi đánh giá ISO/IEC 42001.
- **Governance theatre**: báo cáo đếm hoạt động (số phiên họp, số hồ sơ duyệt, "100%") thay cho kết quả (rủi ro nào đã chặn được, thay đổi nào đã buộc phải làm). Đối chiếu từng đoạn với số liệu nhóm vừa tính ở câu 1–4.

## Chấm điểm (30)

| Câu | Điểm | Cách chấm |
|---|---:|---|
| 1 · Đồng thuận | 6 | `ket-qua/kt1-dong-thuan.json` khớp khi team chấm chạy lại (1); κ, khoảng tin cậy, đề xuất thấp nhất, cặp hay nhầm đúng và có đề xuất sửa quy tắc (5, mỗi ý 1) |
| 2 · Hàng chờ | 6 | `kt2` khớp (1); hai tỷ lệ quá SLA, số tồn cuối năm, kết luận sức chứa đúng và có giải thích (5, mỗi ý 1) |
| 3 · Thách thức | 6 | `kt3` khớp (1); tỷ lệ duyệt hai nửa năm, số lần giảm câu hỏi, số vi phạm thẩm quyền, tỷ lệ đổi mô hình đúng và có kết luận (5, mỗi ý 1) |
| 4 · Sổ và production | 4 | `kt4` khớp (1); ba danh sách mã hệ thống và phần sổ còn đúng (3, mỗi ý 0,75) |
| 5 · Governance theatre | 8 | So danh sách đoạn lỗi với đáp án: mỗi đoạn đúng được cộng, mỗi đoạn bắt nhầm bị trừ, không âm (6); có lý do (2) |

Số trong tờ trả lời lấy từ `ket-qua/`, làm tròn hai chữ số thập phân; máy chấm cho lệch 0,01. Repo không public hoặc không clone được thì 0 điểm.

## Nguồn

- Đồng thuận khi phân loại theo EU AI Act: [ExploreGen (arXiv:2407.12454)](https://arxiv.org/abs/2407.12454), ba người gán nhãn đạt Fleiss κ = 0,491; [Navigating the EU AI Act Maze using a Decision-Tree Approach (ACM, doi:10.1145/3677174)](https://dl.acm.org/doi/10.1145/3677174); [From Legal Text to AI-specific Risk Sources (arXiv:2609.13535)](https://arxiv.org/abs/2609.13535), κ = 0,69 khi phân loại yêu cầu chứ không phải hệ thống.
- Nút thắt phê duyệt: [Risks and Controls for Multi-Agent Systems (arXiv:2608.26626)](https://arxiv.org/abs/2608.26626), đề xuất đo tuổi hàng chờ và tải duyệt theo cấp; [enz.ai về quy trình tiếp nhận](https://www.enz.ai/ai-governance-intake-process).
- Thách thức thực chất: Fed [SR 11-7](https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm) và hướng dẫn thay thế SR 26-2 (17/4/2026), tóm tắt bởi [Baker Tilly](https://www.bakertilly.com/insights/updated-interagency-guidance-on-model-risk-management) và [Sia Partners](https://www.sia-partners.com/en/insights/publications/sr-11-7-vs-sr-26-2-model-risk-management-modernization).
- Lỗi không phù hợp hay gặp khi đánh giá ISO/IEC 42001 (sổ thiếu, gộp đánh giá rủi ro với đánh giá tác động, cập nhật nhà cung cấp không theo dõi): [GlobalCert](https://www.glocertinternational.com/resources/articles/common-iso-42001-nonconformities/), [SecureAudit](https://www.secureaudit.nl/en/knowledge-base/common-nonconformities-iso-42001-audit), [4CPL](https://www.4cpl.com/blog/common-iso-42001-nonconformities-top-findings-fixes/), [TCSA về khác biệt đánh giá rủi ro và đánh giá tác động](https://www.tcsa.in/learn/ai-risk-vs-impact-assessment).
- Sự cố và báo cáo sự cố: [MIT AI Incident Tracker, cập nhật 6/2026](https://airisk.mit.edu/blog/ai-incident-tracker-june-2026-update).
- Ethics washing: [Beyond AI Ethics Washing (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13799349/); [Beyond ethics washing: evaluating the responsiveness of US, EU, and UN AI governance (AI and Ethics 2026)](https://link.springer.com/article/10.1007/s43681-026-01219-8); [From ethics washing to enforceable accountability (AI & Society 2026)](https://link.springer.com/article/10.1007/s00146-026-02980-4); nghiên cứu tình huống bốn công ty lớn [arXiv:2611.21629](https://arxiv.org/abs/2611.21629): thiếu quyền vận hành thì quản trị đạo đức chỉ hiện diện trên giấy.

Đây là bài tập với dữ liệu hư cấu, không phải tư vấn pháp lý.
