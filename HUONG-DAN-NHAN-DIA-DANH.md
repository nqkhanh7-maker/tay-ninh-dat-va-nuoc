# Bật tên xã/phường và địa danh trên bản đồ

## 1. Tên xã/phường

Tên 96 xã/phường được tạo từ thuộc tính của GeoJSON ranh giới đã nạp. Khi GeoJSON được tải thành công, lớp **Tên 96 xã/phường** sẽ hiển thị độc lập với lớp **Ranh giới xã/phường**. Nhãn chỉ hiện từ mức zoom phù hợp để giảm chồng lấn; phóng to bản đồ để xem rõ hơn. Nếu dữ liệu ranh giới chưa được nạp, tải GeoJSON 96 xã/phường từ liên kết trên trang bản đồ rồi nhập bằng nút chọn tệp.

## 2. Tên đường, sông, rạch và địa danh

Các địa danh nền được phủ bằng lớp nhãn CARTO trên nền ảnh vệ tinh. Lớp này dùng dữ liệu OpenStreetMap và yêu cầu CARTO Basemap API key. CARTO công bố gói phi thương mại miễn phí tối đa 5 triệu yêu cầu tile mỗi tháng; cần giữ attribution © OpenStreetMap contributors, © CARTO. Xem: https://carto.com/basemaps/ và https://carto.com/basemaps/apikey/

### Thử nghiệm trên trình duyệt

1. Mở bản đồ công trình.
2. Mở mục **Tên xã/phường và địa danh**.
3. Dán CARTO API key và nhấn **Bật nhãn địa danh**.
4. Lớp **Tên địa danh, đường và thủy hệ (CARTO)** sẽ được thêm vào danh sách lớp bản đồ.
5. Key được lưu trong localStorage của trình duyệt đang dùng.

### Để tất cả người xem trên GitHub Pages đều thấy nhãn

1. Tạo key tại https://carto.com/basemaps/apikey/ (CARTO nêu không cần thẻ thanh toán cho free tier).
2. Trong CARTO dashboard, giới hạn key theo domain GitHub Pages của bạn (ví dụ `username.github.io`) và tên miền riêng nếu có.
3. Mở `config.js`, thay giá trị rỗng ở `CARTO_API_KEY` bằng key đã giới hạn domain.
4. Commit và Push `config.js` cùng website lên GitHub.

Lưu ý: key được sử dụng ở trình duyệt nên có thể xem trong mã nguồn trang; không coi key là bí mật. Bảo vệ bằng giới hạn domain và theo dõi mức sử dụng. Không gửi key qua chat hoặc email. Nếu không muốn đưa key vào repository công khai, có thể dùng ô nhập key tại trình duyệt, nhưng cách này chỉ bật nhãn trên thiết bị đó, không áp dụng cho tất cả khách truy cập.

## 3. Nguồn và giới hạn

- Lớp địa danh, đường và thủy hệ: OpenStreetMap qua CARTO; giữ attribution của hai bên. Dữ liệu cộng đồng có thể thiếu hoặc chưa cập nhật đầy đủ.
- Lớp tên xã/phường: lấy thuộc tính tên từ GeoJSON địa giới tham khảo đã nạp. Tên nhãn là tên hiển thị, hình học ranh giới vẫn cần đối chiếu với nguồn có thẩm quyền trước khi dùng cho mục đích pháp lý hoặc quản lý nhà nước.
- Lớp nhãn chỉ hiển thị chữ, không vẽ ranh giới hành chính huyện.
