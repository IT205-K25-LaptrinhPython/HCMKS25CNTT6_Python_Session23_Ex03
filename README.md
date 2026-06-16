├── main.py                # File chạy chính, chứa vòng lặp menu và dữ liệu ban đầu
├── README.md              # Tài liệu phân tích dự án
│
├── core/                  # Package chứa các nghiệp vụ cốt lõi
│   ├── __init__.py        # Đánh dấu thư mục này là một Python package
│   ├── logistics.py       # Module xử lý tính toán hậu cần (nước khoáng)
│   └── manager.py         # Module xử lý tiếp nhận chuyến bay mới
│
└── utils/                 # Package chứa các công cụ hỗ trợ tiện ích
    ├── __init__.py        # Đánh dấu thư mục này là một Python package
    ├── file_helper.py     # Module xử lý file/thư mục (tạo folder log)
    └── time_helper.py     # Module xử lý tính toán thời gian (ETA)



Tại sao nên hạn chế dùng câu lệnh `from math import *` mà nên dùng `import math` hoặc `from math import ceil`? Tác hại cụ thể của việc dùng dấu `*` là gì?
Việc sử dụng `from module import *` (Wildcard Import) là một Bad Practice (thực hành xấu) trong Python vì những lý do sau:
1. Ô nhiễm không gian tên (Namespace Pollution):** Dấu `*` sẽ nạp toàn bộ các hàm, biến, lớp của thư viện đó vào không gian làm việc hiện tại. Điều này gây lãng phí bộ nhớ không cần thiết.
2. Xung đột tên (Name Clashes): Nếu bạn import nhiều thư viện bằng dấu `*` và vô tình các thư viện này có các hàm trùng tên nhau (ví dụ thư viện A và B đều có hàm `calculate()`), hàm được import sau sẽ ghi đè hàm trước, gây ra lỗi logic rất khó debug.
3. Giảm tính minh bạch (Readability): Khi nhìn vào mã nguồn, người đọc (hoặc chính bạn sau này) sẽ không biết một hàm cụ thể (như `ceil()`) được lấy từ thư viện nào, gây khó khăn cho việc tra cứu tài liệu và bảo trì.

Thay vào đó, chỉ lấy những gì mình cần (VD: `from math import ceil`) hoặc gọi qua tên module (VD: `import math` -> `math.ceil()`) sẽ giữ cho code sạch sẽ, an toàn và chuyên nghiệp hơn.
