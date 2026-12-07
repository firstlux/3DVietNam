# FMTree: Bản đồ du lịch 34 tỉnh, thành Việt Nam

Bản đồ tương tác 34 tỉnh, thành phố mới của Việt Nam (sau sắp xếp năm 2025), phong cách "Runeterra" vàng trên nền biển đêm, có hiệu ứng nổi khối 3D. Dùng để giới thiệu địa phương và du lịch.

## Có gì trong bản đồ

- Bấm vào một tỉnh để xem thẻ giới thiệu: địa điểm nổi bật, đặc sản, tháng nên đi.
- Ô tìm kiếm tỉnh, thành.
- Lọc theo tháng để xem nơi nào hợp đi vào thời điểm đó.
- Có quần đảo Hoàng Sa và Trường Sa.

## Cách mở

Toàn bộ bản đồ nằm trong một file duy nhất: `index.html`.

1. Tải kho về (nút **Code → Download ZIP**) hoặc `git clone`.
2. Mở `index.html` bằng trình duyệt (Chrome, Edge, Firefox, Safari).

Cần có mạng khi mở, vì trang tải Tailwind CSS, D3 và topojson-client từ CDN. Dữ liệu ranh giới tỉnh đã được nhúng sẵn trong file.

## Ghi chú về dữ liệu

- Ranh giới tỉnh lấy từ Natural Earth (phạm vi công cộng), ghép từ 63 tỉnh cũ thành 34 đơn vị mới.
- Nội dung du lịch (khối `TRAVEL_DATA` trong file) là bản nháp, đang đánh dấu **"Cần xác nhận"**. Nên kiểm tra lại trước khi dùng chính thức.
