# Chatbot Python theo luật

Chatbot chạy trong terminal. Bot so sánh câu bạn nhập với các câu mẫu trong `data/luat.json`, chọn ý định phù hợp, rồi lấy câu trả lời có sẵn hoặc tính ngày giờ từ đồng hồ của máy. Bản này có **38 ý định và 292 câu mẫu**. Toàn bộ chương trình dùng thư viện chuẩn của Python, bao gồm `json`, `os`, `unicodedata`, `random` và `datetime`.

## 1. Cách chạy trong VS Code

1. Cài Python 3 nếu máy chưa có. Bản này đã được chạy thử với Python 3.12.
2. Giải nén `chatbot-da-sua-tuong-thich.zip`. Khi chuyển dự án sang máy khác, hãy chép cả thư mục `chatbot` để giữ đủ các file Python và thư mục `data`. Trong VS Code, chọn **File → Open Folder** và mở thư mục chứa trực tiếp `chatbot.py` và `data/luat.json`.
3. Chọn **Terminal → New Terminal**. Nếu terminal đang ở thư mục cha, gõ `cd chatbot` để vào thư mục dự án.
4. Chạy lệnh phù hợp với máy của bạn.

| Hệ điều hành | Kiểm tra Python | Chạy chatbot |
| --- | --- | --- |
| Windows | `py --version` | `py chatbot.py` |
| macOS hoặc Linux | `python3 --version` | `python3 chatbot.py` |

Nếu `python --version` trên máy hiển thị Python 3, bạn cũng có thể chạy `python chatbot.py`. Bạn có thể chạy ngay sau khi giải nén vì chương trình dùng thư viện có sẵn của Python.

Nếu terminal đang ở thư mục cha, bạn có thể chạy `py .\chatbot\chatbot.py` trên Windows hoặc `python3 ./chatbot/chatbot.py` trên macOS và Linux. Bot tìm thư mục `data` dựa trên vị trí của các file Python trong dự án.

Khi thấy dòng `Bạn:`, nhập một câu rồi nhấn Enter. Hãy thử các câu sau theo thứ tự.

| Câu nhập | Hành vi của bot |
| --- | --- |
| `Bạn hỗ trợ gì?` | Hiển thị nội dung hỗ trợ từ luật `danh_sach_ho_tro`. |
| `Xin chào!` | Chọn một lời chào từ luật `chao`. |
| `Không xin chào` | Chọn câu đáp phủ định của luật `chao`. |
| `Không phải không xin chào` | Chọn câu đáp phủ định kép của luật `chao`. |
| `Hôm nay ngày mấy?` | Trả ngày hiện tại của máy. |
| `Hôm nay thứ mấy?` | Trả tên thứ hiện tại bằng tiếng Việt. |
| `Mấy giờ rồi?` | Trả giờ, phút và giây hiện tại của máy. |
| `C++` | Nhận diện ý định `cpp_co_ban` và lấy câu đáp trong bộ luật. |
| `Không tạm biệt` | Trả lời và tiếp tục cuộc trò chuyện. |
| `Tạm biệt` | In lời chào kết thúc rồi thoát. |

Bạn cũng có thể nhấn **Ctrl+C** để thoát. Gói ZIP đã có `data/lich_su.txt`. Khi bạn chạy bot, các lượt mới được ghi nối tiếp ở cuối file. Câu đáp cụ thể có thể thay đổi vì bot dùng `random.choice()`.

## 2. Các file trong dự án

Bản này có 8 file Python và 2 file dữ liệu được liệt kê dưới đây.

