# FMTree: Bản đồ du lịch 34 tỉnh, thành Việt Nam

Bản đồ tương tác 34 tỉnh, thành phố mới của Việt Nam (sau sắp xếp năm 2025), phong cách "Runeterra" vàng trên nền biển đêm, có hiệu ứng nổi khối 3D. Dùng để giới thiệu địa phương và du lịch.

## Có gì trong bản đồ

- Bấm vào một tỉnh để xem thẻ giới thiệu: địa điểm nổi bật, đặc sản, tháng nên đi.
- Ô tìm kiếm tỉnh, thành.
- Lọc theo tháng để xem nơi nào hợp đi vào thời điểm đó.
- Có quần đảo Hoàng Sa và Trường Sa.
- Lớp **địa hình**: tô bóng núi, màu theo độ cao (đồng bằng → đồi núi → núi cao) và đường đồng mức 200 · 500 · 1000 · 1500 · 2000 m. Di chuột lên bản đồ để xem độ cao gần đúng tại chỗ đó. Bật/tắt bằng nút **Địa hình** và **Đồng mức**.

## Cách mở

Toàn bộ bản đồ nằm trong một file duy nhất: `index.html`.

1. Tải kho về (nút **Code → Download ZIP**) hoặc `git clone`.
2. Mở `index.html` bằng trình duyệt (Chrome, Edge, Firefox, Safari).

Cần có mạng khi mở, vì trang tải D3 và topojson-client từ CDN. Tailwind CSS đã được biên dịch sẵn và nhúng vào file (chạy lại `python3 tools/build_tailwind.py` nếu thêm class Tailwind mới). Dữ liệu ranh giới tỉnh và dữ liệu độ cao đã được nhúng sẵn trong file.

## Ghi chú về dữ liệu

- Ranh giới tỉnh lấy từ Natural Earth (phạm vi công cộng), ghép từ 63 tỉnh cũ thành 34 đơn vị mới.
- Nội dung du lịch (khối `TRAVEL_DATA` trong file) là bản nháp, đang đánh dấu **"Cần xác nhận"**. Nên kiểm tra lại trước khi dùng chính thức.
- Độ cao lấy từ [AWS Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) (miễn phí, gốc SRTM/GMTED/ETOPO1), độ phân giải khoảng 3,6 km mỗi ô cho phần số đo độ cao, nên con số chỉ là gần đúng (đỉnh núi bị làm tròn thấp hơn thực tế). Sinh lại bằng `python3 tools/build_relief.py`.
