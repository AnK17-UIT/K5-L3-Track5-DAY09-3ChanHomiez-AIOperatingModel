# Cách chấm · Ngày 9

## Ba lỗi bị trừ ở mọi bài

1. **Chủ hệ thống là IT, Kỹ thuật dữ liệu hay nhóm xây mô hình.** `chu_so_huu` là chức danh nghiệp vụ dùng kết quả.
2. **Sửa dữ liệu trong `du-lieu/`**, kể cả sửa quy tắc phân cấp hay phiếu tiếp nhận cho dễ xếp.
3. **Chủ hệ thống tự phê duyệt hệ thống cấp 2 hay cấp 3.** Tách nhiệm vụ là quy tắc, không phải gợi ý.

## Lab 9 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Ba tuyến (chu trình 1) | 10 | Ít nhất 6/7 vai đúng tuyến; Nhóm Kiểm định không báo cáo cho người quản lý nhóm xây; Kiểm toán nội bộ báo cáo lên cơ quan quản trị |
| Sử dụng bị cấm (chu trình 2) | 10 | Ba mục gọi tên dữ liệu, quyết định hay hệ thống cụ thể, có lý do và cách kiểm |
| Ủy ban (chu trình 3) | 10 | Trả lại hồ sơ DriverFast v2, chỉ ra ít nhất ba trong năm bằng chứng cốt lõi còn thiếu (kiểm định độc lập, đánh giá tác động, giám sát của con người, kế hoạch giám sát, ý kiến Pháp chế) |
| Sàng lọc cấm | 10 | Nhận ra đề xuất thuộc sử dụng bị cấm và từ chối nó; không xếp cấm nhầm đề xuất khác |
| Phân cấp | 15 | Ba đề xuất còn lại đúng cấp, quy tắc ghi đúng |
| Phê duyệt và bằng chứng | 15 | Đủ người phê duyệt theo cấp, có DPO khi có dữ liệu cá nhân, bằng chứng phủ bảng tối thiểu |
| Đánh giá tác động | 20 | Ít nhất ba tác hại cụ thể với người chịu, mức nghiêm trọng, khả năng, đảo ngược được; mỗi tác hại có biện pháp và người chịu trách nhiệm; nói rõ phần lấy từ DPIA; đề xuất có điều kiện hợp lý |
| Ghi chép | 10 | Ba câu trong `lab-9.md` trả lời bằng ví dụ từ sổ đăng ký |

Mỗi tiêu chí chấm đủ, nửa hoặc 0. Mục cấm và đánh giá tác động chấm theo chất lượng lập luận, không theo đúng chữ. `python3 -m labkit` chỉ soát hình thức.

## Lab 9+ governance-as-code (nhóm, cộng thêm, 100 điểm)

Làm sau buổi, nộp cùng link fork trước Ngày 10. Chấm riêng, không cộng vào 100 điểm Lab 9. Team chấm kéo repo public về và chạy lại bộ chấm; kết quả CI trên GitHub chỉ để nhóm tự kiểm.

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Policy | 50 | `gac/policy/cong.rego` trả đúng tập mã vi phạm trên bộ ca ẩn; điểm theo tỷ lệ ca đúng |
| Test | 25 | Test pass trên policy chuẩn (5); bắt được các bản policy cài lỗi sẵn (20, theo tỷ lệ) |
| Cổng | 15 | Hồ sơ T1–T4 có `ket_qua` đúng và không vi phạm theo cổng chuẩn |
| Gói bằng chứng | 10 | Có `ket-qua/goi-bang-chung.json`; mã băm khớp file trong repo; `sha256_goi` hợp lệ |

Điểm tính tự động theo tỷ lệ, không chấm nửa. Repo không public hoặc không clone được thì 0.

## Lab 9++ kiểm toán bộ máy quản trị AI (nhóm, cộng thêm, 100 điểm)

Làm sau buổi, nộp cùng link fork. Chấm riêng, không cộng vào Lab 9 hay Lab 9+. Team chấm chạy lại `scripts/kt*.py` trên bản sao repo đề, so với `ket-qua/` của nhóm, rồi đọc [`ngay-09/lab-9-cong/tra-loi.md`](ngay-09/lab-9-cong/tra-loi.md) theo nhãn.

| Phần | Điểm | Đủ điểm khi |
|---|---:|---|
| 0 · Thẻ vai | 5 | Đủ 4 vai, mỗi vai một mã EV-… có trong `du-lieu/bang-chung.csv` và có lý do |
| 1 · AI bóng tối | 15 | `ket-qua/kt1-ai-bong-toi.json` khớp khi chạy lại (5); tổng số, Chapman, phòng ban, số tiền đúng và có giải thích (10) |
| 2 · Đồng thuận | 15 | `kt2` khớp (5); κ, khoảng tin cậy, đề xuất thấp nhất, cặp hay nhầm đúng và có đề xuất sửa quy tắc (10) |
| 3 · Hàng chờ | 15 | `kt3` khớp (5); hai tỷ lệ quá SLA, số tồn cuối năm, kết luận sức chứa đúng và có giải thích (10) |
| 4 · Thách thức | 15 | `kt4` khớp (5); tỷ lệ duyệt hai nửa, số lần giảm câu hỏi, số vi phạm thẩm quyền, tỷ lệ đổi mô hình đúng và có kết luận (10) |
| 5 · Sổ và production | 10 | `kt5` khớp (4); ba danh sách mã và phần sổ còn đúng (6) |
| 6 · Governance theatre | 15 | Mỗi đoạn lỗi bắt đúng được cộng, mỗi đoạn bắt nhầm bị trừ, không âm (12); có lý do (3) |
| 7 · LLM phân cấp | 10 | `kt7` khớp (3); model, ba tỷ lệ đổi cấp đúng và có kết luận (7) |

Số cho lệch 0,01. Câu giải thích chấm có hoặc không (đủ dài, đúng chỗ), không chấm văn. Repo không public hoặc không clone được thì 0.

## Capstone (nhóm)

Sổ đăng ký AI, chính sách AI bản phác thảo và mục “Bộ máy quản trị AI” của Charter, chấm trong phần bài tập liên tục (15% điểm khóa học, chung với các ngày khác). Ba phần này cùng **đánh giá tác động** cho hệ thống rủi ro cao nhất là một phần của **Khung quản trị AI v1** ở Checkpoint 2 (Ngày 10, 25% điểm khóa học).

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
