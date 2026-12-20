# Chi tiết sản phẩm

## Mục lục

- [1. Giới thiệu](#1-giới-thiệu)
- [2. Danh sách sản phẩm](#2-danh-sách-sản-phẩm)
- [3. Cấu trúc trang chi tiết](#3-cấu-trúc-trang-chi-tiết)
- [4. Điểm kiểm thử](#4-điểm-kiểm-thử)

## 1. Giới thiệu

Mỗi sản phẩm là một khóa học QA & Testing (sản phẩm ảo). Trang chi tiết chứa
mô tả, giá, nút thêm vào giỏ hàng.

## 2. Cấu trúc trang chi tiết

URL mẫu: https://e-commerce-dev.hoctest.com/product/istqb-foundation-tieng-viet/

- Tiêu đề sản phẩm.
- Giá gốc (gạch ngang) và giá khuyến mãi.
- Nút **Add to cart**.
- Mô tả sản phẩm (kèm liên kết Udemy/YouTube nếu có).

## 3. Điểm kiểm thử

- Giá hiển thị đúng với dữ liệu trong bảng.
- Nút "Add to cart" thêm đúng sản phẩm vào giỏ.
- Sản phẩm "Sale" hiển thị cả giá gốc và giá giảm.
- Nội dung mô tả không bị thiếu/lỗi.

Test case: [test-cases/product.xlsx](../test-cases/product.xlsx)
