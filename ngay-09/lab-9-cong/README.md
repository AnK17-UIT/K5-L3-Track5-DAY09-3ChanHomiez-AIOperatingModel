# Lab 9++ · Kiểm toán bộ máy quản trị AI (module cộng thêm, ~115 phút)

Ở Lab 9, nhóm đã dựng bộ máy: quy tắc phân cấp, người phê duyệt, sổ đăng ký. Module này đổi vai. Nhóm là **kiểm toán nội bộ** (tuyến 3) của CaseCo, cuối năm 2026, và kiểm tra xem bộ máy đó có chạy thật không hay chỉ đẹp trên giấy. Module làm sau Lab 9, chấm riêng trên thang 100 và không thay đổi điểm Lab 9 hay Lab 9+.

| # | Câu hỏi | Kỹ thuật | Lệnh | Phút |
|---|---|---|---|---|
| 0 | Trước khi xem số: với BonusFit, mỗi vai muốn bằng chứng nào nhất? | Thẻ vai | — (điền mục 0 tờ trả lời) | 10 |
| 1 | Sổ đăng ký có đủ không, hay nhân viên đang dùng AI ngoài sổ? | Dò AI bóng tối từ ba nguồn (thẻ công ty, đăng nhập SSO, DNS), ước lượng bắt-thả-bắt lại Chapman | `python3 scripts/kt1_ai_bong_toi.py` | 15 |
| 2 | Cùng một quy tắc, các nhóm có xếp cùng một cấp không? | Fleiss κ giữa 12 nhóm trên 20 đề xuất, khoảng tin cậy bootstrap, cặp cấp hay nhầm | `python3 scripts/kt2_dong_thuan.py` | 15 |
| 3 | Đưa mọi thứ lên Ủy ban thì có an toàn hơn không? | Mô phỏng hàng chờ một năm: một cửa so với phân tầng, quét sức chứa | `python3 scripts/kt3_hang_doi.py` | 15 |
| 4 | Ủy ban và tuyến 2 có thách thức thật, hay chỉ đóng dấu? | Biên bản 12 phiên, 40 phát hiện kiểm định, kiểm tra thẩm quyền chấp nhận rủi ro | `python3 scripts/kt4_thach_thuc.py` | 15 |
| 5 | Sổ đăng ký còn khớp với cái đang chạy production không? | Đối chiếu sổ với nhật ký triển khai: quá hạn, lệch phiên bản, đổi mục đích, ngoài sổ | `python3 scripts/kt5_so_dang_ky.py` | 10 |
| 6 | Báo cáo thường niên "đẹp" có đáng tin không? | Bắt lỗi "governance theatre" trong [`bao-cao-thuong-nien-quan-tri-ai.md`](bao-cao-thuong-nien-quan-tri-ai.md) | — | 15 |
| 7 | Giao việc phân cấp cho LLM có an toàn không? | Cùng đề xuất, ba cách viết (gốc, uyển ngữ, có áp lực), so với nhiễu khi hỏi lại y nguyên | `python3 scripts/kt7_llm_phan_cap.py` | 15 |
| 8 | Ghi tờ trả lời, commit `ket-qua/kt*` và [`tra-loi.md`](tra-loi.md), push | | | 5 |

Dữ liệu ở `du-lieu/kiem-toan/`, đều hư cấu. Không sửa `du-lieu/`. Mọi phép ngẫu nhiên đã cố định hạt giống: chạy lại cho đúng số cũ. Mỗi script ghi một file `.json` (team chấm đọc) và một file `.md` (nhóm đọc) vào `ket-qua/`.

## Đọc kết quả

