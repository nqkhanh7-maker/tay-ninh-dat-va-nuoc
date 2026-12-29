# TÂY NINH ĐẤT VÀ NƯỚC

**Khám phá vùng đất – Kết nối nguồn nước**

Website thông tin độc lập về bản đồ công trình thủy lợi, kiến thức kỹ thuật và thông tin địa phương Tây Ninh. Đây không phải cổng thông tin hoặc website chính thức của bất kỳ cơ quan nhà nước nào.

## Nội dung trong repository

- `index.html`: trang chủ, hiển thị đồng hồ giờ Việt Nam và ngày âm lịch hiện tại.
- `lich.html`: lịch tháng dương lịch, đồng hồ thời gian thực và ngày âm lịch Việt Nam (UTC+7).
- `assets/lunar-calendar.js`: thuật toán chuyển đổi ngày dương sang ngày âm Việt Nam, chạy hoàn toàn trên trình duyệt.
- `gioi-thieu.html`: giới thiệu mục đích, nội dung, nguyên tắc thông tin và email liên hệ.
- `ban-do-cong-trinh.html`: bản đồ tra cứu, GPS, tìm công trình lân cận, nhãn xã/phường và lớp địa danh/đường sá.
- `config.js`: cấu hình công khai; đặt CARTO Basemap API key đã giới hạn domain để tất cả khách truy cập thấy địa danh nền.
- `HUONG-DAN-NHAN-DIA-DANH.md`: hướng dẫn bật nhãn xã/phường và địa danh.
- `chi-tiet-cong-trinh.html`: trang hồ sơ chi tiết đối tượng.
- `brand-guide.html`: hướng dẫn nhận diện thương hiệu.
- `data/cong-trinh-thuy-loi.geojson`: bản dữ liệu không gian đã được chủ dự án cho phép công khai.
- `assets/`, `logo.*`, `icon.*`: hình ảnh và nhận diện.

## Chạy thử trên máy tính

Có thể mở `index.html` trực tiếp để xem các phần tĩnh. Để dùng GPS, nên chạy website qua máy chủ cục bộ hoặc HTTPS. Một số trình duyệt chỉ cho phép Geolocation trong secure context.

## Xuất bản bằng GitHub Pages

1. Tạo repository tên `tay-ninh-dat-va-nuoc`.
2. Đưa toàn bộ nội dung thư mục này lên nhánh `main` ở thư mục gốc.
3. Vào **Settings → Pages**.
4. Chọn **Deploy from a branch**, Branch `main`, Folder `/(root)`, rồi Save.
5. Chờ GitHub hoàn tất deployment; địa chỉ thường có dạng `https://<username>.github.io/tay-ninh-dat-va-nuoc/`.

## Dữ liệu và giới hạn sử dụng

Dữ liệu công trình được chuyển đổi từ tệp KML do chủ dự án cung cấp và được chủ dự án xác nhận có thể công khai. Thông tin nhận dạng theo tên/thư mục là gợi ý, không thay thế xác minh thực địa hoặc hồ sơ quản lý chính thức. Không sử dụng bản đồ làm căn cứ pháp lý, thiết kế, vận hành hoặc quản lý tài sản.

Lớp ranh giới xã/phường được tải từ nguồn dữ liệu bên ngoài theo giấy phép và thông tin ghi công hiển thị trên bản đồ; cần kiểm tra phiên bản và đối chiếu nguồn có thẩm quyền khi dùng cho mục đích chính thức.

Lớp bản đồ nền (Esri), thư viện Leaflet và dữ liệu ranh giới bên ngoài có điều khoản sử dụng riêng. Việc xuất bản website không đồng nghĩa được miễn trừ các điều khoản đó.

## Bảo mật và quyền riêng tư

- Không đưa mật khẩu, token, khóa API hoặc hồ sơ nội bộ lên repository.
- Trang quản trị cục bộ, tệp `.bat`/`.ps1` và KML/KMZ nguồn không được đưa vào bản website công khai này.
- Tính năng GPS chỉ nên yêu cầu vị trí sau thao tác chủ động của người dùng; bản đồ xử lý tọa độ trên trình duyệt theo thiết kế hiện tại.

