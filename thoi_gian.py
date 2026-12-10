from datetime import *

ten_thu = (
    "Thứ Hai",
    "Thứ Ba",
    "Thứ Tư",
    "Thứ Năm",
    "Thứ Sáu",
    "Thứ Bảy",
    "Chủ Nhật",
)

def ngay_hom_nay():
    hom_nay = date.today()
    return f"Hôm nay là ngày {hom_nay.day} tháng {hom_nay.month} năm {hom_nay.year}."

def ngay_hom_qua():
    hom_qua = date.today() - timedelta(days=1)
    return f"Hôm qua là ngày {hom_qua.day} tháng {hom_qua.month} năm {hom_qua.year}."

def ngay_mai():
    mai = date.today() + timedelta(days=1)
    return f"Ngày mai là ngày {mai.day} tháng {mai.month} năm {mai.year}."

def thu_hom_nay():
    thu = date.today().weekday()
    return f"Hôm nay là {ten_thu[thu]}."

def thu_hom_qua():
    thu_qua = date.today() - timedelta(days=1)
    return f"Hôm qua là {ten_thu[thu_qua.weekday()]}."

def thu_mai():
    ngay_mai_thu = date.today() + timedelta(days=1)
    return f"Ngày mai là {ten_thu[ngay_mai_thu.weekday()]}."

def thoi_gian():
    hien_tai = datetime.now()
    return f"Bây giờ là {hien_tai.hour} giờ {hien_tai.minute} phút {hien_tai.second} giây."

print(thu_hom_nay())