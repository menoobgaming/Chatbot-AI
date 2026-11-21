from pt_cau import pt_cau
from tra_loi import tra_loi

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

