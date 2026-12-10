import os

def lich_su(ngay, bot, user):
    thu_muc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data") #để ghi lịch sử đúng chỗ dù chạy từ thư mục khác.
    	#__file__	Đường dẫn của file Python hiện tại, tức lich_su.py.
    	#os.path.abspath(__file__)	Lấy đường dẫn tuyệt đối của file, ví dụ D:\DuAn\chatbot\lich_su.py.
    	#os.path.dirname(...)	Lấy thư mục chứa file, còn lại D:\DuAn\chatbot.
        #os.path.join(..., "data")	Nối thêm data, tạo thành D:\DuAn\chatbot\data. join() tự dùng dấu phân cách phù hợp với hệ điều hành.
        
    os.makedirs(thu_muc, exist_ok=True) #os.makedirs(..., exist_ok=True) tạo thư mục khi cần và dùng lại thư mục nếu đã có.
    duong_dan = os.path.join(thu_muc, "lich_su.txt")
    
    che_do = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    ma_file = os.open(duong_dan, che_do)
    
    with os.fdopen(ma_file, "a", encoding="utf-8") as f: #UTF-8 để lưu tiếng Việt có dấu
        f.write(f"{ngay} - Bot: {bot} - User: {user}\n")