| File | Vai trò |
| --- | --- |
| `chatbot.py` | Điểm chạy chính. Nhận câu nhập, gọi các hàm xử lý, ghi lịch sử và in câu trả lời. |
| `pt_cau.py` | Chuẩn hóa câu tiếng Việt và dấu câu. |
| `tinh_diem.py` | Tính điểm giữa tập từ của câu nhập và tập từ của một câu mẫu. |
| `nhan_dien.py` | Đọc dữ liệu luật và chọn ý định cùng câu mẫu có điểm cao nhất. |
| `nhan_dien_pd.py` | Tìm câu mẫu theo đúng thứ tự từ và kiểm tra phần đứng trước mẫu. |
| `tra_loi.py` | Chọn câu đáp từ luật hoặc gọi hàm ngày giờ. |
| `thoi_gian.py` | Tạo câu trả lời về ngày, thứ và giờ từ đồng hồ máy. |
| `lich_su.py` | Ghi thêm lượt trò chuyện vào file văn bản. |
| `data/luat.json` | Chứa các ý định, câu mẫu và danh sách câu trả lời. |
| `data/lich_su.txt` | Chứa lịch sử trò chuyện được ghi nối tiếp. |

## 3. Luồng xử lý một câu

```mermaid
flowchart TD
    A[Nhập câu trong terminal] --> B[Chuẩn hóa và chấm điểm mẫu]
    B --> C{"Có mẫu đạt ngưỡng?"}
    C -->|Không| D[Trả câu chưa hiểu]
    C -->|Có| E[Kiểm tra phủ định]
    E --> F{Chọn cách trả lời}
    F -->|Theo luật| G[Chọn câu đáp từ JSON]
    F -->|Theo đồng hồ| H[Gọi hàm ngày giờ]
    D --> I[Ghi lịch sử và in câu đáp]
    G --> I
    H --> I
```

Ví dụ với **`Không xin chào`**. `pt_cau()` đổi câu thành `khong xin chao`. `nhan_dien()` chọn ý định `chao` và mẫu `xin chào`. `nhan_dien_pd()` tìm mẫu `['xin', 'chao']` tại vị trí `1`, rồi thấy `['khong']` ở trước mẫu. `tra_loi()` lấy một câu từ `LUAT["chao"]["phu_dinh"]`. Cuối cùng `main()` ghi câu nhập gốc cùng câu đáp vào lịch sử và in ra terminal.

## 4. Giải thích từng hàm

Phần này giải thích 14 hàm. Các số dòng bám theo những file Python trong ZIP. Nếu bạn thêm hoặc xóa dòng, hãy tìm theo tên hàm hay đoạn mã tương ứng.

### `main()` trong `chatbot.py`

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 1–6 | Nhập `sys` để cấu hình đầu vào và đầu ra, `datetime` để lấy thời điểm, và các hàm lưu lịch sử, nhận diện, kiểm tra phủ định, trả lời. |
| 8–13 | `def main():` định nghĩa hàm chạy bot. `try` bao quanh phần in lời mở đầu và vòng trò chuyện để có thể xử lý ngoại lệ. |
| 15–18 | `while True` lặp liên tục. `input("Bạn: ")` đọc câu nhập. `if not user.strip(): continue` quay lại lượt nhập nếu câu rỗng hoặc toàn khoảng trắng. |
| 20 | `datetime.now().strftime("%d/%m/%Y %H:%M:%S")` tạo chuỗi thời điểm theo thứ tự ngày, tháng, năm, giờ, phút và giây. |
| 21–22 | `y_dinh, mau = nhan_dien(user)` nhận hai giá trị. `tra_loi(user, y_dinh, mau)` dùng chúng để tạo câu đáp và trả về `result`. |
| 24–25 | `lich_su(ngay, result, user)` ghi lượt trò chuyện vào file. Khi hàm ghi xong, `print("Python Bot:", result)` in câu đáp. |
| 27–30 | Nếu ý định là `tam_biet`, bot kiểm tra phủ định lần nữa. `break` thoát vòng lặp khi trạng thái là `khong_phu_dinh` hoặc `phu_dinh_kep`. Phủ định đơn như `Không tạm biệt` cho phép vòng lặp tiếp tục. |
| 32–36 | `KeyboardInterrupt` khi nhấn Ctrl+C và `EOFError` khi đầu vào kết thúc đều in lời tạm biệt. Các ngoại lệ khác phát sinh bên trong `main()` được in dưới dạng thông báo lỗi. |
| 39–44 | Khi bạn chạy trực tiếp `chatbot.py`, `reconfigure()` đặt `sys.stdin` và `sys.stdout` thành UTF-8 nếu luồng hỗ trợ phương thức này. Sau đó `main()` bắt đầu vòng trò chuyện. |

