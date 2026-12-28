# HƯỚNG DẪN ĐƯA WEBSITE LÊN GITHUB

## A. Tạo repository

1. Đăng nhập https://github.com/.
2. Chọn **New repository**.
3. Repository name: `tay-ninh-dat-va-nuoc`.
4. Description: `Tây Ninh Đất và Nước – Bản đồ công trình, kiến thức kỹ thuật và thông tin địa phương`.
5. Chọn **Public** nếu dùng GitHub Free để bật GitHub Pages. Lưu ý: toàn bộ mã nguồn và dữ liệu trong repository sẽ công khai.
6. Không cần chọn Add README, .gitignore hoặc License vì bộ dự án đã có sẵn các tệp này.
7. Chọn **Create repository**.

## B. Đưa mã nguồn lên bằng GitHub Desktop (khuyến nghị)

1. Cài GitHub Desktop: https://desktop.github.com/ và đăng nhập.
2. Trên repository GitHub vừa tạo, chọn **Code → Open with GitHub Desktop** (hoặc trong GitHub Desktop chọn File → Clone repository).
3. Chọn thư mục lưu bản clone trên máy tính.
4. Giải nén gói dự án vào một thư mục tạm.
5. Sao chép toàn bộ nội dung bên trong thư mục `tay-ninh-dat-va-nuoc-github` vào thư mục repository đã clone; cho phép ghi đè nếu có hỏi. Đảm bảo có cả tệp ẩn `.nojekyll` và `.gitignore`.
6. Mở GitHub Desktop. Kiểm tra danh sách thay đổi, xác nhận không có tệp `.kml`, `.kmz`, `.env`, token, mật khẩu, `quan-tri-du-lieu.html`, `.bat` hoặc `.ps1`.
7. Summary: `Publish initial public website`. Chọn **Commit to main**.
8. Chọn **Push origin** để tải mã nguồn lên GitHub.

## C. Bật GitHub Pages

1. Trên repository, mở **Settings → Pages**.
2. Trong **Build and deployment**, Source chọn **Deploy from a branch**.
3. Branch chọn `main`; Folder chọn `/(root)`.
4. Nhấn **Save**.
5. Theo dõi mục Pages/Actions đến khi deployment thành công; mở URL được GitHub cung cấp.

## D. Kiểm tra sau khi xuất bản

- Trang chủ mở được.
- Mở được `ban-do-cong-trinh.html` và `chi-tiet-cong-trinh.html`.
- Logo, SVG, ảnh trong `assets/` tải được.
- Thử tìm `Trạm bơm Gò Ớt`.
- Kiểm tra bản đồ nền và lớp địa giới.
- Trên điện thoại, mở bằng HTTPS và cấp quyền vị trí để thử GPS.
- Nếu trang 404, kiểm tra `index.html` nằm ở gốc repository và Pages đang xuất bản `main`/`root`.

## E. Lưu ý quan trọng

GitHub Pages chỉ phục vụ website tĩnh; trang quản trị cục bộ hiện tại không tự đồng bộ dữ liệu giữa người dùng và không có xác thực máy chủ. Không đưa trang quản trị cục bộ lên Pages như một hệ thống quản trị trực tuyến.

GitHub nêu rõ Pages không được thiết kế như dịch vụ hosting miễn phí để vận hành website kinh doanh trực tuyến, thương mại điện tử hoặc SaaS. Nếu website được mở rộng thành hoạt động kinh doanh/kiếm tiền, cần rà soát điều khoản GitHub và cân nhắc hosting phù hợp thay vì mặc nhiên dùng GitHub Pages lâu dài.


## Cấu hình nhãn địa danh trên bản đồ

Website có thể hiển thị tên xã/phường từ GeoJSON ranh giới. Để hiển thị thêm tên đường, sông, rạch và địa danh trên nền ảnh vệ tinh, cần CARTO Basemap API key. Tạo key tại https://carto.com/basemaps/apikey/, giới hạn key theo domain GitHub Pages (ví dụ `username.github.io`), rồi đặt key vào `config.js` trong trường `CARTO_API_KEY`. Key được dùng ở phía trình duyệt nên có thể xem công khai; không coi đây là bí mật. Giữ attribution © OpenStreetMap contributors, © CARTO. Xem `HUONG-DAN-NHAN-DIA-DANH.md`.
