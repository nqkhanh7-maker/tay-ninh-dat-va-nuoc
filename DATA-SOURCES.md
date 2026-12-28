# Nguồn dữ liệu và ghi công

- Dữ liệu đối tượng công trình: chuyển đổi từ KML do chủ dự án cung cấp; chủ dự án xác nhận được phép công khai. Một số tên/nhóm nhận dạng là gợi ý tự động, chưa xác minh độc lập.
- Ranh giới xã/phường: được nạp từ nguồn ngoài tại `tinhthanhpho.com`; trang bản đồ hiển thị ghi công và giấy phép CC BY 4.0 theo thông tin nguồn đã công bố. Cần đối chiếu với dữ liệu cơ quan có thẩm quyền nếu dùng chính thức.
- Bản đồ nền: Esri World Imagery; ghi công Esri được thiết lập trong bản đồ. Nhà cung cấp có điều khoản, giới hạn và chính sách riêng.
- Thư viện bản đồ: Leaflet 1.9.4, tải từ unpkg CDN; xem https://leafletjs.com/ và https://unpkg.com/.

Không coi việc đưa dữ liệu lên GitHub là xác nhận pháp lý, kỹ thuật hoặc xác minh thực địa của các đối tượng.


## Nhãn địa danh và tên đường

Lớp chữ địa danh, đường sá và thủy hệ được phục vụ bởi CARTO basemaps trên dữ liệu OpenStreetMap. Attribution bắt buộc: © OpenStreetMap contributors, © CARTO. CARTO hiện yêu cầu API key khi dùng raster basemaps; gói phi thương mại công bố miễn phí tối đa 5 triệu tile requests/tháng. Tham khảo https://carto.com/basemaps/ và https://carto.com/legal/basemap-terms/ . Key phía trình duyệt là public; cần giới hạn domain.

Tên xã/phường được tạo từ thuộc tính tên trong GeoJSON ranh giới 96 đơn vị đã nạp. Nhãn hiển thị riêng với đường ranh để người xem có thể bật/tắt từng lớp.


## Văn bản pháp luật về thủy lợi

Trang `van-ban-phap-luat.html` liên kết tới các tệp PDF do Cổng Thông tin điện tử Chính phủ lưu trữ tại `datafiles.chinhphu.vn`; đồng thời cung cấp liên kết trang thông tin tương ứng trên `chinhphu.vn` hoặc `vanban.chinhphu.vn`. Danh mục hiện bao gồm: Luật số 08/2017/QH14; Nghị định số 40/2026/NĐ-CP, 74/2026/NĐ-CP, 114/2018/NĐ-CP, 402/2026/NĐ-CP, 115/2026/NĐ-CP; Thông tư số 08/2026/TT-BNNMT.

Lưu ý: Nghị định số 402/2026/NĐ-CP sửa đổi, bổ sung Nghị định số 114/2018/NĐ-CP. Danh mục liên kết không thay thế việc kiểm tra tình trạng hiệu lực và văn bản hợp nhất tại thời điểm sử dụng.
