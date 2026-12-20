# Thanh toán (Checkout)

## Mục lục

- [1. Giới thiệu](#1-giới-thiệu)
- [2. URL](#2-url)
- [3. Luồng thanh toán](#3-luồng-thanh-toán)
- [4. Điểm kiểm thử](#4-điểm-kiểm-thử)

## 1. Giới thiệu

Trang thanh toán thu thập thông tin đặt hàng để hoàn tất giao dịch. Do sản
phẩm là khóa học (ảo) nên không có bước vận chuyển.

## 2. URL

- Thanh toán: https://e-commerce-dev.hoctest.com/checkout/

## 3. Luồng thanh toán

1. Thêm sản phẩm vào giỏ hàng.
2. Vào giỏ hàng → bấm **Proceed to checkout**.
3. Điền thông tin thanh toán (tên, địa chỉ email, thông tin hóa đơn...).
4. Xác nhận đơn hàng.

> Lưu ý: nếu giỏ hàng trống, `/checkout/` sẽ tự chuyển về trang giỏ hàng.

## 4. Điểm kiểm thử

- Truy cập /checkout/ khi giỏ trống → redirect về /cart/.
- Form thanh toán validate đúng các trường bắt buộc.
- Đơn hàng được tạo thành công với đúng sản phẩm và tổng tiền.
- Thông tin email/xác nhận đơn hàng gửi đúng.

Test case: [test-cases/checkout.xlsx](../test-cases/checkout.xlsx)
