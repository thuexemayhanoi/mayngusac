# Otto và thị trấn Wonky Bay

Bộ tài sản cho loạt Short tiếng Anh của kênh WonderToon. Dựng 100% bằng code (three.js và numpy), không dùng mẫu thu, mô hình tải về hay nhân vật của hãng khác.

| Loại | Số món | Gọi bằng |
|---|---|---|
| Người có tên và nhân vật lạ | 76 | `lam('mayor')` trong `dan.js`, `LC.zorbl()` trong `linh.js`, `gulp({})` |
| Người qua đường | 24 | `qua(0)` đến `qua(23)` trong `dan.js` |
| Nơi quay | 76 | `NGOAI.bencang(S)` trong `noi1.js`, `TRONG.xuong(S)` trong `noi2.js` |
| Toàn cảnh thị trấn | | `TOANCANH.wonkybay(S)` |
| Đồ vật hỏng | 100 | `VAT.h001()` trong `vat.js` |
| Món cứu nguy | 100 | `CUU.c001()` trong `cuu.js` |
| Hiệu ứng | 52 | `const g = FX.mua(); g.cap(giây)` trong `hieu.js` |
| Động tác, trò của Gulp | 48 + 8 | `const A = dung(lam('otto'), 'dt02'); S.add(A.W); A.cap(giây)` trong `dien.js` |
| Nét mặt | 16 | `R.net(...NM.nm12)`; đồ vật dùng `netVat(g, 'nm12')` |
| Nhạc nền | 24 | `am/nhac/nhac01.ogg` |
| Tiếng động | 60 | `am/tieng/sfx01.ogg` |

Tên tiếng Việt của mọi mã nằm ở `ten.json`. Ảnh xem trước nằm ở `bang/`.

- Hình: đã xem từng bảng (QA_PASS). Âm thanh: đã đo máy, chờ chủ kênh nghe (OWNER_REVIEW).
- Hiệu ứng và động tác tính theo giây, nên render khung nào trước cũng ra đúng hình.
- Mỗi nơi quay trả về `{may, nhin, goc, den}`. Nhân vật diễn trong khoảng x −1,6 đến 1,6, z −0,5 đến 2, khung 9:16.

## Kịch bản
`kich-ban/` có đủ 100 tập, `ke-hoach/` có bảng Excel. Đọc [`kich-ban/README.md`](kich-ban/README.md) trước khi dựng.

## Xem nhanh
Cần `three` bản 0.170 ở `otto/node_modules/three`, Playwright và font Comic Relief (OFL).

```sh
mkdir -p ra
python3 bang.py vat h083,h001 2 300 6 1.1 ra/vat.png       # loại, mã, số cột, cỡ ô, số lượt mẫu, tỷ lệ
TRANG=bangc python3 bang.py noi bencang 1 400 6 1.78 ra/noi.png
python3 clip.py ct1 3 15 ra/dong-tac.mp4                   # xem chuyển động
python3 am/nhac_otto.py 1 ; python3 am/tieng_otto.py 1     # làm lại âm thanh, chạy trong thư mục am/
```

## Luật
- Không để giọng thu hay phim ở đây khi repo còn công khai. Kịch bản và bảng Excel được chủ kênh cho phép ngày 02/01/2027.
- Chủ kênh ra lệnh làm đủ 100 video ngày 02/01/2027. Phim gửi riêng cho chủ kênh, không để trong repo. Phụ đề, ảnh bìa và JSON SEO nằm ở [`seo/`](seo/README.md).
- Không đưa tên người dẫn hay tên giọng vào chữ TTS đọc.
- Cách sửa đồ trong phim luôn vô lý, không dạy sửa điện, ga, phanh thật.
- Không đăng video khi chủ kênh chưa duyệt.
