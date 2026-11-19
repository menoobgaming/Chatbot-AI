import unicodedata
import random
import json 

with open("luat.json", "r") as f:
    LUAT = json.load(f)

def pt_cau(text):
    text = text.lower().strip()
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    ky_tu = ",.;[]!@#$%^&*()_+=-|}{?"
    ket_qua = ""
    for i in text: 
        if unicodedata.category(i) != "Mn":
            ket_qua += i
            
    for x in ky_tu:
        if x in ket_qua:
            ket_qua = ket_qua.replace(x, " ")
            
    return ket_qua

def nhan_dien_pd(mau_cau, tu_cau):
    tu_hoi = pt_cau(tu_cau).split()
    tu_mau = pt_cau(mau_cau).split()
    
    for vi_tri in range(len(tu_hoi)- len(tu_mau) + 1):
        hien_tai = tu_hoi[vi_tri: vi_tri + len(tu_mau)]
        
        if hien_tai != tu_mau:
            continue
        
        tu_truoc_mau = tu_hoi[:vi_tri]
        
        if tu_truoc_mau[-3:] == ["khong", "phai", "khong"]:
            return "phu_dinh_kep" 
        if tu_truoc_mau[-2:] == ["khong", "phai"]:
            return "phu_dinh"
        if tu_truoc_mau[-2:] ==["phai", "khong"]:
            return "cau_hoi"
        if tu_truoc_mau[-1:] == ["khong"]:
            return "phu_dinh"
        else: 
            return "khong_phu_dinh"
    
    return "khong_ro"

def tinh_diem(tu_hoi, tu_mau):
    if len(tu_hoi) == 0 or len(tu_mau) == 0:
        return 0

    tu_trung = tu_hoi & tu_mau 
    return 2 * len(tu_trung) / (len(tu_hoi) + len(tu_mau))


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

def main():
    print("ChatBot Ai")
    while True:
        user = input("User: ")
        if pt_cau(user) in ["exit", "thoat",  "quit"]:
            print("Tạm Biệt, Hẹn Gặp Lại")
            break
        
        result  = tra_loi(user)
        print('ChatBot:',result)
        
if __name__ == "__main__":
    main()

