import unicodedata

def pt_cau(text):
    text = text.lower().strip()
    text = text.replace("c++", "cpp")
    text = text.replace("đ", "d")
    text = unicodedata.normalize("NFD", text)

    ky_tu = ",.;:()[]!@#$%^&*_+-=|}{?\"'«»/<>~`"
    ket_qua = ""
    for i in text:
        if unicodedata.category(i) != "Mn":
            ket_qua += i

    for x in ky_tu:
        if x in ket_qua:
            ket_qua = ket_qua.replace(x, " ")

    return " ".join(ket_qua.split())
