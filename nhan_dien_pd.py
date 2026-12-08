from pt_cau import pt_cau

def nhan_dien_pd(mau_cau, tu_cau):
    tu_hoi = pt_cau(tu_cau).split()
    tu_mau = pt_cau(mau_cau).split()

    if len(tu_mau) == 0:
        return "khong_ro"

    for vi_tri in range(len(tu_hoi) - len(tu_mau) + 1):
        hien_tai = tu_hoi[vi_tri : vi_tri + len(tu_mau)]

        if hien_tai != tu_mau:
            continue

        tu_truoc_mau = tu_hoi[:vi_tri]
        tu_sau_mau = tu_hoi[vi_tri + len(tu_mau) :]

        if tu_truoc_mau[-3:] == ["khong", "phai", "khong"]:
            return "phu_dinh_kep"
        if tu_truoc_mau[-2:] == ["khong", "phai"]:
            return "phu_dinh"
        if tu_truoc_mau[-2:] == ["phai", "khong"]:
            return "cau_hoi"
        if tu_truoc_mau[-1:] == ["khong"]:
            return "phu_dinh"
        if tu_sau_mau[:2] == ["phai", "khong"]:
            return "cau_hoi"

        return "khong_phu_dinh"

    return "khong_ro"
