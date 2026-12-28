from pathlib import Path
import re, zipfile, shutil, os
root=Path('/mnt/data/tnwn_work')
font_link='''<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">\n'''
brand_tpl='''<a class="brand brand-lockup" href="{href}" aria-label="Tây Ninh Đất và Nước"><img class="brand-symbol" src="icon.svg" alt=""><span class="brand-copy"><span class="brand-top">TÂY NINH</span><strong class="brand-main">ĐẤT VÀ NƯỚC</strong><small class="brand-tagline">Khám phá vùng đất – Kết nối nguồn nước</small></span></a>'''
brand_css='''\n/* Brand wordmark: Roboto */\n.brand-lockup{display:inline-flex;align-items:center;gap:11px;min-width:0;max-width:100%;text-decoration:none!important;color:inherit}\n.brand-lockup .brand-symbol{display:block!important;width:58px!important;height:58px!important;max-width:none!important;flex:0 0 58px;object-fit:contain}\n.brand-lockup .brand-copy{display:flex;flex-direction:column;min-width:0;line-height:1.02;font-family:Roboto,Arial,sans-serif}\n.brand-lockup .brand-top{font-size:15px;font-weight:800;letter-spacing:.075em;color:#173D53;line-height:1.15}\n.brand-lockup .brand-main{display:block;font-size:clamp(21px,2.35vw,30px);font-weight:900;letter-spacing:.005em;color:#08764D;white-space:nowrap;line-height:1.05}\n.brand-lockup .brand-tagline{display:block;margin-top:4px;color:#244E6A;font-size:10px;font-weight:600;letter-spacing:.01em;line-height:1.2}\n@media(max-width:650px){.brand-lockup{gap:8px}.brand-lockup .brand-symbol{width:48px!important;height:48px!important;flex-basis:48px}.brand-lockup .brand-top{font-size:12px}.brand-lockup .brand-main{font-size:clamp(17px,5vw,22px)}.brand-lockup .brand-tagline{font-size:9px}}\n'''
nav_css='''\n/* Navigation: show every function; wrap instead of horizontal scrolling */\n.nav-inner{display:flex!important;flex-wrap:wrap!important;align-items:center!important;justify-content:center!important;gap:5px 7px!important;min-height:0!important;height:auto!important;overflow:visible!important;overflow-x:visible!important;white-space:normal!important;padding:7px 0!important}\n.nav-inner>a{display:inline-flex!important;align-items:center;justify-content:center;text-align:center;white-space:normal!important;line-height:1.25;padding:9px 11px!important;min-height:36px;border-radius:9px;flex:0 1 auto}\n.navin{display:flex!important;flex-wrap:wrap!important;align-items:center!important;justify-content:center!important;gap:5px 18px!important;min-height:0!important;height:auto!important;overflow:visible!important;overflow-x:visible!important;white-space:normal!important;padding:7px 0!important}\n.navin>a{display:inline-flex;align-items:center;justify-content:center;white-space:normal!important;text-align:center;line-height:1.25;padding:8px 3px}\n@media(max-width:760px){.nav-inner>a{flex:1 1 calc(50% - 8px);padding:9px 7px!important;font-size:12px!important}.navin>a{padding:8px 5px}}\n@media(max-width:380px){.nav-inner>a{flex-basis:100%}}\n/* No horizontal scroll on navigation containers */\n.nav-inner,.navin{scrollbar-width:none}\n.nav-inner::-webkit-scrollbar,.navin::-webkit-scrollbar{display:none}\n'''
map_nav_css='''\n/* Map page navigation: responsive wrapping, no horizontal scroller */\n.nav{height:auto!important;min-height:45px;display:flex!important;align-items:center;justify-content:center;flex-wrap:wrap;padding:5px 14px!important;gap:4px 18px!important;overflow:visible!important}\n.nav>a{display:inline-flex;align-items:center;justify-content:center;text-align:center;white-space:normal;line-height:1.25;padding:8px 7px}\n@media(max-width:540px){.nav>a{flex:1 1 calc(50% - 8px);font-size:12px}}\n'''
# update svg font reference for any standalone usage
svg=root/'logo.svg'
if svg.exists():
    s=svg.read_text()
    s=s.replace('font-family="Arial, \'DejaVu Sans\', sans-serif"','font-family="Roboto, Arial, sans-serif"')
    svg.write_text(s)

