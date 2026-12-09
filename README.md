<p align="center">
  <img src="docs/assets/hero.svg" alt="Bộ máy quản trị AI · Track 5 · Ngày 9" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%209-667085?style=flat-square">
</p>

<h3 align="center">Ai phê duyệt một mô hình,<br><em>và dựa trên bằng chứng nào?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), sơ đồ tổ chức, các đề xuất BonusFit, TomTat, SacDien, GiongNoi, hồ sơ DriverFast v2 và mọi tài liệu trong [`du-lieu/`](du-lieu/) là giả lập. Tóm tắt trong [`du-lieu/tom-tat-bo-may-va-mrm.md`](du-lieu/tom-tat-bo-may-va-mrm.md) và [`du-lieu/tom-tat-danh-gia-tac-dong.md`](du-lieu/tom-tat-danh-gia-tac-dong.md) là diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**.

Ngày 8 xếp các hệ thống AI của CaseCo theo hai luật. Ngày 9 hỏi **ai trong công ty quyết định**: ai sở hữu rủi ro, ai kiểm định, ai phê duyệt, dựa trên bằng chứng gì. Nhóm đặt bảy vai vào **ba tuyến**, viết ba **sử dụng bị cấm** cho chính sách AI, đóng vai **Ủy ban Quản trị AI** quyết định hồ sơ DriverFast v2, rồi chạy bốn đề xuất mới qua **quy trình tiếp nhận**: sàng lọc cấm, phân cấp, chọn người phê duyệt và bằng chứng, ghi sổ, và đánh giá tác động cho đề xuất rủi ro nhất. Cuối buổi, nhóm lập **sổ đăng ký AI** và phác thảo **chính sách AI** của CaseCo.