### `pt_cau(text)` trong `pt_cau.py`

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 4 | `text.lower().strip()` chuyển chữ hoa thành chữ thường và bỏ khoảng trắng ở đầu, cuối. |
| 5 | `text.replace("c++", "cpp")` giữ tên C++ dưới dạng `cpp` trước khi hai dấu `+` được xử lý như dấu câu. |
| 6 | `text.replace("\u0111", "d")` đổi `đ` thành `d`. `\u0111` là cách viết mã Unicode của `đ`. |
| 7 | `unicodedata.normalize("NFD", text)` tách các chữ tiếng Việt có dấu thành chữ cái cơ bản và dấu kết hợp. Ví dụ `à` thành `a` và dấu huyền. |
| 9–13 | `ky_tu` liệt kê các dấu câu cần đổi. `\u00ab` và `\u00bb` tương ứng với `«` và `»`. Vòng `for i in text` đi qua từng ký tự và cộng vào `ket_qua` các ký tự có nhóm Unicode khác `Mn`. Các dấu kết hợp tiếng Việt thuộc nhóm `Mn` được bỏ qua. |
| 15–17 | Vòng `for x in ky_tu` thay mỗi dấu có mặt bằng một khoảng trắng để các từ hai bên dấu vẫn tách nhau. |
| 19 | `ket_qua.split()` tách chuỗi thành danh sách từ. `" ".join(...)` ghép lại với đúng một khoảng trắng giữa các từ. |

```python
pt_cau("  Đọc C++! «Ví dụ»  ")  # 'doc cpp vi du'
pt_cau("Xin,chào!")              # 'xin chao'
```

### `tinh_diem(tu_hoi, tu_mau)` trong `tinh_diem.py`

`tu_hoi` và `tu_mau` là hai `set`. Mỗi từ xuất hiện tối đa một lần trong một `set`, và vị trí của từ trong câu không tham gia vào bước chấm điểm.

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 2–3 | Nếu một trong hai tập rỗng, trả ngay `0`. |
| 5–8 | Khởi tạo `count = 0` rồi duyệt từng từ trong `tu_hoi`. Với điều kiện hiện tại `if i == "khong" or "phai":`, chuỗi `"phai"` có giá trị đúng trong `if`. Vì vậy `count` tăng với mọi từ. |
| 10 | `tu_trung = tu_hoi & tu_mau` lấy các từ có mặt trong cả hai tập. |
| 11–13 | Tính điểm bằng công thức dưới đây rồi `return diem`. |

```python
diem = (2 * len(tu_trung) + 0.75 * count) / (len(tu_hoi) + len(tu_mau))
```

Ví dụ, câu `Không xin chào` có 3 từ khác nhau, mẫu `xin chào` có 2 từ, và giao của hai tập có 2 từ. Theo code hiện tại, `count` bằng `3`, nên điểm là `(2 * 2 + 0.75 * 3) / (3 + 2) = 1.25`. Vì điểm có thể vượt `1`, ngưỡng `0.6` là ngưỡng của công thức này. Câu dài có thể lọt qua ngưỡng dù ít từ trùng. Điều kiện Python để kiểm tra riêng hai từ `khong` và `phai` là `if i in ("khong", "phai"):`.

