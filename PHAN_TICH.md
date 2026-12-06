# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | str | Nếu lựa chọn 1: hiển thị mọi hộ kèm kwh và tiền. Lựa chọn 2: Hiển thị từng bậc và số tiền tương ứng | 0kwh -> Không dùng điện |
| 2 | str | in `Đã ghi <mã>: <kWh> kWh, <tiền>` | mã không có, chỉ số không phải số nguyên không âm, chỉ số mới nhỏ hơn chỉ số cũ, thông báo trong docstring của update_reading, còn dữ liệu giữ nguyên |
| 3 | list | tổng tiền cả tổ | |
| 4 | list | Hộ dùng có số điện cao nhất | |
| 5 | str | Hiển thị thông báo thoát thành công |  |


## 2. Bốn hàm đệ quy
 
| Hàm | Trường hợp cơ sở | Bước đệ quy / phần ghép | Vì sao dừng |
|---|---|---|---|
| `bill(kwh, tiers)` | `kwh <= 0` hoặc hết bậc → `0` | bậc đầy (`kwh > limit`): `limit * price + bill(kwh - limit, tiers[1:])`. Bậc chứa đủ (`kwh <= limit` hoặc bậc cuối `None`): trả luôn `kwh * price` | mỗi lần gọi bỏ 1 bậc (`tiers` ngắn đi 1) và `kwh` giảm đi `limit`; bậc chứa đủ thì không gọi tiếp |
| `breakdown(kwh, tiers, level)` | `kwh <= 0` hoặc hết bậc → `[]` | bậc đầy: `[(level, limit, limit * price)] + breakdown(kwh - limit, tiers[1:], level + 1)`. Bậc chứa đủ: `[(level, kwh, kwh * price)]` | như `bill` |
| `total_bill(customers, tiers)` | list rỗng → `0` | tiền hộ đầu + `total_bill(customers[1:], tiers)` | mỗi lần bỏ 1 hộ |
| `top_user(customers)` | rỗng → `None`; 1 hộ → chính hộ đó | so hộ đầu với `top_user(customers[1:])`, dùng `>=` để hòa thì hộ đầu thắng | mỗi lần bỏ 1 hộ |
 
Trong đó `limit, price = tiers[0]` là số kWh tối đa và đơn giá của bậc đầu.
 
## 3. Chạy tay `bill(230, TIERS)`
 
Đi xuống:
 
```
bill(230): bậc đầu limit=50  → đầy     → 50×1893 + bill(180)
  bill(180): limit=50  → đầy     → 50×1956 + bill(130)
    bill(130): limit=100 → đầy     → 100×2271 + bill(30)
      bill(30): limit=100 → chứa đủ → trả luôn 30×2860 = 85.800
```
 
Quay lên:
 
| Lời gọi | Tính | Trả về |
|---|---|---|
| `bill(30, ...)` | bậc chứa đủ: `30 × 2860` | `85.800` |
| `bill(130, ...)` | `100 × 2271 + 85.800` | `312.900` |
| `bill(180, ...)` | `50 × 1956 + 312.900` | `410.700` |
| `bill(230, ...)` | `50 × 1893 + 410.700` | `505.350` |

## 4. Độ sâu đệ quy

    - bill phụ thuộc số bậc, không phụ thuộc số kWh. Mỗi tầng xử lý một bậc, bảng có 6 bậc nên sâu tối đa 6 tầng, kể cả 100.000 kWh (đã thử).
    - Tổ 2.000 hộ: độ sâu vượt giới hạn mặc định của Python (1000) → RecursionError (đã thử). Cách xử lý: (a) chia đôi list, tính nửa trái và nửa phải rồi cộng, độ sâu chỉ cỡ log₂ n (khoảng 11 tầng cho 2.000 hộ; đã thử cả 100.000 hộ); (b) tăng sys.setrecursionlimit, không khuyến khích vì có nguy cơ tràn ngăn xếp; (c) dùng vòng lặp khi dữ liệu rất lớn. Ngoài ra customers[1:] sao chép list ở mỗi tầng nên tổng chi phí O(n²) về sao chép.
    - total_bill phụ thuộc số hộ n: bỏ 1 hộ mỗi tầng nên sâu n + 1. Với 400 hộ vẫn chạy được.
    - top_user cũng sâu n như total_bill, nên cùng giới hạn.