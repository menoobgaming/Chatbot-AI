def lich_su(ngay, bot, user):
    with open("data/lich_su.txt", "a")as f:
        f.write(f"{ngay} - Bot: {bot} - User: {user}\n")