### Tải `LUAT` và chạy `nhan_dien(cau_hoi)` trong `nhan_dien.py`

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 6–8 | `os.path.abspath(__file__)` lấy đường dẫn tuyệt đối của `nhan_dien.py`. `os.path.dirname()` lấy thư mục chứa file. `os.path.join()` ghép thư mục đó với `data` và `luat.json`. |
| 10–14 | `os.open(..., os.O_RDONLY)` mở file để đọc. `os.fdopen(..., "r", encoding="utf-8-sig")` đọc được văn bản UTF-8 kể cả khi có dấu BOM đầu file. `json.load(f)` chuyển JSON thành dictionary `LUAT`. `with` đóng file sau khi đọc. |
| 17–21 | Chuẩn hóa `cau_hoi`, tách từ bằng `.split()` rồi chuyển sang `set`. Nếu câu sau chuẩn hóa rỗng, trả `(None, None)`. |
| 23–26 | Đặt ý định và mẫu tốt nhất là `None`, điểm cao nhất và số từ của mẫu tốt nhất là `0`. |
| 28–31 | `for key, value in LUAT.items()` duyệt từng ý định. Vòng bên trong duyệt `value["mau"]`, chuẩn hóa từng mẫu thành tập từ và gọi `tinh_diem()`. |
| 33–38 | Chỉ xét mẫu đạt `ty_le >= 0.6`. Điểm cao hơn được ưu tiên. Nếu bằng điểm, ưu tiên mẫu có nhiều từ khác nhau hơn. Nếu cả hai tiêu chí bằng nhau, mẫu được duyệt trước tiếp tục được chọn. |
| 40 | Trả `(y_dinh_tot, mau_tot)`. Với `Xin chào!`, kết quả là `("chao", "xin chào")`. Nếu mọi mẫu đều dưới ngưỡng, kết quả là `(None, None)`. |

`LUAT` được nạp lúc import, nên hãy khởi động lại chatbot sau khi sửa `data/luat.json`.

### `nhan_dien_pd(mau_cau, tu_cau)` trong `nhan_dien_pd.py`

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 4–5 | Chuẩn hóa câu nhập và câu mẫu, rồi dùng `.split()` để lấy hai danh sách từ theo đúng thứ tự. |
| 7–10 | `range(len(tu_hoi) - len(tu_mau) + 1)` cho các vị trí bắt đầu có thể chứa đủ từ của mẫu. `tu_hoi[vi_tri: vi_tri + len(tu_mau)]` cắt đoạn từ tại vị trí đó. Nếu đoạn hiện tại khác mẫu, `continue` sang vị trí tiếp theo. |
| 11 | `tu_hoi[:vi_tri]` lấy toàn bộ phần đứng trước mẫu. Ví dụ với `vi_tri = 3`, Python lấy phần tử ở vị trí `0`, `1` và `2`. |
| 13–18 | `countpdk` đếm các lần gặp từ `khong`, `phai` hoặc `la` trước mẫu, rồi trả `phu_dinh_kep` ngay khi đếm đến `3`. Các từ có thể nằm rải rác trong phần này. Mục `"khong"` lặp trong danh sách kiểm tra chỉ cho cùng một kết quả `in`. |
| 20–27 | Nếu chưa trả phủ định kép, vòng tiếp theo tìm `khong` hoặc `phai` trước mẫu. Khi `countpd` tăng lên `1`, hàm trả ngay `phu_dinh`. |
| 29–30 | `else` thuộc vòng `for vi_tri` ở dòng 7. Khi quét hết các vị trí mà chưa `return`, hàm trả `khong_phu_dinh`. |

Giả sử câu mẫu là `xin chào`.

| Câu nhập | Phần trước mẫu | Kết quả |
| --- | --- | --- |
| `Xin chào` | `[]` | `khong_phu_dinh` |
| `Không xin chào` | `["khong"]` | `phu_dinh` |
| `Không phải không xin chào` | `["khong", "phai", "khong"]` | `phu_dinh_kep` |
| `Không xin vui lòng chào` | Mẫu `xin chao` không xuất hiện liền nhau | `khong_phu_dinh` |

Bước nhận diện ý định có thể chọn `xin chào` cho câu `Chào xin` vì hai câu có cùng tập từ. Bước phủ định lại cần tìm đoạn liên tiếp theo thứ tự `xin`, `chao`, nên với `Chào xin`, hàm phủ định trả `khong_phu_dinh`.

