from pt_cau import pt_cau
from tinh_diem import tinh_diem
import json

with open("data/luat.json", "r") as f:
    LUAT = json.load(f)

list = ["tính cho tôi","tổng công bao nhiêu", "tính trung bình", "tính diện tích hình tròn", "tính diện tích hình chữ nhật","bằng mấy", "mấy" ]

def nhan_dien(cau_hoi):
    tu_hoi = set(pt_cau(cau_hoi).split())
        
    y_dinh_tot = None
    mau_tot = None
    diem_cao_nhat = 0

    for key, value in LUAT.items():
        for mau in value["mau"]:
            tu_mau = set(pt_cau(mau).split())
            ty_le = tinh_diem(tu_hoi, tu_mau)

            if ty_le >= 0.5 and ty_le > diem_cao_nhat:
                diem_cao_nhat = ty_le
                y_dinh_tot = key
                mau_tot = mau
            
    return y_dinh_tot, mau_tot