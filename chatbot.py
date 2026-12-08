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
        print("Python Bot: Xin chào! Gõ «menu» để xem danh sách câu mẫu hoặc «tạm biệt» để thoát.")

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
    main()
