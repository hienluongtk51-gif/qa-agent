# Giỏ hàng (Cart)

## Mục lục

- [1. Giới thiệu](#1-giới-thiệu)
- [2. URL](#2-url)
- [3. Trạng thái giỏ hàng](#3-trạng-thái-giỏ-hàng)
- [4. Điểm kiểm thử](#4-điểm-kiểm-thử)

## 1. Giới thiệu

Trang giỏ hàng quản lý các sản phẩm người dùng đã thêm, cho phép cập nhật số
lượng và tiến tới thanh toán.

## 2. URL

- Giỏ hàng: https://e-commerce-dev.hoctest.com/cart/
- Thanh toán: https://e-commerce-dev.hoctest.com/checkout/

## 3. Trạng thái giỏ hàng

- **Giỏ trống**: hiển thị "Your cart is currently empty!", nút **Browse store**
  và khu vực "New in store" gợi ý sản phẩm.
- **Có sản phẩm**: hiển thị danh sách sản phẩm, số lượng, tổng tiền, nút
  **Proceed to checkout** (tiến tới thanh toán).

## 4. Điểm kiểm thử

- Thêm sản phẩm → giỏ cập nhật đúng sản phẩm và giá.
- Xóa sản phẩm → giỏ trở về trạng thái trống.
- Cập nhật số lượng → tổng tiền tính lại chính xác.
- Nút "Proceed to checkout" dẫn tới trang thanh toán.
- Truy cập /checkout/ khi giỏ trống → chuyển hướng về giỏ hàng.

Test case: [test-cases/cart.xlsx](../test-cases/cart.xlsx)