### `tra_loi(cau_hoi, y_dinh=None, mau=None)` trong `tra_loi.py`

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 6 | `CAU_KHONG_HIEU` chứa câu đáp mặc định và gợi ý xem chức năng. |
| 8–16 | `HAM_THOI_GIAN` ghép 7 tên ý định với 7 hàm xử lý ngày giờ tương ứng. |
| 18–24 | `None` là giá trị mặc định của `y_dinh` và `mau`. Khi `y_dinh` là `None`, hàm tự gọi `nhan_dien(cau_hoi)`. Nếu vẫn không nhận ra ý định, trả câu mặc định. Vì `main()` cũng nhận diện trước, lượt chưa xác định được ý định sẽ được thử nhận diện hai lần. |
| 26–27 | `nhan_dien_pd(mau, cau_hoi)` cho trạng thái phủ định. `LUAT[y_dinh]` lấy dictionary quy định cách đáp cho ý định đó. |
| 29–41 | Với ý định ngày giờ, bot ưu tiên câu trong `phu_dinh` hoặc `phu_dinh_kep` nếu đúng trạng thái và danh sách có dữ liệu. Nếu chưa trả câu nào, bot gọi hàm ngày giờ. |
| 43–48 | Với các ý định còn lại, chọn danh sách `phu_dinh_kep`, `phu_dinh` hoặc `tra_loi` theo trạng thái. `phan_hoi.get(...)` trả `None` nếu trường bị thiếu. |
| 50–53 | Danh sách thiếu hoặc rỗng dẫn đến câu mặc định. Nếu danh sách có dữ liệu, `random.choice(danh_sach)` chọn một câu để trả về. |

#### Dòng `ket_qua = HAM_THOI_GIAN[y_dinh]()` hoạt động thế nào?

Dictionary lưu chính hàm, ví dụ `"ngay_hom_nay": ngay_hom_nay`. Cặp ngoặc vuông lấy hàm theo tên ý định. Cặp ngoặc tròn gọi hàm vừa lấy. Có thể đọc dòng đó thành hai bước.

```python
ham = HAM_THOI_GIAN[y_dinh]  # Lay ham tu dictionary
ket_qua = ham()              # Goi ham va nhan chuoi tra ve
```

Với `y_dinh = "ngay_hom_nay"`, `ham()` chạy `ngay_hom_nay()` và trả chuỗi dạng `Hôm nay là ngày … tháng … năm …`. Với câu `Không phải không hôm nay ngày mấy`, nhánh phủ định kép hiện lấy một câu xác nhận từ JSON và `return` ngay tại dòng 38. Vì vậy lượt này có thể chỉ nhận câu xác nhận, còn dòng 40 tính ngày chưa được chạy.

### Các hàm trong `thoi_gian.py`

`date.today()` lấy ngày theo máy đang chạy bot. `timedelta(days=1)` biểu diễn một ngày để cộng hoặc trừ. `weekday()` trả về số từ `0` cho thứ Hai đến `6` cho Chủ Nhật. Tuple `ten_thu` ở dòng 3–11 dùng số đó làm vị trí để lấy tên thứ tiếng Việt trên mọi thiết lập ngôn ngữ.

| Hàm và dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| `ngay_hom_nay()` · 13–15 | Lấy `date.today()`. Chèn `.day`, `.month` và `.year` vào câu trả lời bằng f-string. |
| `ngay_hom_qua()` · 17–19 | Trừ `timedelta(days=1)` khỏi hôm nay rồi định dạng ngày, tháng và năm của hôm qua. |
| `ngay_mai()` · 21–23 | Cộng `timedelta(days=1)` vào hôm nay rồi định dạng ngày, tháng và năm của ngày mai. |
| `thu_hom_nay()` · 25–27 | Lấy số thứ của hôm nay bằng `weekday()` rồi tra `ten_thu[thu]`. |
| `thu_hom_qua()` · 29–31 | Trừ một ngày, lấy số thứ bằng `weekday()`, rồi tra `ten_thu`. |
| `thu_mai()` · 33–35 | Cộng một ngày, lấy số thứ bằng `weekday()`, rồi tra `ten_thu`. |
| `thoi_gian()` · 37–39 | `datetime.now()` lấy thời điểm hiện tại. `.hour`, `.minute` và `.second` lấy các phần để ghép thành câu đáp. |

### `lich_su(ngay, bot, user)` trong `lich_su.py`