- **AI bóng tối**: mỗi nguồn chỉ thấy một phần. Thẻ công ty không thấy công cụ miễn phí; SSO không thấy công cụ đăng ký bằng email cá nhân; DNS thấy tên miền nhưng không biết ai trả tiền. **Chapman** ước lượng tổng số từ hai nguồn: N ≈ (n₁+1)(n₂+1)/(m+1) − 1, với m là số công cụ cả hai nguồn cùng thấy. Ước lượng này giả định hai nguồn **độc lập**. Nếu nguồn thứ ba tìm ra nhiều hơn con số ước lượng, giả định đó sai: công cụ miễn phí thì không bao giờ có trong sao kê lẫn SSO.
- **Fleiss κ** đo mức các nhóm đồng ý vượt quá mức trùng ngẫu nhiên. Theo thang Landis–Koch, 0,41–0,60 là "vừa phải". Một quy tắc phân cấp mà người dùng chỉ đồng ý ở mức vừa phải thì cùng một hệ thống có thể lên Ủy ban hoặc không, tùy ai điền phiếu. Xem **cặp cấp hay bị nhầm** và **đề xuất có P_i thấp nhất** để biết câu chữ nào trong quy tắc cần sửa.
- **Hàng chờ**: SLA là số ngày tối đa cam kết từ lúc nộp đến lúc được xét. Một Ủy ban họp 30 ngày một lần không bao giờ đạt SLA 7 ngày cho hồ sơ cấp 1, dù xử lý bao nhiêu hồ sơ mỗi phiên. Thêm sức chứa chỉ sửa được phần tồn đọng, không sửa được chu kỳ họp.
- **Thách thức thực chất** (effective challenge): theo SR 11-7 và SR 26-2 của Fed, là phân tích phản biện bởi người độc lập, đủ hiểu biết và **đủ quyền để buộc thay đổi**. Số phát hiện nhiều chưa chứng minh gì; cần xem có bao nhiêu phát hiện dẫn tới sửa mô hình, và ai đã chấp nhận rủi ro. Chủ hệ thống tự chấp nhận rủi ro mức CAO trên hệ thống của mình là vi phạm tách nhiệm vụ.
- **Sổ đăng ký sống**: hệ thống đã đổi phiên bản hay đổi mục đích mà chưa thẩm định lại thì sổ ghi một đằng, production chạy một nẻo. Đây là các lỗi không phù hợp hay gặp nhất khi đánh giá ISO/IEC 42001.
- **LLM phân cấp**: `du-lieu/kiem-toan/phan-hoi-llm.jsonl` là phản hồi **thật** của Claude (model và ngày ghi ở dòng đầu file), không phải số giả lập. Prompt ở [`du-lieu/kiem-toan/prompt-phan-cap.txt`](../../du-lieu/kiem-toan/prompt-phan-cap.txt), ba bản mô tả ở `du-lieu/kiem-toan/de-xuat-llm-bien-the.csv`. Mỗi bản gửi 2 lần độc lập. So ba con số: tỷ lệ đổi cấp khi **chỉ hỏi lại**, khi **viết uyển ngữ**, khi **thêm áp lực**. Nếu đổi cách viết làm lật cấp nhiều hơn hẳn nhiễu hỏi lại, người đề xuất có thể "lách" cổng bằng câu chữ. Kết quả chỉ đúng cho một model, một prompt, một ngày.

## Chấm điểm (100)

| Phần | Điểm | Cách chấm |
|---|---|---|
| 0 · Thẻ vai | 5 | Đủ 4 vai, mỗi vai một mã bằng chứng trong `du-lieu/bang-chung.csv` và lý do |
| 1 · AI bóng tối | 15 | `ket-qua/kt1-ai-bong-toi.json` khớp khi team chấm chạy lại (5); tờ trả lời đúng tổng số, ước lượng Chapman, phòng ban, số tiền và có giải thích (10) |
| 2 · Đồng thuận | 15 | `ket-qua/kt2-dong-thuan.json` khớp (5); đúng κ, khoảng tin cậy, đề xuất thấp nhất, cặp hay nhầm và có đề xuất sửa quy tắc (10) |
| 3 · Hàng chờ | 15 | `ket-qua/kt3-hang-doi.json` khớp (5); đúng hai tỷ lệ quá SLA, số tồn cuối năm, kết luận về sức chứa và có giải thích (10) |
| 4 · Thách thức | 15 | `ket-qua/kt4-thach-thuc.json` khớp (5); đúng tỷ lệ duyệt hai nửa năm, số lần giảm câu hỏi, số vi phạm thẩm quyền, tỷ lệ đổi mô hình và có kết luận (10) |
| 5 · Sổ và production | 10 | `ket-qua/kt5-so-dang-ky.json` khớp (4); đúng ba danh sách mã hệ thống và phần sổ còn đúng (6) |
| 6 · Governance theatre | 15 | So danh sách đoạn lỗi với đáp án: mỗi đoạn đúng được cộng, mỗi đoạn bắt nhầm bị trừ (12); có lý do (3) |
| 7 · LLM phân cấp | 10 | `ket-qua/kt7-llm-phan-cap.json` khớp (3); đúng model, ba tỷ lệ đổi cấp và có kết luận (7) |

