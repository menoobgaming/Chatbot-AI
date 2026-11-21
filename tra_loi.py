from nhan_dien import nhan_dien 
from nhan_dien_pd import nhan_dien_pd
import json 
import random 

with open("data/luat.json", "r") as f:
    LUAT = json.load(f)
    
def tra_loi(cau_hoi):
    y_dinh, mau = nhan_dien(cau_hoi)
    
    if y_dinh is None :
        return "Minh Chưa hiểu ý của bạn"
    
    trang_thai = nhan_dien_pd(mau, cau_hoi)
    phan_hoi = LUAT[y_dinh]
    
    if trang_thai == "phu_dinh_kep":
        danh_sach = phan_hoi.get("tra_loi_phu_dinh_kep")
        
    elif trang_thai == "phu_dinh":
        danh_sach = phan_hoi.get("tra_loi_phu_dinh")
        
    elif trang_thai == "khong_phu_dinh":
        danh_sach = phan_hoi["tra_loi"]
    
    else:
        return "Mình nhận ra vài từ quen thuộc nhưng chưa hiểu rõ câu này."
      
    if not danh_sach:
        return "Mình nhận ra ý phủ định, nhưng chưa có câu trả lời phù hợp."
    
    result = random.choice(danh_sach)
    return result.format(ten = "bạn")