# helper add font link and append overrides to style block
files=['index.html','ban-do-cong-trinh.html','chi-tiet-cong-trinh.html','van-ban-phap-luat.html','gioi-thieu.html','brand-guide.html']
for fn in files:
    p=root/fn
    s=p.read_text()
    if 'fonts.googleapis.com/css2?family=Roboto' not in s:
        # insert right before first stylesheet/style for head
        pos=s.lower().find('<style>')
        if pos<0: pos=s.lower().find('</head>')
        s=s[:pos]+font_link+s[pos:]
    # replace logo usage in relevant header anchors
    if fn=='index.html':
        old='<a class="brand" href="#top" aria-label="Tây Ninh Đất và Nước"><img src="logo.svg" alt="Tây Ninh Đất và Nước – Khám phá vùng đất, kết nối nguồn nước"></a>'
        s=s.replace(old,brand_tpl.format(href='#top'))
        # Include title in page meta maybe already
        overrides=brand_css+nav_css
    elif fn=='ban-do-cong-trinh.html':
        old='<a class="brand" href="index.html"><img src="logo.svg" alt="Tây Ninh Đất và Nước"></a>'
        s=s.replace(old,brand_tpl.format(href='index.html'))
        overrides=brand_css+map_nav_css
    elif fn=='chi-tiet-cong-trinh.html':
        old='<a class="brand" href="index.html"><img src="logo.svg" alt="Tây Ninh Đất và Nước"></a>'
        s=s.replace(old,brand_tpl.format(href='index.html'))
        overrides=brand_css+nav_css
    elif fn=='van-ban-phap-luat.html':
        old='<a class="brand" href="index.html" aria-label="Tây Ninh Đất và Nước"><img src="logo.svg" alt="Tây Ninh Đất và Nước"></a>'
        s=s.replace(old,brand_tpl.format(href='index.html'))
        overrides=brand_css+nav_css
    elif fn=='gioi-thieu.html':
        old='<a href="index.html" aria-label="Về trang chủ"><img class="logo" src="logo.svg" alt="Tây Ninh Đất và Nước"></a>'
        new=brand_tpl.format(href='index.html')
        s=s.replace(old,new)
        overrides=brand_css
    elif fn=='brand-guide.html':
        # Swap the displayed full logo image for HTML wordmark in guide preview
        old='<img src="logo.svg" alt="Logo Tây Ninh Đất và Nước">'
        guide_brand='''<div class="brand-lockup" aria-label="Tây Ninh Đất và Nước"><img class="brand-symbol" src="icon.svg" alt=""><span class="brand-copy"><span class="brand-top">TÂY NINH</span><strong class="brand-main">ĐẤT VÀ NƯỚC</strong><small class="brand-tagline">Khám phá vùng đất – Kết nối nguồn nước</small></span></div>'''
        s=s.replace(old,guide_brand)
        overrides=brand_css
    # Make main body typography Roboto? heading only is Roboto. Leave normal body font untouched.
    idx=s.rfind('</style>')
    if idx!=-1:
        s=s[:idx]+overrides+'\n'+s[idx:]
    p.write_text(s)

# update README and changelog
readme=root/'README.md'
if readme.exists():
    s=readme.read_text()
    note='''\n## Cập nhật giao diện\n- Wordmark tiêu đề đầu trang dùng font Roboto, hiển thị chữ đầy đủ “TÂY NINH ĐẤT VÀ NƯỚC”.\n- Thanh điều hướng tự xuống dòng theo chiều rộng màn hình; không dùng thanh cuộn ngang.\n'''
    if 'Wordmark tiêu đề đầu trang dùng font Roboto' not in s: readme.write_text(s+note)
(root/'CAP-NHAT-GIAO-DIEN-ROBOTO-VA-THANH-DIEU-HUONG.txt').write_text('''TÂY NINH ĐẤT VÀ NƯỚC – CẬP NHẬT GIAO DIỆN\n\n1. Đổi phần chữ thương hiệu ở đầu trang sang Roboto, hiển thị bằng HTML để bảo đảm font được tải từ Google Fonts.\n2. Giữ nguyên biểu tượng núi, mặt trời và dòng nước.\n3. Thanh điều hướng trên trang chủ, bản đồ, chi tiết công trình và thư viện pháp luật được phép tự xuống dòng.\n4. Loại bỏ cuộn ngang trên thanh điều hướng; trên màn hình nhỏ, các mục chia thành hai cột hoặc tự xuống một cột khi quá hẹp.\n5. Không thay đổi dữ liệu bản đồ, danh mục 12 văn bản pháp luật hay các liên kết nguồn hiện có.\n\nLưu ý: Font Roboto được tải từ Google Fonts khi thiết bị có kết nối Internet. Nếu CDN không truy cập được, hệ thống dùng Arial làm font dự phòng.\n''')

# Basic validations
for fn in files:
    s=(root/fn).read_text()
    if fn!='brand-guide.html':
        assert 'ĐẤT VÀ NƯỚC</strong>' in s or 'ĐẤT VÀ NƯỚC</strong>' in s, f'brand wordmark missing {fn}'
    # No legacy horizontal nav overflow declaration remains effective; overrides should be present
    assert 'overflow:visible!important' in s or fn in ('gioi-thieu.html','brand-guide.html'), f'nav override missing {fn}'
assert 'Roboto' in (root/'logo.svg').read_text()

# Build zip preserving root-level repository structure
out=Path('/mnt/data/tay-ninh-dat-va-nuoc-cap-nhat-roboto-thanh-dieu-huong.zip')
if out.exists(): out.unlink()
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    for p in sorted(root.rglob('*')):
        if p.is_file():
            z.write(p,p.relative_to(root).as_posix())
print('Created',out,'bytes',out.stat().st_size)
print('Files',sum(1 for p in root.rglob('*') if p.is_file()))