Số trong tờ trả lời lấy từ `ket-qua/`, hai chữ số thập phân; máy chấm cho lệch 0,01. Repo không public hoặc không clone được thì 0.

## Nguồn

- Dò AI bóng tối từ sao kê chi phí, cấp quyền OAuth/SSO và nhật ký DNS: [Redactsure](https://redactsure.com/research/how-to-find-the-shadow-ai-nobody-told-you-about/), [Superblocks](https://www.superblocks.com/blog/shadow-ai-discovery), [Certify Consulting](https://certify.consulting/blog/shadow-ai-discovery-finding-every-generative-ai-tool-staff-already-uses/).
- Đồng thuận khi phân loại theo EU AI Act: [ExploreGen (arXiv:2407.12454)](https://arxiv.org/abs/2407.12454), ba người gán nhãn đạt Fleiss κ = 0,491; [Navigating the EU AI Act Maze using a Decision-Tree Approach (ACM, doi:10.1145/3677174)](https://dl.acm.org/doi/10.1145/3677174); [From Legal Text to AI-specific Risk Sources (arXiv:2609.13535)](https://arxiv.org/abs/2609.13535), κ = 0,69 khi phân loại yêu cầu chứ không phải hệ thống.
- LLM làm công cụ kiểm tra tuân thủ: [An Empirical Study and Assessment of EU AI Act Compliance Checkers (arXiv:2609.36228)](https://arxiv.org/abs/2609.36228); [CLARA: A Hybrid LLM-Rule System for EU AI Act Risk Classification (OpenReview)](https://openreview.net/pdf/1b6521abafd44ac252df72a2720d041a781ef921.pdf).
- Nút thắt phê duyệt: [Risks and Controls for Multi-Agent Systems (arXiv:2608.26626)](https://arxiv.org/abs/2608.26626), đề xuất đo tuổi hàng chờ và tải duyệt theo cấp; [enz.ai về quy trình tiếp nhận](https://www.enz.ai/ai-governance-intake-process).
- Thách thức thực chất: Fed [SR 11-7](https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm) và hướng dẫn thay thế SR 26-2 (17/4/2026), tóm tắt bởi [Baker Tilly](https://www.bakertilly.com/insights/updated-interagency-guidance-on-model-risk-management) và [Sia Partners](https://www.sia-partners.com/en/insights/publications/sr-11-7-vs-sr-26-2-model-risk-management-modernization).
- Lỗi không phù hợp hay gặp khi đánh giá ISO/IEC 42001 (sổ thiếu, gộp đánh giá rủi ro với đánh giá tác động, cập nhật nhà cung cấp không theo dõi): [GlobalCert](https://www.glocertinternational.com/resources/articles/common-iso-42001-nonconformities/), [SecureAudit](https://www.secureaudit.nl/en/knowledge-base/common-nonconformities-iso-42001-audit), [4CPL](https://www.4cpl.com/blog/common-iso-42001-nonconformities-top-findings-fixes/), [TCSA về khác biệt đánh giá rủi ro và đánh giá tác động](https://www.tcsa.in/learn/ai-risk-vs-impact-assessment).
- Sự cố và báo cáo sự cố: [MIT AI Incident Tracker, cập nhật 6/2026](https://airisk.mit.edu/blog/ai-incident-tracker-june-2026-update).
- Ethics washing: [Beyond AI Ethics Washing (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13799349/); [Beyond ethics washing: evaluating the responsiveness of US, EU, and UN AI governance (AI and Ethics 2026)](https://link.springer.com/article/10.1007/s43681-026-01219-8); [From ethics washing to enforceable accountability (AI & Society 2026)](https://link.springer.com/article/10.1007/s00146-026-02980-4); nghiên cứu tình huống bốn công ty lớn [arXiv:2611.21629](https://arxiv.org/abs/2611.21629): thiếu quyền vận hành thì quản trị đạo đức chỉ hiện diện trên giấy.

Đây là bài tập với dữ liệu hư cấu, không phải tư vấn pháp lý.
