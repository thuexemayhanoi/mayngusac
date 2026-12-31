# Xưởng ráp tập

Mỗi tập là một file chữ `tap/<số>/kb.txt` (thư mục `tap/` không commit). Máy tự đọc giọng, dựng cảnh, trộn tiếng, làm phụ đề và ảnh bìa.

```
python3 phim/bien.py tap/002 --nhap      # biên dịch, chưa cần giọng → phim.json, loi.json, phu-de.srt
xem/index.html?tap=002                   # xem; &from= &to= vẽ một khúc, &bia=1 vẽ ảnh bìa
bash phim/may.sh mnc-002                 # làm trọn tập (giọng → trộn → vẽ → ghép → tự kiểm)
```

## Kịch bản
Đầu file: `tap:`, `ten:` (tên vũ khí), `bia: DÒNG 1 | DÒNG 2` (3–4 từ). Sau đó là các cảnh.

| Dòng | Nghĩa |
|---|---|
| `# qt gio=dem cc=1 nhac=rinh1:.5` | cảnh mới: bối cảnh, giờ, kiểu chuyển cảnh, nhạc |
| `KE: …` `HA: …` `QUAI@mayden: …` | một câu = một nhịp. KE là lời dẫn của Thu Hà; `@id` là ai nhép miệng |
| `- 1.5` | nhịp im lặng |
| `a ha x,z,r[,y,cỡ] động_tác vk=2:.85 mat=vui` | người; thêm `~` là trượt dần tới chỗ mới trong nhịp đó; `xa` là ẩn |
| `q mayden x,y,z,cỡ[,r] di` | quái: dung di noi danh thua hien |
| `d mamco x,y,z,cỡ[,rx,ry,rz]` | đạo cụ, hoặc `vk2` là vũ khí đặt rời |
| `dam 4 x,z,rộng dam_reo tu=3` | đám đông |
| `f set x,y,z,cỡ +.7 het` | hiệu ứng, bắt đầu sau .7 giây của nhịp |
| `s bua-vung +.4 .5` | tiếng động, độ lớn |
| `c nhom ha mayden` / `mat` `can` `vua` `thap` `cao` `rong` `tay` | góc máy; đổi góc = cắt cảnh |
| `t luat …` `t no ẦM!` `t hoi …` `t sao …` `t dangky` `t vk` | thẻ chữ, dấu cách viết `_` |
| `r 1 +.7` · `t chop +.7` | rung máy · chớp trắng |
| `#! qt` … | cảnh dựng riêng cho ảnh bìa, góc `c bia` |

Mã tiếng nói nằm ở đầu `phim/bien.py`. Tập nào ngắn hơn 2:31 hay dài hơn 2:54 thì máy tự nới hoặc siết quãng nghỉ.
