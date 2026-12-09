# Test của nhóm cho cổng tiếp nhận. Chạy: opa test gac/policy -v
# Máy chấm chạy các test này với vài bản cổng cố ý cài lỗi: test tốt phải bắt được lỗi.
# Hai test dưới là mẫu; nhóm viết thêm ít nhất một test cho mỗi mã vi phạm.
package caseco.cong_test

import data.caseco.cong

# Dựng hồ sơ tối giản từ một map thuộc tính.
ho_so(tt) := {"metadata": {"properties": [{"name": concat("", ["caseco:", k]), "value": v} | some k, v in tt]}, "components": []}

cap1_hop_le := {
	"cap": "CAP_1", "quy_tac": "R1", "nguoi_phe_duyet": "CHU_HT",
	"bang_chung": "EV-HS;EV-TDG", "ket_qua": "TIEP_NHAN",
	"chu_so_huu": "Giám đốc Hạ tầng sạc", "du_lieu_ca_nhan": "KHONG",
	"ben_thu_ba": "KHONG", "tuong_tac": "KHONG",
}

test_cap1_hop_le_khong_vi_pham if {
	count(cong.deny) == 0 with input as ho_so(cap1_hop_le)
}

test_cam_ma_van_tiep_nhan_bi_chan if {
	tt := object.union(cap1_hop_le, {"cam": "CM1"})
	some v in cong.deny with input as ho_so(tt)
	v.ma == "CAM_DUOC_QUA"
}
