# -*- coding: utf-8 -*-
"""Sinh file test case (.xlsx) cho các module theo format blog.xlsx."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

OUT_DIR = "test-cases"

HEADERS = ["ID", "Title", "Steps", "Expected", "Test result"]
COL_WIDTHS = {"A": 12, "B": 42, "C": 70, "D": 60, "E": 18}

HEADER_FILL = PatternFill(start_color="DDEBF7", end_color="DDEBF7", fill_type="solid")
HEADER_FONT = Font(bold=True)
CENTER = Alignment(horizontal="center", vertical="center")
WRAP_TOP = Alignment(wrap_text=True, vertical="top")


def build(filename, sheet, prefix, cases):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet

    for col_idx, header in enumerate(HEADERS, start=1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER

    for idx, (title, steps, expected) in enumerate(cases, start=1):
        row = idx + 1
        ws.cell(row=row, column=1, value=f"{prefix}-{idx:03d}")
        ws.cell(row=row, column=2, value=title)
        ws.cell(row=row, column=3, value=steps)
        ws.cell(row=row, column=4, value=expected)
        ws.cell(row=row, column=5, value=None)

    for row in ws.iter_rows(min_row=2, max_row=len(cases) + 1, min_col=1, max_col=5):
        for cell in row:
            cell.alignment = WRAP_TOP

    for col, width in COL_WIDTHS.items():
        ws.column_dimensions[col].width = width

    ws.freeze_panes = "A2"
    wb.save(f"{OUT_DIR}/{filename}")
    print(f"Da tao {OUT_DIR}/{filename} ({len(cases)} test case)")


build("shop.xlsx", "Shop", "SHOP", [
    ("Truy cập trang Shop thành công",
     "1. Mở trình duyệt\n2. Truy cập URL https://e-commerce-dev.hoctest.com/shop/\n3. Quan sát kết quả",
     "Trang Shop hiển thị thành công (HTTP 200)\ntiêu đề trang hiển thị đúng chữ Shop"),
    ("Hiển thị đúng số lượng sản phẩm",
     "1. Truy cập trang Shop\n2. Đếm số sản phẩm hiển thị\n3. So sánh với số lượng trong docs/shop.md",
     "Hiển thị đúng 11 sản phẩm (môi trường DEV) như trong docs/shop.md"),
    ("Sắp xếp theo từng tiêu chí trả về đúng thứ tự",
     "1. Truy cập trang Shop\n2. Chọn lần lượt từng lựa chọn trong dropdown sắp xếp\n3. Quan sát thứ tự sản phẩm sau mỗi lần chọn",
     "6 lựa chọn sắp xếp (Default sorting, Popularity, Rating, Latest, Price low-high, Price high-low) trả về đúng thứ tự tương ứng"),
    ("Sắp xếp theo giá tăng dần",
     "1. Truy cập trang Shop\n2. Chọn Sort by price: low to high\n3. Quan sát thứ tự giá sản phẩm",
     "Sản phẩm hiển thị theo giá tăng dần từ thấp đến cao"),
    ("Sắp xếp theo giá giảm dần",
     "1. Truy cập trang Shop\n2. Chọn Sort by price: high to low\n3. Quan sát thứ tự giá sản phẩm",
     "Sản phẩm hiển thị theo giá giảm dần từ cao xuống thấp"),
    ("Giá Sale hiển thị đúng",
     "1. Truy cập trang Shop\n2. Tìm sản phẩm đang Sale\n3. Quan sát giá hiển thị",
     "Giá gốc bị gạch ngang và giá khuyến mãi hiển thị đúng, rõ ràng"),
    ("Tìm kiếm trả về sản phẩm khớp từ khóa",
     "1. Truy cập trang Shop\n2. Nhập từ khóa vào ô Search for: ở header\n3. Nhấn Enter và quan sát kết quả",
     "Hiển thị các sản phẩm có tên khớp với từ khóa tìm kiếm"),
    ("Nút Add to cart hoạt động trên từng sản phẩm",
     "1. Truy cập trang Shop\n2. Bấm nút Add to cart trên một sản phẩm\n3. Quan sát giỏ hàng",
     "Sản phẩm được thêm vào giỏ hàng thành công\nsố lượng/counter giỏ hàng cập nhật đúng"),
    ("Danh mục sản phẩm hiển thị đúng",
     "1. Truy cập trang Shop\n2. Chọn từng danh mục (Chứng chỉ, Playwright, Công cụ)\n3. Quan sát danh sách sản phẩm",
     "Mỗi danh mục hiển thị đúng các sản phẩm thuộc danh mục đó"),
    ("Truy cập URL shop sai chính tả",
     "1. Truy cập https://e-commerce-dev.hoctest.com/shopp/\n2. Quan sát kết quả",
     "Hiển thị trang 404 Not Found\nhệ thống không bị lỗi"),
    ("Tìm kiếm từ khóa không tồn tại",
     "1. Truy cập trang Shop\n2. Nhập từ khóa không tồn tại (ví dụ: xyzabc123)\n3. Nhấn Enter và quan sát",
     "Hiển thị thông báo không có sản phẩm phù hợp (No products found)"),
    ("Truy cập danh mục không tồn tại",
     "1. Truy cập https://e-commerce-dev.hoctest.com/product-category/danh-muc-khong-ton-tai/\n2. Quan sát kết quả",
     "Hiển thị trang 404 Not Found hoặc thông báo không có sản phẩm"),
    ("Tìm kiếm với ký tự đặc biệt",
     "1. Truy cập trang Shop\n2. Nhập ký tự đặc biệt vào ô tìm kiếm (ví dụ: <script>alert(1)</script>)\n3. Nhấn Enter và quan sát",
     "Hệ thống không bị lỗi\nkhông thực thi mã\nhiển thị kết quả trống hoặc an toàn"),
    ("Trang shop không có sản phẩm nào (rỗng)",
     "1. Kiểm tra trường hợp danh sách sản phẩm rỗng\n2. Quan sát giao diện danh sách",
     "Hiển thị thông báo phù hợp như Không có sản phẩm nào thay vì giao diện trống gây khó hiểu"),
])
build("product.xlsx", "Product", "PRODUCT", [
    ("Truy cập trang chi tiết sản phẩm thành công",
     "1. Mở trình duyệt\n2. Truy cập URL https://e-commerce-dev.hoctest.com/product/istqb-foundation-tieng-viet/\n3. Quan sát kết quả",
     "Trang chi tiết sản phẩm hiển thị thành công (HTTP 200)\ntiêu đề sản phẩm hiển thị đúng"),
    ("Giá hiển thị đúng với dữ liệu",
     "1. Truy cập trang chi tiết sản phẩm\n2. Quan sát giá hiển thị\n3. So sánh với dữ liệu trong bảng sản phẩm",
     "Giá hiển thị đúng với dữ liệu trong bảng"),
    ("Sản phẩm Sale hiển thị cả giá gốc và giá giảm",
     "1. Truy cập trang chi tiết sản phẩm đang Sale\n2. Quan sát giá hiển thị",
     "Hiển thị cả giá gốc (gạch ngang) và giá khuyến mãi"),
    ("Nút Add to cart thêm đúng sản phẩm vào giỏ",
     "1. Truy cập trang chi tiết sản phẩm\n2. Bấm nút Add to cart\n3. Quan sát giỏ hàng",
     "Đúng sản phẩm được thêm vào giỏ hàng với đúng giá"),
    ("Nội dung mô tả hiển thị đầy đủ",
     "1. Truy cập trang chi tiết sản phẩm\n2. Đọc phần mô tả\n3. Kiểm tra nội dung và liên kết (Udemy/YouTube nếu có)",
     "Nội dung mô tả hiển thị đầy đủ\nkhông bị thiếu/lỗi\nliên kết hoạt động nếu có"),
    ("Tiêu đề sản phẩm khớp với URL (slug)",
     "1. Truy cập trang chi tiết sản phẩm\n2. Kiểm tra slug URL\n3. So sánh với tên sản phẩm",
     "Slug URL khớp với tên sản phẩm (ví dụ /product/istqb-foundation-tieng-viet/)"),
    ("Truy cập sản phẩm không tồn tại",
     "1. Truy cập https://e-commerce-dev.hoctest.com/product/san-pham-khong-ton-tai/\n2. Quan sát kết quả",
     "Hiển thị trang 404 Not Found"),
    ("Đường dẫn sản phẩm sai chính tả",
     "1. Truy cập https://e-commerce-dev.hoctest.com/product/istqb-foundation-tieng-vi/ (slug thiếu phần cuối)\n2. Quan sát kết quả",
     "Hiển thị trang 404 Not Found\nkhông chuyển hướng nhầm sang sản phẩm khác"),
    ("Truy cập sản phẩm với ký tự đặc biệt trong URL",
     "1. Truy cập https://e-commerce-dev.hoctest.com/product/%20%3C%3E\n2. Quan sát kết quả",
     "Hệ thống không bị lỗi\nhiển thị trang 404 hoặc trang trống hợp lệ"),
])
build("cart.xlsx", "Cart", "CART", [
    ("Truy cập giỏ hàng khi trống hiển thị đúng",
     "1. Xóa hết sản phẩm khỏi giỏ hàng\n2. Truy cập https://e-commerce-dev.hoctest.com/cart/\n3. Quan sát giao diện",
     "Hiển thị thông báo Your cart is currently empty!\nnút Browse store\nkhu vực New in store gợi ý sản phẩm"),
    ("Thêm sản phẩm giỏ cập nhật đúng",
     "1. Thêm một sản phẩm vào giỏ\n2. Truy cập trang giỏ hàng\n3. Quan sát sản phẩm và giá",
     "Giỏ cập nhật đúng sản phẩm và giá đã thêm"),
    ("Cập nhật số lượng tổng tiền tính lại chính xác",
     "1. Thêm sản phẩm vào giỏ\n2. Thay đổi số lượng (tăng/giảm)\n3. Quan sát tổng tiền",
     "Tổng tiền tính lại chính xác theo số lượng mới"),
    ("Xóa sản phẩm giỏ về trạng thái trống",
     "1. Thêm sản phẩm vào giỏ\n2. Xóa sản phẩm khỏi giỏ\n3. Quan sát giỏ hàng",
     "Giỏ trở về trạng thái trống, hiển thị thông báo Your cart is currently empty!"),
    ("Nút Proceed to checkout dẫn tới trang thanh toán",
     "1. Thêm sản phẩm vào giỏ\n2. Truy cập trang giỏ hàng\n3. Bấm nút Proceed to checkout",
     "Chuyển hướng tới trang thanh toán https://e-commerce-dev.hoctest.com/checkout/"),
    ("Hiển thị đầy đủ thông tin sản phẩm trong giỏ",
     "1. Thêm nhiều sản phẩm vào giỏ\n2. Truy cập trang giỏ hàng\n3. Quan sát danh sách",
     "Hiển thị đầy đủ danh sách sản phẩm, số lượng từng sản phẩm, tổng tiền"),
    ("Truy cập /checkout/ khi giỏ trống chuyển hướng về giỏ",
     "1. Xóa hết sản phẩm khỏi giỏ\n2. Truy cập https://e-commerce-dev.hoctest.com/checkout/\n3. Quan sát URL",
     "Chuyển hướng về trang giỏ hàng /cart/ hoặc hiển thị thông báo giỏ trống"),
    ("Nhập số lượng bằng 0",
     "1. Thêm sản phẩm vào giỏ\n2. Nhập số lượng = 0\n3. Quan sát kết quả",
     "Hệ thống xử lý hợp lý (tự xóa sản phẩm hoặc báo lỗi), không bị lỗi trang"),
    ("Nhập số lượng âm",
     "1. Thêm sản phẩm vào giỏ\n2. Nhập số lượng là số âm (ví dụ -1)\n3. Quan sát kết quả",
     "Hệ thống không chấp nhận số lượng âm\nhiển thị lỗi hợp lý hoặc không thay đổi"),
    ("Nhập số lượng không phải số",
     "1. Thêm sản phẩm vào giỏ\n2. Nhập số lượng là ký tự chữ (ví dụ abc)\n3. Quan sát kết quả",
     "Hệ thống không chấp nhận\nhiển thị lỗi hợp lý, không bị lỗi trang"),
    ("Xóa tất cả sản phẩm khỏi giỏ",
     "1. Thêm nhiều sản phẩm vào giỏ\n2. Xóa lần lượt từng sản phẩm\n3. Quan sát giỏ hàng",
     "Giỏ trở về trạng thái trống, hiển thị đúng giao diện giỏ trống"),
])
build("checkout.xlsx", "Checkout", "CHECKOUT", [
    ("Truy cập trang thanh toán khi có sản phẩm",
     "1. Thêm sản phẩm vào giỏ\n2. Truy cập https://e-commerce-dev.hoctest.com/checkout/\n3. Quan sát giao diện",
     "Trang thanh toán hiển thị form đặt hàng với thông tin giỏ hàng"),
    ("Form validate đúng các trường bắt buộc",
     "1. Truy cập trang thanh toán với giỏ có sản phẩm\n2. Để trống các trường bắt buộc\n3. Bấm đặt hàng và quan sát",
     "Form hiển thị lỗi yêu cầu nhập các trường bắt buộc, không tạo đơn hàng"),
    ("Đặt hàng thành công với thông tin hợp lệ",
     "1. Thêm sản phẩm vào giỏ\n2. Vào trang thanh toán\n3. Điền đầy đủ thông tin hợp lệ (tên, email, thông tin hóa đơn)\n4. Xác nhận đơn hàng",
     "Đơn hàng được tạo thành công, hiển thị thông báo thành công"),
    ("Đơn hàng tạo đúng sản phẩm và tổng tiền",
     "1. Thêm sản phẩm vào giỏ\n2. Hoàn tất thanh toán\n3. Kiểm tra đơn hàng tạo ra",
     "Đơn hàng ghi đúng sản phẩm và tổng tiền đã chọn"),
    ("Truy cập /checkout/ khi giỏ trống",
     "1. Xóa hết sản phẩm khỏi giỏ\n2. Truy cập https://e-commerce-dev.hoctest.com/checkout/\n3. Quan sát URL",
     "Chuyển hướng về trang giỏ hàng /cart/"),
    ("Email không hợp lệ",
     "1. Truy cập trang thanh toán\n2. Nhập email sai định dạng (ví dụ: abc@)\n3. Bấm đặt hàng và quan sát",
     "Hiển thị lỗi email không hợp lệ, không tạo đơn hàng"),
    ("Để trống trường bắt buộc khi đặt hàng",
     "1. Truy cập trang thanh toán\n2. Để trống một trường bắt buộc (tên)\n3. Bấm đặt hàng và quan sát",
     "Hiển thị lỗi tại trường bắt buộc, không tạo đơn hàng"),
    ("Nhập thông tin không hợp lệ vào trường",
     "1. Truy cập trang thanh toán\n2. Nhập dữ liệu không hợp lệ (số điện thoại sai định dạng)\n3. Bấm đặt hàng và quan sát",
     "Hiển thị lỗi hợp lý, không tạo đơn hàng"),
])
build("my-account.xlsx", "My Account", "ACCOUNT", [
    ("Truy cập trang tài khoản thành công",
     "1. Mở trình duyệt\n2. Truy cập https://e-commerce-dev.hoctest.com/my-account/\n3. Quan sát kết quả",
     "Trang tài khoản hiển thị thành công với form đăng nhập và đăng ký"),
    ("Đăng nhập thành công với thông tin hợp lệ",
     "1. Truy cập trang tài khoản\n2. Nhập username/email và password hợp lệ\n3. Bấm Log in",
     "Đăng nhập thành công, chuyển tới trang quản lý tài khoản"),
    ("Đăng ký với email hợp lệ",
     "1. Truy cập trang tài khoản\n2. Nhập email hợp lệ vào form đăng ký\n3. Bấm Register",
     "Đăng ký thành công, hệ thống gửi email đặt mật khẩu tới địa chỉ đã nhập"),
    ("Checkbox Remember me duy trì phiên đăng nhập",
     "1. Đăng nhập với checkbox Remember me được chọn\n2. Đóng trình duyệt và mở lại\n3. Truy cập lại trang tài khoản",
     "Phiên đăng nhập được duy trì, không cần đăng nhập lại"),
    ("Liên kết Lost your password hoạt động",
     "1. Truy cập trang tài khoản\n2. Bấm vào liên kết Lost your password?\n3. Quan sát kết quả",
     "Chuyển tới trang khôi phục mật khẩu hoạt động"),
    ("Đăng nhập sai mật khẩu",
     "1. Truy cập trang tài khoản\n2. Nhập username đúng, password sai\n3. Bấm Log in",
     "Hiển thị thông báo lỗi phù hợp, không đăng nhập được"),
    ("Đăng nhập sai username/email",
     "1. Truy cập trang tài khoản\n2. Nhập username/email không tồn tại\n3. Bấm Log in",
     "Hiển thị thông báo lỗi phù hợp, không đăng nhập được"),
    ("Đăng nhập để trống trường bắt buộc",
     "1. Truy cập trang tài khoản\n2. Để trống username hoặc password\n3. Bấm Log in",
     "Hiển thị lỗi yêu cầu nhập trường bắt buộc"),
    ("Đăng ký với email không hợp lệ",
     "1. Truy cập trang tài khoản\n2. Nhập email sai định dạng (ví dụ: abc@)\n3. Bấm Register",
     "Hiển thị lỗi email không hợp lệ, không đăng ký được"),
    ("Đăng ký với email đã tồn tại",
     "1. Truy cập trang tài khoản\n2. Nhập email đã đăng ký trước đó\n3. Bấm Register",
     "Hiển thị thông báo email đã tồn tại, không tạo tài khoản trùng"),
    ("Đăng ký để trống email",
     "1. Truy cập trang tài khoản\n2. Để trống trường email\n3. Bấm Register",
     "Hiển thị lỗi yêu cầu nhập email"),
])
