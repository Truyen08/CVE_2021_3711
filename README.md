Docker Scout Demo – CVE-2021-3711

Repo này dùng để demo và nghiên cứu lỗ hổng CVE-2021-3711 (liên quan đến OpenSSL) trong container image, thông qua việc phân tích CVE bằng Docker Scout.

Ứng dụng mẫu được build trong Docker image có chứa:

Base image cũ (Alpine)

Thư viện dễ bị tổn thương (OpenSSL phiên bản cũ)

Mục tiêu chính: minh họa cách phát hiện, phân tích và khắc phục CVE trong môi trường container

Mục tiêu demo

Quét và phát hiện CVE-2021-3711 bằng Docker Scout

Hiểu ảnh hưởng của CVE trong image

Thực hành cập nhật base image / dependency để remediation


Nguồn & Bản quyền

Dự án này được chỉnh sửa và sử dụng cho mục đích học tập / nghiên cứu dựa trên repo gốc của Docker:

Original repository: https://github.com/docker/scout-demo-service

Author: Docker, Inc.