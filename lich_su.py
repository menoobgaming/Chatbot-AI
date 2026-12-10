import os

def lich_su(ngay, bot, user):
    thu_muc = "data"
    os.makedirs(thu_muc, exist_ok=True) #os.makedirs(..., exist_ok=True) tạo thư mục khi cần và dùng lại thư mục nếu đã có.
    duong_dan = os.path.join(thu_muc, "lich_su.txt")
    
    che_do = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    ma_file = os.open(duong_dan, che_do)
    
    with os.fdopen(ma_file, "a", encoding="utf-8") as f: #UTF-8 để lưu tiếng Việt có dấu
        f.write(f"{ngay} - Bot: {bot} - User: {user}\n")
