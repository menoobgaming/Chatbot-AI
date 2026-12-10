import sys
from datetime import datetime
from lich_su import lich_su
from nhan_dien import nhan_dien
from nhan_dien_pd import nhan_dien_pd
from tra_loi import tra_loi

def main():
    try:
        print("=" * 35)
        print(f" {'=' * 10} PYTHON BOT {'=' * 10}")
        print("=" * 35)
        print("Python Bot: Xin chào! Gõ <<Bạn hỗ trợ gì?>> để xem chatbot hỗ trợ gì.")

        while True:
            user = input("Bạn: ")
            if not user.strip():
                continue

            ngay = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            y_dinh, mau = nhan_dien(user)
            result = tra_loi(user, y_dinh, mau)

            lich_su(ngay, result, user)
            print("Python Bot:", result)

            if y_dinh == "tam_biet":
                trang_thai = nhan_dien_pd(mau, user)
                if trang_thai != "phu_dinh":
                    break

    except (KeyboardInterrupt, EOFError):
        print("\nPython Bot: Tạm biệt bạn! Hẹn gặp lại nhé.")

    except Exception as err:
        print(f"Python Bot: Đã xảy ra lỗi: {err}")


if __name__ == "__main__":
    for luong in (sys.stdin, sys.stdout):   #sys.stdin	Luồng đầu vào mà input() dùng để đọc câu bạn nhập.
                                            #sys.stdout	Luồng đầu ra mà print() dùng để hiển thị câu trả lời.
        if hasattr(luong, "reconfigure"): #hasattr() là hàm có sẵn trong Python để kiểm tra một đối tượng có thuộc tính hoặc phương thức mang tên nào đó hay không
            luong.reconfigure(encoding="utf-8") 
            #reconfigure() đổi bảng mã của luồng hiện tại sang UTF-8. Ở lượt đầu, 
            #Python dùng UTF-8 để đọc câu như Xin chào. Ở lượt sau, Python dùng UTF-8 để in câu trả lời có dấu.
    main()
