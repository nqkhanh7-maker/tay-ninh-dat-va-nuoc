# Nguồn dữ liệu và ghi công

- Dữ liệu đối tượng công trình: chuyển đổi từ KML do chủ dự án cung cấp; chủ dự án xác nhận được phép công khai. Một số tên/nhóm nhận dạng là gợi ý tự động, chưa xác minh độc lập.
- Ranh giới xã/phường: được nạp từ nguồn ngoài tại `tinhthanhpho.com`; trang bản đồ hiển thị ghi công và giấy phép CC BY 4.0 theo thông tin nguồn đã công bố. Cần đối chiếu với dữ liệu cơ quan có thẩm quyền nếu dùng chính thức.
- Bản đồ nền: Esri World Imagery; ghi công Esri được thiết lập trong bản đồ. Nhà cung cấp có điều khoản, giới hạn và chính sách riêng.
- Thư viện bản đồ: Leaflet 1.9.4, tải từ unpkg CDN; xem https://leafletjs.com/ và https://unpkg.com/.

Không coi việc đưa dữ liệu lên GitHub là xác nhận pháp lý, kỹ thuật hoặc xác minh thực địa của các đối tượng.


## Nhãn địa danh và tên đường

Lớp chữ địa danh, đường sá và thủy hệ được phục vụ bởi CARTO basemaps trên dữ liệu OpenStreetMap. Attribution bắt buộc: © OpenStreetMap contributors, © CARTO. CARTO hiện yêu cầu API key khi dùng raster basemaps; gói phi thương mại công bố miễn phí tối đa 5 triệu tile requests/tháng. Tham khảo https://carto.com/basemaps/ và https://carto.com/legal/basemap-terms/ . Key phía trình duyệt là public; cần giới hạn domain.

Tên xã/phường được tạo từ thuộc tính tên trong GeoJSON ranh giới 96 đơn vị đã nạp. Nhãn hiển thị riêng với đường ranh để người xem có thể bật/tắt từng lớp.
