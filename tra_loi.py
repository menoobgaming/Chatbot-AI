import random
from nhan_dien import LUAT, nhan_dien
from nhan_dien_pd import nhan_dien_pd
from thoi_gian import *

CAU_KHONG_HIEU = "Mình chưa hiểu ý của bạn. Bạn có thể gõ «menu» để xem mình hỗ trợ gì nhé."

HAM_THOI_GIAN = {
    "ngay_hom_nay": ngay_hom_nay,
    "ngay_hom_qua": ngay_hom_qua,
    "ngay_mai": ngay_mai,
    "thu_hom_nay": thu_hom_nay,
    "thu_hom_qua": thu_hom_qua,
    "thu_mai": thu_mai,
    "thoi_gian": thoi_gian,
}

def tra_loi(cau_hoi, y_dinh=None, mau=None):
    
    if y_dinh is None:
        y_dinh, mau = nhan_dien(cau_hoi)

    if y_dinh is None:
        return CAU_KHONG_HIEU

    trang_thai = nhan_dien_pd(mau, cau_hoi)
    phan_hoi = LUAT[y_dinh]

    if y_dinh in HAM_THOI_GIAN:
        if trang_thai == "phu_dinh":
            danh_sach = phan_hoi.get("tra_loi_phu_dinh")
            if danh_sach:
                return random.choice(danh_sach)

        if trang_thai == "phu_dinh_kep":
            danh_sach = phan_hoi.get("tra_loi_phu_dinh_kep")
            if danh_sach:
                return f"{random.choice(danh_sach)}"
            
        ket_qua = HAM_THOI_GIAN[y_dinh]()
        return ket_qua

    if trang_thai == "phu_dinh_kep":
        danh_sach = phan_hoi.get("tra_loi_phu_dinh_kep")
    elif trang_thai == "phu_dinh":
        danh_sach = phan_hoi.get("tra_loi_phu_dinh")
    elif trang_thai == "cau_hoi":
        danh_sach = phan_hoi.get("cau_hoi")
    else:
        danh_sach = phan_hoi.get("tra_loi")

    if not danh_sach:
        danh_sach = phan_hoi.get("tra_loi")

    if not danh_sach:
        return CAU_KHONG_HIEU

    return random.choice(danh_sach)
