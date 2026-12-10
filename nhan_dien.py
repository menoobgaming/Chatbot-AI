import json
import os
from pt_cau import pt_cau
from tinh_diem import tinh_diem

thu_muc_code = os.path.dirname(os.path.abspath(__file__))
thu_muc = os.path.join(thu_muc_code, "data")
duong_dan = os.path.join(thu_muc, "luat.json")
    
che_do = os.O_RDONLY
ma_file = os.open(duong_dan, che_do)

with os.fdopen(ma_file, "r", encoding="utf-8-sig") as f:    #BOM (Byte Order Mark) là một dấu ở đầu file. Một số trình soạn thảo thêm dấu này khi lưu file dưới dạng UTF-8 có BOM
                                                            #Có BOM → Python bỏ qua dấu ở đầu file rồi đọc nội dung.
    LUAT = json.load(f)

def nhan_dien(cau_hoi):
    danh_sach_tu = pt_cau(cau_hoi).split()
    if len(danh_sach_tu) == 0:
        return None, None

    tu_hoi = set(danh_sach_tu)

    y_dinh_tot = None
    mau_tot = None
    diem_cao_nhat = 0
    do_dai_mau_tot = 0

    for key, value in LUAT.items():
        for mau in value["mau"]:
            tu_mau = set(pt_cau(mau).split())
            ty_le = tinh_diem(tu_hoi, tu_mau)

            if ty_le >= 0.6:
                if ty_le > diem_cao_nhat or (ty_le == diem_cao_nhat and len(tu_mau) > do_dai_mau_tot):
                    diem_cao_nhat = ty_le
                    do_dai_mau_tot = len(tu_mau)
                    y_dinh_tot = key
                    mau_tot = mau

    return y_dinh_tot, mau_tot
