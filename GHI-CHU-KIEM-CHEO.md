# Ghi chú kiểm chéo — Baccarat Rouge 540: Write the Home Recipe

Kèo: `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`
($2, 0 phí, đóng 13/12/2026 19:10 VN, blind 1 11/12 19:16).
Link: https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670

## Đề bài

Một công thức ngắn, 1–1000 ký tự, làm lại mùi Baccarat Rouge 540 tại nhà
từ các note công khai: tầng đầu saffron/jasmine; tầng giữa
amberwood/ambergris; tầng cuối fir balsam, cedar, sugar cane, ambroxan,
oakmoss. Cần: nguyên liệu + chỗ mua, tỉ lệ giọt/ml, thứ tự pha, pha loãng
tới nồng độ dùng được, thời gian ủ, cách dùng/bảo quản. Công thức lấy cảm
hứng, KHÔNG sao chép công thức thương mại.

## Công thức chốt (bản chuẩn Codex, dùng nguyên văn)

> For a 10 mL spray, buy alcohol-soluble perfume accords for the named notes, plus 10% ambroxan in ethanol and perfumer's alcohol, from a perfumery supplier. Check the supplier's skin-use limits for the finished blend. With a finely marked 1 mL syringe, measure in mL into a glass spray bottle: 0.55 ambroxan solution, 0.10 fir balsam, 0.10 cedar, 0.20 sugar cane and 0.05 oakmoss. Swirl in 0.25 amberwood and 0.10 ambergris, then 0.10 saffron and 0.05 jasmine. Add 8.50 mL perfumer's alcohol for a 15% blend by volume. Cap and shake. Age three weeks in a cool, dark cupboard. Try one spray on a wrist and store capped in the cupboard.

Số ký tự Nâu đếm độc lập bằng Python (không tính newline cuối): **633**.
ASCII thuần, 1 đoạn liền, không newline cuối.
Dự phòng (chỉ dùng nếu bản chốt trượt tự kiểm): #4 (632 ký tự),
#3 (633 ký tự) — xem file Codex
`~/workspace/make-fun-keo/codex-ban-chuan/2026-12-10/baccarat-recipe-codex.txt`.

## Kiểm số học

Thành phần: 0.55 + 0.10 + 0.10 + 0.20 + 0.05 + 0.25 + 0.10 + 0.10 + 0.05
= **1.50 mL**. Cồn: 8.50 mL. Tổng: 1.50 + 8.50 = **10.00 mL**.
Nồng độ: 1.50 / 10.00 = **15%** — khớp con số ghi trong bài.

## Cách tự kiểm

```sh
MAKEFUN_OUTPUT_DIR=/tmp/baccarat-recipe-20261210-test python3 main.py
```

Chạy 2 lần ở 2 thư mục test khác nhau, so 2 file ra giống hệt từng byte,
sha256 khớp công thức chốt, độ dài 633. Kiểm lại tổng số học như trên.

Lưu ý: `main.py` ghi file ra KHÔNG thêm newline cuối — file ra phải đúng
từng byte công thức chốt (633 byte, không newline cuối). `entry.txt`
trong repo cũng không có newline cuối.