**Hình thức:** ba chu trình, Lab 9 và capstone làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. Mọi bài là sửa file CSV, Markdown rồi chạy script. Mở [`docs/lab/huong-dan-hoc-vien-ngay-9.html`](docs/lab/huong-dan-hoc-vien-ngay-9.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- thiết kế bộ máy quản trị AI theo **ba tuyến**, nối **Ủy ban Quản trị AI** với Hội đồng quản trị dữ liệu của Ngày 2;
- viết **chính sách AI** có phân cấp, quy tắc phê duyệt và **sử dụng bị cấm** kiểm được;
- lập **sổ đăng ký AI** và chạy một đề xuất qua **quy trình tiếp nhận** theo cấp rủi ro;
- kết hợp **DPIA** với **đánh giá tác động của hệ thống AI** cho một hệ thống;
- giải thích **thách thức hiệu quả** và **kiểm định độc lập** trong quản lý rủi ro mô hình.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được cả sáu script của lab.

2. Đọc [`du-lieu/tom-tat-bo-may-va-mrm.md`](du-lieu/tom-tat-bo-may-va-mrm.md) (khoảng 10 phút). Mang theo bài cá nhân sau Ngày 8 (nghĩa vụ của một hệ thống rủi ro cao).

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>vụ trợ cấp Hà Lan"] --> C1["0:10 Chu trình 1<br/>ba tuyến"]
    C1 --> C2["0:30 Chu trình 2<br/>chính sách, tiếp nhận"]
    C2 --> C3["0:50 Chu trình 3<br/>Ủy ban quyết định"]
    C3 --> L["1:20 Lab 9<br/>tiếp nhận và sổ đăng ký"]
    L --> K["2:10 Capstone<br/>sổ đăng ký, chính sách AI"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: vụ trợ cấp chăm sóc trẻ ở Hà Lan. Ai trong bộ máy đã có thể dừng mô hình? Bình chọn | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · Bộ máy và ba tuyến: đặt bảy vai vào tuyến, ghi mỗi vai báo cáo cho ai | [`ngay-09/ba-tuyen.csv`](ngay-09/ba-tuyen.csv) |
| 0:30–0:50 | Chu trình 2 · Chính sách, sổ đăng ký, tiếp nhận: ba sử dụng bị cấm cho CaseCo | [`ngay-09/cam-su-dung.md`](ngay-09/cam-su-dung.md) |
| 0:50–1:10 | Chu trình 3 · Đánh giá tác động và rủi ro mô hình: Ủy ban quyết định hồ sơ DriverFast v2 | [`ngay-09/hoi-dong.md`](ngay-09/hoi-dong.md) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 9 · Tiếp nhận và sổ đăng ký** cho bốn đề xuất (sáu bước, bảng dưới) | [`ngay-09/tiep-nhan.csv`](ngay-09/tiep-nhan.csv), [`ngay-09/danh-gia-tac-dong.md`](ngay-09/danh-gia-tac-dong.md) |
| 2:10–2:45 | **Capstone**: sổ đăng ký AI, chính sách AI bản phác thảo; mục Ngày 9 của Charter | [`capstone/khung-ai/so-dang-ky-ai.csv`](capstone/khung-ai/so-dang-ky-ai.csv), [`capstone/khung-ai/chinh-sach-ai.md`](capstone/khung-ai/chinh-sach-ai.md), [`capstone/van-hanh/charter-v0.md`](capstone/van-hanh/charter-v0.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại, phiếu ra lớp | Phiếu giấy |

**Sau buổi, trước Ngày 10 (nhóm, ~90 phút, cộng thêm):** Lab 9+ governance-as-code biến quy tắc phân cấp thành cổng kiểm tự động cho `tiep-nhan.csv`. Làm theo [`gac/README.md`](gac/README.md); nếu chưa quen dòng lệnh, đọc [handout 24](docs/handouts/24-huong-dan-gac-cho-nguoi-khong-lap-trinh.md).

**Sau buổi, cộng thêm (nhóm, ~115 phút):** Lab 9++ kiểm toán bộ máy quản trị AI. Nhóm đóng vai kiểm toán nội bộ cuối năm 2026: dò AI bóng tối, đo độ đồng thuận khi phân cấp, mô phỏng hàng chờ Ủy ban, tìm dấu hiệu "đóng dấu", đối chiếu sổ với production, bắt lỗi một báo cáo thường niên đẹp quá mức, và thử giao việc phân cấp cho LLM bằng phản hồi thật của Claude. Làm theo [`ngay-09/lab-9-cong/README.md`](ngay-09/lab-9-cong/README.md), ghi vào [`tra-loi.md`](ngay-09/lab-9-cong/tra-loi.md).

## Lab 9 · Tiếp nhận và sổ đăng ký (50 phút)

Bốn phiếu trong [`du-lieu/de-xuat-tiep-nhan.md`](du-lieu/de-xuat-tiep-nhan.md), quy tắc trong [`du-lieu/quy-tac-phan-cap.md`](du-lieu/quy-tac-phan-cap.md). Chạy `python3 scripts/kiem_tiep_nhan.py` sau mỗi bước; script ghi `ket-qua/so-dang-ky-lab.md`.

| Giờ | Bước | Cột hay file |
|---|---|---|
| 0–8′ | 1 · Sàng lọc sử dụng bị cấm (CM1–CM5) | `cam` |
| 8–18′ | 2 · Phân cấp theo quy tắc R0–R3c | `cap`, `quy_tac` |
| 18–28′ | 3 · Người phê duyệt, bằng chứng, kết quả tiếp nhận | `nguoi_phe_duyet`, `bang_chung`, `ket_qua` |
| 28–34′ | 4 · Ghi sổ: chủ sở hữu, tháng thẩm định lại | `chu_so_huu`, `tham_dinh_lai` |
| 34–46′ | 5 · Đánh giá tác động cho BonusFit | `ngay-09/danh-gia-tac-dong.md` |
| 46–50′ | 6 · Ghi chép và tự kiểm | `ngay-09/lab-9.md`, `python3 -m labkit` |

Máy **kiểm hình thức và nhất quán**: cấp có quy tắc khớp chưa, cấp có đủ người phê duyệt và bằng chứng tối thiểu chưa, chủ hệ thống có tự duyệt không, đề xuất bị cấm có bị cho qua không. Xếp cấp nào và tác hại nào quan trọng là phán đoán của nhóm; giảng viên chấm như một Ủy ban đọc hồ sơ.

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Tuyến 1 sở hữu rủi ro.** Chủ hệ thống là giám đốc nghiệp vụ dùng kết quả, không phải IT hay nhóm xây mô hình.
> - **Người kiểm định không báo cáo cho người xây**, và không phê duyệt. Ủy ban phê duyệt dựa trên báo cáo của họ.
> - **Không phải hệ thống nào cũng lên Ủy ban.** Cấp quyết định ai duyệt; Ủy ban dành thời gian cho cấp 3.
> - **Trả lại là một quyết định hợp lệ.** Thiếu bằng chứng thì ghi thiếu gì, ai nộp, trước ngày nào.
> - Không sửa `du-lieu/`. Đây không phải tư vấn pháp lý.

## Chấm điểm

- **Lab 9 (nhóm, 100 điểm):** ba chu trình 30 · Sàng lọc cấm 10 · Phân cấp 15 · Phê duyệt và bằng chứng 15 · Đánh giá tác động 20 · Ghi chép 10.
- **Lab 9+ governance-as-code (nhóm, cộng thêm, 100 điểm):** policy 50 · test 25 · cổng 15 · gói bằng chứng 10. Hướng dẫn: [`gac/README.md`](gac/README.md).
- **Lab 9++ kiểm toán (nhóm, cộng thêm, 100 điểm):** thẻ vai 5 · AI bóng tối 15 · đồng thuận 15 · hàng chờ 15 · thách thức 15 · sổ và production 10 · governance theatre 15 · LLM phân cấp 10. Hướng dẫn: [`ngay-09/lab-9-cong/README.md`](ngay-09/lab-9-cong/README.md).
- **Capstone (nhóm):** sổ đăng ký AI, chính sách AI và mục Ngày 9 của Charter; đánh giá tác động cho hệ thống rủi ro cao nhất nộp ở Checkpoint 2 (Ngày 10).
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 23](docs/handouts/23-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY09-TenNhom-AIOperatingModel`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit              # mốc cuối Lab 9
python3 -m labkit --capstone   # thêm sổ đăng ký, chính sách AI và mục Ngày 9 của Charter
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 9 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 9, phiếu ra lớp và bài về nhà
du-lieu/             sơ đồ tổ chức, vai, quy tắc phân cấp, 4 phiếu tiếp nhận, hồ sơ DriverFast v2, hai bản tóm tắt
ngay-09/             ba-tuyen.csv, cam-su-dung.md, hoi-dong.md, tiep-nhan.csv, danh-gia-tac-dong.md, lab-9.md
capstone/            khung-ai/so-dang-ky-ai.csv, chinh-sach-ai.md, danh-gia-tac-dong.md · van-hanh/charter-v0.md (mục Ngày 9)
scripts/             kiem_ba_tuyen.py · kiem_cam.py · kiem_hoi_dong.py · kiem_tiep_nhan.py · kiem_danh_gia.py · kiem_so_dang_ky.py
labkit/              python3 -m labkit [--capstone]
ket-qua/             sổ đăng ký của Lab 9 do script ghi ra
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `tuyen phải là …` | gõ sai mã | chép đúng: `TUYEN_1`, `TUYEN_2`, `TUYEN_3`, `QUAN_TRI` |
| `bao_cao_cho … không có` | gõ chức danh thay vì mã | dùng cột `ma` của `du-lieu/to-chuc.csv`, ví dụ `CRO` |
| `CAP_3 cần ít nhất một quy tắc R3…` | cấp và quy tắc không khớp | ghi mọi quy tắc khớp, cách nhau bằng `;`, ví dụ `R3b;R2a` |
| `chủ hệ thống không tự phê duyệt` | cấp 2, 3 chỉ có `CHU_HT` | thêm người phê duyệt đúng cấp: `RR_AI` hay `UB_AI` |
| `thiếu bằng chứng tối thiểu` | cấp cao mà ít bằng chứng | xem bảng bước 3 trong `quy-tac-phan-cap.md` |
| `tham_dinh_lai phải là …` | sai dạng | `2028-03`, `KHI_DOI_MUC_DICH` (cấp 1) hoặc `KHONG` (bị cấm) |

</details>

## Ghi công

IIA, Three Lines Model (2020). Federal Reserve SR 11-7 (2011) và SR 26-2 (2026). Thông tư 83/2025/TT-NHNN. ISO/IEC 42001:2023; ISO/IEC 42005:2025. Quy định (EU) 2024/1689 Điều 27, sửa bởi Quy định (EU) 2026/1744. Luật Trí tuệ nhân tạo 134/2025/QH15. Treasury Board of Canada Secretariat, Algorithmic Impact Assessment. Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day09**. Form không yêu cầu email, họ tên hoặc MSSV.