## Quyền sử dụng

Repository này chưa kèm giấy phép mở. Không mặc nhiên hiểu rằng người khác được quyền sao chép, tái sử dụng thương hiệu, nội dung hoặc dữ liệu chỉ vì repository được công khai. Các nguồn dữ liệu/thư viện bên thứ ba vẫn theo giấy phép riêng.

## Liên hệ

Email góp ý và bổ sung thông tin: **nqkhanh7@gmail.com**.

## Văn bản pháp luật công khai

Danh mục tra cứu văn bản pháp luật về thủy lợi được trình bày tại [`van-ban-phap-luat.html`](van-ban-phap-luat.html), gồm Luật, nghị định, thông tư của Trung ương và các quyết định quy phạm pháp luật của tỉnh Tây Ninh. Văn bản Trung ương được liên kết tới PDF/trang thông tin trên Cổng Thông tin điện tử Chính phủ; văn bản của tỉnh được liên kết trực tiếp tới Công báo tỉnh Tây Ninh. Danh mục hiện có 12 văn bản, gồm 01 Luật, 05 Nghị định, 01 Thông tư, 04 Quyết định và 01 Nghị quyết của tỉnh Tây Ninh.

Danh mục này là tập hợp liên kết tham khảo, không phải cơ sở dữ liệu pháp luật hợp nhất. Người sử dụng cần kiểm tra tình trạng hiệu lực, văn bản sửa đổi, bổ sung hoặc thay thế tại thời điểm áp dụng.

## Cập nhật giao diện
- Wordmark tiêu đề đầu trang dùng font Roboto, hiển thị chữ đầy đủ “TÂY NINH ĐẤT VÀ NƯỚC”.
- Thanh điều hướng tự xuống dòng theo chiều rộng màn hình; không dùng thanh cuộn ngang.


## Bài viết đã đăng

- [Từ đại công trường Thủy điện Trị An mở rộng đến bài toán chuẩn bị đầu tư các công trình thủy lợi cấp bách tại Tây Ninh](bai-viet-tri-an-mo-rong.html) – Nguyễn Quốc Khánh, năm 2026.

## Lịch và ngày giờ

Website có trang `lich.html` hiển thị thời gian thực theo múi giờ `Asia/Ho_Chi_Minh` (UTC+7), lịch tháng dương và ngày âm Việt Nam tương ứng. Lịch âm được tính trên trình duyệt, không cần API hoặc máy chủ ngoài; hiện chưa tích hợp ngày lễ, sự kiện.


## Bài viết

- `bai-viet-tri-an-mo-rong.html`: bài viết Trị An mở rộng; nội dung và 03 hình ảnh được lấy từ tệp DOCX do tác giả cung cấp. Ảnh thứ hai được dùng làm ảnh đại diện trên trang chủ.
- Ảnh bài viết: `assets/bai-viet/tri-an-mo-rong/image1.png`, `image2.png`, `image3.png`.


## Giao diện cập nhật – 29/12/2026

- Tham khảo phong cách cổng thông tin chuyên ngành: nền trắng/xám sáng, xanh lam đậm, điểm nhấn vàng cam, khối tin rõ ràng.
- Thanh điều hướng thống nhất 10 mục, nằm trên một hàng; trên màn hình nhỏ chuyển sang biểu tượng để không cuộn ngang.
- Đã gỡ mục điều hướng riêng “Xây dựng và bảo trì”; nội dung này được gộp trong “Kiến thức thủy lợi”.
- Mục “Bài viết tiêu biểu” chỉ giữ bài viết về Thủy điện Trị An đã đăng tải.

## Sổ tay kiến thức kỹ thuật
- Trang giới thiệu và xem tài liệu: `so-tay-kien-thuc-ky-thuat.html`.
- PDF gốc: `assets/tai-lieu/so-tay-huong-dan-hoan-chinh-mat-ruong-kenh-muong-noi-dong-dbs-h.pdf`.
- Tài liệu hướng dẫn cho vùng Đồng bằng sông Hồng; các vùng khác chỉ tham khảo khi có đặc điểm tương tự và cần đối chiếu điều kiện địa phương.
