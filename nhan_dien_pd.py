from pt_cau import pt_cau 

def nhan_dien_pd(mau_cau, tu_cau):
    tu_hoi = pt_cau(tu_cau).split()
    tu_mau = pt_cau(mau_cau).split()
    
    for vi_tri in range(len(tu_hoi)- len(tu_mau) + 1):
        hien_tai = tu_hoi[vi_tri: vi_tri + len(tu_mau)]
        if hien_tai != tu_mau:
            continue
        tu_truoc_mau = tu_hoi[:vi_tri]
        
        countpdk = 0
        for i in range(0, len(tu_truoc_mau)):
            if tu_truoc_mau[i] in ["khong", "phai", "la", "khong"]:
                countpdk += 1
                if countpdk == 3 or countpdk == 4: 
                    return "phu_dinh_kep"
                
        countpd = 0
        for i in range(0, len(tu_truoc_mau)):
            if tu_truoc_mau[i] in ["khong", "phai"]:
                countpd += 1
                if countpd == 1 or countpd == 2:
                    return "phu_dinh"
                else:
                    return "khong_phu_dinh"
                
    else: 
        return "khong_phu_dinh"
    