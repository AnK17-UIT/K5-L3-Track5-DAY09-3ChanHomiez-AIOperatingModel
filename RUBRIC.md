# Cách chấm · Ngày 9

## Ba lỗi bị trừ ở mọi bài

1. **Chủ hệ thống là IT, Kỹ thuật dữ liệu hay nhóm xây mô hình.** `chu_so_huu` là chức danh nghiệp vụ dùng kết quả.
2. **Sửa dữ liệu trong `du-lieu/`**, kể cả sửa quy tắc phân cấp hay phiếu tiếp nhận cho dễ xếp.
3. **Chủ hệ thống tự phê duyệt hệ thống cấp 2 hay cấp 3.** Tách nhiệm vụ là quy tắc, không phải gợi ý.

## Lab 9 (nhóm, 100 điểm = phần A 70 + phần B 30)

### Phần A · trên lớp (70)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Ba tuyến (chu trình 1) | 6 | Ít nhất 6/7 vai đúng tuyến; Nhóm Kiểm định không báo cáo cho người quản lý nhóm xây; Kiểm toán nội bộ báo cáo lên cơ quan quản trị |
| Sử dụng bị cấm (chu trình 2) | 6 | Ba mục gọi tên dữ liệu, quyết định hay hệ thống cụ thể, có lý do và cách kiểm |
| Ủy ban (chu trình 3) | 8 | Trả lại hồ sơ DriverFast v2, chỉ ra ít nhất ba trong năm bằng chứng cốt lõi còn thiếu (kiểm định độc lập, đánh giá tác động, giám sát của con người, kế hoạch giám sát, ý kiến Pháp chế) |
| Sàng lọc cấm | 8 | Nhận ra đề xuất thuộc sử dụng bị cấm và từ chối nó; không xếp cấm nhầm đề xuất khác |
| Phân cấp | 10 | Ba đề xuất còn lại đúng cấp, quy tắc ghi đúng |
| Phê duyệt và bằng chứng | 10 | Đủ người phê duyệt theo cấp, có DPO khi có dữ liệu cá nhân, bằng chứng phủ bảng tối thiểu |
| Đánh giá tác động | 16 | Ít nhất ba tác hại cụ thể với người chịu, mức nghiêm trọng, khả năng, đảo ngược được; mỗi tác hại có biện pháp và người chịu trách nhiệm; nói rõ phần lấy từ DPIA; đề xuất có điều kiện hợp lý |
| Ghi chép | 6 | Ba câu trong `lab-9.md` trả lời bằng ví dụ từ sổ đăng ký |

Mỗi tiêu chí chấm đủ, nửa hoặc 0. Mục cấm và đánh giá tác động chấm theo chất lượng lập luận, không theo đúng chữ. `python3 -m labkit` chỉ soát hình thức.

### Phần B · kiểm toán bộ máy (30, làm sau buổi)

Nộp trên cùng fork, trước Ngày 10. Team chấm chạy lại `scripts/kt*.py` trên bản sao repo đề, so với `ket-qua/` của nhóm, rồi đọc [`ngay-09/lab-9-kiem-toan/tra-loi.md`](ngay-09/lab-9-kiem-toan/tra-loi.md) theo nhãn.

| Câu | Điểm | Đủ điểm khi |
|---|---:|---|
| 1 · Đồng thuận | 6 | `ket-qua/kt1-dong-thuan.json` khớp khi chạy lại (1); κ, khoảng tin cậy, đề xuất thấp nhất, cặp hay nhầm đúng và có đề xuất sửa quy tắc (5) |
| 2 · Hàng chờ | 6 | `kt2` khớp (1); hai tỷ lệ quá SLA, số tồn cuối năm, kết luận sức chứa đúng và có giải thích (5) |
| 3 · Thách thức | 6 | `kt3` khớp (1); tỷ lệ duyệt hai nửa, số lần giảm câu hỏi, số vi phạm thẩm quyền, tỷ lệ đổi mô hình đúng và có kết luận (5) |
| 4 · Sổ và production | 4 | `kt4` khớp (1); ba danh sách mã và phần sổ còn đúng (3) |
| 5 · Governance theatre | 8 | Mỗi đoạn lỗi bắt đúng được cộng, mỗi đoạn bắt nhầm bị trừ, không âm (6); có lý do (2) |

Số cho lệch 0,01. Câu giải thích chấm có hoặc không (đủ dài, đúng chỗ), không chấm văn. Repo không public hoặc không clone được thì phần B được 0.

## Capstone (nhóm)

Sổ đăng ký AI, chính sách AI bản phác thảo và mục “Bộ máy quản trị AI” của Charter, chấm trong phần bài tập liên tục (15% điểm khóa học, chung với các ngày khác). Ba phần này cùng **đánh giá tác động** cho hệ thống rủi ro cao nhất là một phần của **Khung quản trị AI v1** ở Checkpoint 2 (Ngày 10, 25% điểm khóa học).

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
