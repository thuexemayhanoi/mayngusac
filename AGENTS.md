# Hướng dẫn cho agent làm phim Thu Hà

## Luật
- Thu Hà mẫu B "Tí Hon" là chính; A và C chỉ là dạng biến hình. Chủ kênh có thể đổi, khi đó chỉ sửa `thuHa()` trong `kho/nguoi.js`.
- Không đưa tên người dẫn hay tên giọng vào chữ TTS đọc. Không mở đầu bằng "Xin chào, tôi là…".
- Không thêm nhân vật, logo, vũ khí của hãng khác. Không máu me. Tiếng bắn nghe như đồ chơi.
- Không commit kịch bản, giọng đã thu, phim, khóa chạy. Repo đang công khai. Ngoại lệ chủ kênh duyệt ngày 02/01/2027: 100 kịch bản Otto và bảng Excel nằm ở `otto/kich-ban/` và `otto/ke-hoach/`.
- Âm thanh chưa có người nghe duyệt thì giữ `OWNER_REVIEW`, không ghi "đạt".
- Không đăng video khi chủ kênh chưa duyệt.

## Dùng kho
| Cần | Gọi |
|---|---|
| Vũ khí | `VK[2](T)` trong `kho/vukhi.js`, số trùng số tập |
| Quái | `QU.mayden(T, S)`; `g.dong(t, 'dung' 'di' 'noi' 'danh' 'thua' 'hien')` |
| Thu Hà, hàng xóm | `thuHa(S, bộ đồ)`, `NV.banoi(T).A`, `dan1(T, i).A` |
| Động tác | `khung(a)`, `cam(a, VK[2](T), .8)`, mỗi khung hình `dien(a, 'bo', t, { m: nét mặt })` |
| Bối cảnh | `TP.qt(T)`, `CN.nuilua(T)`; `g.gio` là giờ, `g.may` là góc máy gợi ý; ánh sáng `anh(S, g.gio)` |
| Đạo cụ | `DC.mamco(T)` |
| Hiệu ứng | `const h = HU.set(T, S)`; `h.dong(t)`, dài `h.ky` giây |
| Chữ, thẻ, chuyển cảnh | `manHinh()` rồi `GD.chu_de(x, t, {...})` |
| Nhạc | `am-thanh/nhac/*.ogg`, lặp liền; danh sách `nhac.json` |
| Tiếng động | `am-thanh/tieng-dong/*.ogg`; danh sách `tieng-dong.json`, mục `lap: true` là tiếng nền lặp |
| Giọng | `giong/doc.py doc loi.json <thư mục>`; mã giọng ở `giong/giong.json` |

`T = bo(S)` là bộ dụng cụ dựng hình trong `kho/nen.js`. Tên tiếng Việt của mọi mã nằm ở `kho/ten.json`.

## Xem nhanh
`xem/index.html` cần phục vụ kèm `three` ở `/node_modules/three`.
- `?loai=vk|qu|nv|dc|tp|hu|dt&trang=0`: bảng tài sản.
- `?canh=tp:qt,cn:rung`: xem cảnh thật, mỗi giây một cảnh, Thu Hà đứng để so cỡ.
- `?mh=1`: thẻ màn hình. `?phim=demo`: phim thử 27 giây, cũng là mẫu ráp một tập (`thu/demo.js`, trộn tiếng `thu/tron.py`; cần tự tạo `thu/loi.json`, `thu/mieng.json`).

## Làm lại âm thanh
`python3 am-thanh/nhac.py [tên]`, `python3 am-thanh/tieng_dong.py [nhóm]`. Tất cả tổng hợp bằng code, không dùng mẫu thu.

## Khung dọc
Chữ nằm trong x 60–900, y 200–1530 của khổ 1080×1920. Phụ đề mặc định y 1290, cảnh toàn thân nên để y 1500.

## Otto
Phim của Otto dùng bộ riêng trong `otto/`, đọc `otto/README.md` trước. Kịch bản ở `otto/kich-ban/` được phép để công khai; bộ SEO (SRT, JPG, JSON) ở `otto/seo/` cũng vậy; giọng thu và phim thì không. Chủ kênh ra lệnh làm 100 video ngày 02/01/2027, chưa ra lệnh đăng.
