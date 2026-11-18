import unicodedata
from luat import LUAT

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
            ket_qua = ket_qua.replace(x, "")
    text = " ".join(text.split())
    return ket_qua

def nhan_dien(cau_hoi):
    a = pt_cau(cau_hoi)
    tu_hoi = set(a.split())
    
    y_dinh_tot = None 
    mau_tot = None
    diem_cao_nhat = 0
    
    for key,value in LUAT.items():
        for mau in value["mau"]:
            tu_mau = pt_cau(mau).split()
            diem = 0
            for tu in tu_mau:
                if tu in tu_hoi:
                    diem += 1
                    
            ty_le = diem /len(tu_mau)
                
            if ty_le >= 0.6 and diem > diem_cao_nhat:
                diem_cao_nhat = diem 
                y_dinh_tot = key 
                mau_tot = mau

    return y_dinh_tot, mau_tot

def tra_loi(cau_hoi):
    y_dinh, mau = nhan_dien(cau_hoi)
    if y_dinh is None and mau is None :
        return "Minh Chưa hiểu ý của bạn"
    phan_hoi = LUAT[y_dinh]["tra_loi"]
    return phan_hoi 


def main():
    print("ChatBot Ai")
    while True:
        user = input("User: ")
        if pt_cau(user) in ["exit", "thoat",  "quit"]:
            print("Tạm Biệt, Hẹn Gặp Lại")
            break
        
        result  = tra_loi(user)
        print('ChatBot: ', result)
        
if __name__ == "__main__":
    main()

