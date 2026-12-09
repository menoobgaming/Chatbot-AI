def tinh_diem(tu_hoi, tu_mau):
    if len(tu_hoi) == 0 or len(tu_mau) == 0:
        return 0
    
    count = 0 
    for i in tu_hoi:
        if i == "khong" or "phai":
            count += 1
    
    tu_trung = tu_hoi & tu_mau
    diem = (2 * len(tu_trung) + 0.75 * count )/ ((len(tu_hoi) + len(tu_mau)))

    return diem

