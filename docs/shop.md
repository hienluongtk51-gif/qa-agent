# Shop & Danh mục sản phẩm

## Mục lục

- [1. Giới thiệu](#1-giới-thiệu)
- [2. URL](#2-url)
- [3. Sắp xếp & Lọc](#3-sắp-xếp--lọc)
- [4. Danh mục sản phẩm](#4-danh-mục-sản-phẩm)
- [5. Điểm kiểm thử](#5-điểm-kiểm-thử)

## 1. Giới thiệu

Trang Shop hiển thị danh sách toàn bộ sản phẩm kèm nút "Add to cart", giá gốc
và giá khuyến mãi (Sale). Trang chủ cũng hiển thị lưới Shop tương tự.

## 2. URL

- Shop: https://e-commerce-dev.hoctest.com/shop/
- Trang chủ: https://e-commerce-dev.hoctest.com/

## 3. Sắp xếp & Lọc

Dropdown sắp xếp gồm các lựa chọn:

| Giá trị | Ý nghĩa |
| --- | --- |
| Default sorting | Mặc định |
| Sort by popularity | Theo độ phổ biến |
| Sort by average rating | Theo đánh giá trung bình |
| Sort by latest | Theo mới nhất |
| Sort by price: low to high | Giá tăng dần |
| Sort by price: high to low | Giá giảm dần |

Ô **Search for:** ở header để tìm kiếm sản phẩm.

## 4. Danh mục sản phẩm

| Danh mục | Slug | URL |
| --- | --- | --- |
| Chứng chỉ | chung-chi | /product-category/chung-chi/ |
| Playwright | playwright | /product-category/playwright/ |
| Công cụ | cong-cu | /product-category/cong-cu/ |

## 5. Điểm kiểm thử

- Hiển thị đúng số lượng sản phẩm (DEV: 11).
- Sắp xếp theo từng tiêu chí trả về đúng thứ tự.
- Giá Sale hiển thị đúng (giá gốc gạch ngang + giá hiện tại).
- Tìm kiếm trả về sản phẩm khớp từ khóa.
- Nút "Add to cart" hoạt động trên từng sản phẩm.

Test case: [test-cases/shop.xlsx](../test-cases/shop.xlsx)
