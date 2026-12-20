# Tài khoản (My Account)

## Mục lục

- [1. Giới thiệu](#1-giới-thiệu)
- [2. URL](#2-url)
- [3. Form đăng nhập](#3-form-đăng-nhập)
- [4. Form đăng ký](#4-form-đăng-ký)
- [5. Điểm kiểm thử](#5-điểm-kiểm-thử)

## 1. Giới thiệu

Trang quản lý tài khoản người dùng, gồm đăng nhập và đăng ký.

## 2. URL

- Tài khoản: https://e-commerce-dev.hoctest.com/my-account/

## 3. Form đăng nhập

| Trường / Nút | Ghi chú |
| --- | --- |
| Username or email address | Bắt buộc |
| Password | Bắt buộc |
| Remember me | Checkbox |
| Log in | Nút đăng nhập |
| Lost your password? | Liên kết quên mật khẩu |

## 4. Form đăng ký

| Trường / Nút | Ghi chú |
| --- | --- |
| Email address | Bắt buộc |
| Register | Nút đăng ký |

> Khi đăng ký, hệ thống gửi email đặt mật khẩu tới địa chỉ đã nhập.

## 5. Điểm kiểm thử

- Đăng nhập thành công với thông tin hợp lệ.
- Đăng nhập sai hiển thị thông báo lỗi phù hợp.
- Đăng ký với email hợp lệ/không hợp lệ.
- Liên kết "Lost your password?" hoạt động.
- Checkbox "Remember me" duy trì phiên đăng nhập.

Test case: [test-cases/my-account.xlsx](../test-cases/my-account.xlsx)
