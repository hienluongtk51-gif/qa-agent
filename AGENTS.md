# AGENTS.md

## Tổng quan dự án

Repo này chứa mã nguồn automation test (QA) cho hệ thống **E-Commerce** —
website bán các khóa học QA & Testing, xây dựng trên WordPress (theme Botiga
+ WooCommerce).

## Nguyên tắc

- Khi viết tài liệu, phong cách ngắn gọn, chữ nghĩa dùng đơn giản, dễ hiểu, dùng gạch đầu dòng hoặc dạng bảng
- Khi có kiến thức mới luôn hỏi người dùng có cập nhật/ tạo mới docs hay không
- Mỗi khi chat với tôi, tôi không đồng ý, phải làm lại, hãy tự nghĩ xem cần cập nhật hoặc thêm mới gì trong docs và đề xuất để lần sau không làm sai nữa

## Môi trường

| Môi trường | URL | Ghi chú |
| --- | --- | --- |
| Development | https://e-commerce-dev.hoctest.com/ | Dữ liệu test, 11 sản phẩm |
| Production | https://e-commerce.hoctest.com/ | Môi trường chính thức, 10 sản phẩm |

## Chức năng chính

- Shop: danh sách, lọc/sắp xếp, tìm kiếm, chi tiết sản phẩm.
- Giỏ hàng (Cart) và thanh toán.
- My Account: đăng ký / đăng nhập / quản lý tài khoản.
- Blog, Chứng chỉ, mục Playwright và Công cụ.

## Cấu trúc & Tài liệu

Tài liệu mô tả từng module nằm trong thư mục [docs/](./docs/):

| Module | Tài liệu |
| --- | --- |
| Tổng quan | [docs/overview.md](./docs/overview.md) |
| Shop & danh mục | [docs/shop.md](./docs/shop.md) |
| Chi tiết sản phẩm | [docs/product.md](./docs/product.md) |
| Giỏ hàng | [docs/cart.md](./docs/cart.md) |
| Thanh toán | [docs/checkout.md](./docs/checkout.md) |
| Tài khoản | [docs/my-account.md](./docs/my-account.md) |
| Blog | [docs/blog.md](./docs/blog.md) |

Test case: [test-cases/blog.xlsx](./test-cases/blog.xlsx)
| Quy tắc viết test cases | [docs/quy-tac-tc.md](./docs/quy-tac-tc.md) |

## Quy ước

- Chỉ dùng thư viện/framework đã có trong dự án; không thêm phụ thuộc mới khi
  chưa được xác nhận.
- Mọi thay đổi phải kèm test và chạy lại test trước khi commit.
- Không chạy automation lên môi trường Production khi chưa được cho phép.

## Lệnh hữu ích

```bash
# Cài đặt phụ thuộc
npm install

# Chạy test
npx playwright test
```
