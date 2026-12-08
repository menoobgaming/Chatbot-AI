def tinh_diem(tu_hoi, tu_mau):
    if len(tu_hoi) == 0 or len(tu_mau) == 0:
        return 0

    tu_trung = tu_hoi & tu_mau
    diem_co_ban = 2 * len(tu_trung) / (len(tu_hoi) + len(tu_mau))

    return diem_co_ban