| Dòng | Đoạn mã và cách hoạt động |
| --- | --- |
| 3–6 | Hàm nhận thời điểm, câu bot đáp và câu người dùng nhập. `__file__` giúp tìm thư mục `data` cạnh `lich_su.py`. `os.makedirs()` tạo thư mục khi cần và `os.path.join()` ghép đường dẫn đến `lich_su.txt`. |
| 8 | `os.O_WRONLY` mở để ghi, `os.O_CREAT` tạo file nếu chưa có, `os.O_APPEND` ghi nối tiếp ở cuối. Dấu `\|` kết hợp các cờ mở file. |
| 9 | `os.open(duong_dan, che_do)` trả về `ma_file`, một số nguyên đại diện cho file đang mở ở hệ điều hành. Mã hiện tại gọi `os.open()` bằng hai đối số. |
| 11 | `os.fdopen(ma_file, "a", encoding="utf-8")` cho đối tượng `f` để ghi văn bản tiếng Việt. `with` tự đóng file khi ra khỏi khối. |
| 12 | `f.write(...)` lưu thời điểm, câu bot đáp và câu người dùng nhập. `\n` thêm dấu xuống dòng cuối lượt. Nếu câu đáp chứa nhiều dòng, bản ghi sẽ kéo dài qua nhiều dòng trong file. |

Một lượt có dạng `dd/mm/yyyy hh:mm:ss - Bot: Câu trả lời - User: Câu nhập`.

## 5. Cách thêm hoặc sửa câu trả lời

Mở `data/luat.json` và tìm ý định cần sửa. Ví dụ sau minh họa cấu trúc của một luật bằng các danh sách rút gọn.

```json
{
  "chao": {
    "mau": ["xin chào", "chào bạn"],
    "tra_loi": ["Chào bạn! Hôm nay mình có thể giúp gì cho bạn?"],
    "phu_dinh": ["Được, mình đi thẳng vào câu hỏi nhé."],
    "phu_dinh_kep": ["Vậy thì chào bạn nhé! Hôm nay bạn muốn hỏi gì?"]
  }
}
```

- Thêm các cách người dùng hay nói vào `mau`.
- Thêm câu đáp thông thường vào `tra_loi`. Thêm câu đáp cho hai trạng thái phủ định vào `phu_dinh` và `phu_dinh_kep`.
- Khi thêm ý định mới, cho nó một khóa riêng ở cấp ngoài cùng, đặt cạnh các khóa hiện có như `chao`. Mỗi ý định cần trường `mau` để vòng lặp nhận diện đọc được.
- Lưu JSON bằng UTF-8, dùng dấu ngoặc kép cho chuỗi và đặt dấu phẩy giữa các mục. Sau đó khởi động lại chatbot rồi thử câu mẫu vừa sửa.

## 6. Xử lý lỗi khi chạy

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| Terminal báo không tìm thấy `py`, `python3` hoặc `python` | Kiểm tra Python 3 đã được cài, rồi mở terminal mới và thử lệnh cho hệ điều hành của bạn. |
| `FileNotFoundError` với `data/luat.json` | Giải nén toàn bộ ZIP và kiểm tra `data/luat.json` nằm trong thư mục `data` cạnh các file Python. Vì `nhan_dien.py` mở file ngay khi import, lỗi này xảy ra trước khi `main()` bắt đầu. |
| `JSONDecodeError` sau khi chỉnh luật | Kiểm tra dấu phẩy, ngoặc và chuỗi. Có thể chạy `python3 -m json.tool data/luat.json` hoặc `py -m json.tool data/luat.json` để tìm vị trí báo lỗi. |
| Tiếng Việt hiển thị sai | Dùng terminal hỗ trợ UTF-8, chẳng hạn terminal tích hợp của VS Code hoặc Windows Terminal. Khi sửa file, kiểm tra mã hóa ở góc dưới bên phải VS Code và lưu `.py`, `.json`, `.txt` bằng UTF-8. Khi chuyển hướng đầu vào từ file, dùng file văn bản UTF-8. |
| Bot chọn ý định lạ cho một câu dài | Đối chiếu câu nhập với danh sách `mau` và phần giải thích `count` trong `tinh_diem.py`. Điều kiện ở dòng 7 có thể cộng điểm cho cả từ không trùng. |

