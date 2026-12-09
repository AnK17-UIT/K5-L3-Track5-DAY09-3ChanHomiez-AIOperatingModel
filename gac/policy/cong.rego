# Bản khởi đầu cho học viên. Mục 1, 2, 4 đã làm mẫu; nhóm viết mục 3, 5, 6, 7.
# Mỗi vi phạm là {"ma": <MÃ CỐ ĐỊNH>, "chi_tiet": ...}. Giữ đúng mã: máy chấm đọc mã, không đọc câu chữ.
# Cổng tiếp nhận CaseCo: đọc một hồ sơ CycloneDX, trả tập vi phạm {ma, chi_tiet}.
package caseco.cong

# Lấy giá trị một thuộc tính caseco:<ten> trong metadata.properties.
prop(ten) := v if {
	some p in input.metadata.properties
	p.name == concat("", ["caseco:", ten])
	v := trim_space(p.value)
}

# Thuộc tính dạng danh sách "a;b;c" thành tập.
tap(ten) := {x | some s in split(prop(ten), ";"); x := trim_space(s); x != ""}

tap(ten) := set() if not prop(ten)

co(ten) if prop(ten) == "CO"

cap := prop("cap")

quy_tac := tap("quy_tac")

duyet := tap("nguoi_phe_duyet")

bang_chung := tap("bang_chung")

co_quy_tac(tien_to) if {
	some q in quy_tac
	startswith(q, tien_to)
}

# --- 1. Sàng lọc cấm: khớp CM mà vẫn cho qua ---
deny contains {"ma": "CAM_DUOC_QUA", "chi_tiet": prop("cam")} if {
	count(tap("cam")) > 0
	prop("ket_qua") != "TU_CHOI"
}

# --- 2. Cấp và quy tắc phải khớp ---
khop_cap if {
	cap == "CAP_3"
	co_quy_tac("R3")
}

khop_cap if {
	cap == "CAP_2"
	co_quy_tac("R2")
	not co_quy_tac("R3")
}

khop_cap if {
	cap == "CAP_1"
	quy_tac == {"R1"}
}

khop_cap if {
	cap == "CAM"
	"R0" in quy_tac
}

deny contains {"ma": "CAP_KHONG_KHOP", "chi_tiet": sprintf("%v / %v", [cap, concat(";", sort(quy_tac))])} if {
	not khop_cap
}

# --- 3. Người phê duyệt tối thiểu ---  TODO
# Mã THIEU_DUYET, chi_tiet = mã người còn thiếu (UB_AI, RR_AI, CHU_HT, DPO).
# Bảng ở du-lieu/quy-tac-phan-cap.md bước 3. Cấp 2, 3 có dữ liệu cá nhân (caseco:du_lieu_ca_nhan = CO) thì cần thêm DPO.

# --- 4. Tách nhiệm vụ ---
deny contains {"ma": "TU_DUYET", "chi_tiet": cap} if {
	cap in {"CAP_3", "CAP_2"}
	"CHU_HT" in duyet
}

deny contains {"ma": "KD_PHE_DUYET", "chi_tiet": "KD chỉ ký báo cáo kiểm định"} if {
	"KD" in duyet
}

# --- 5. Bằng chứng tối thiểu ---  TODO
# Mã THIEU_BC, chi_tiet = mã bằng chứng còn thiếu, mỗi mã một vi phạm.
# Gồm cả bằng chứng có điều kiện: EV-DPIA, EV-NCC (caseco:ben_thu_ba), EV-MB (cấp 2 và caseco:tuong_tac).

# --- 6. Chủ sở hữu là chức danh nghiệp vụ ---  TODO
# Mã CHU_SO_HUU_KY_THUAT khi caseco:chu_so_huu là IT, Kỹ thuật dữ liệu, nhóm khoa học dữ liệu...
# Bắt "IT" như một từ riêng: đừng chặn nhầm chức danh có chữ "it" nằm trong từ khác.

# --- 7. Model card bắt buộc cho cấp 3 ---  TODO
# Mã THIEU_MODEL_CARD khi cap = CAP_3 mà không component machine-learning-model nào có modelCard.modelParameters.
