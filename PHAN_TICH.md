
# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| make_lots() | Không có | Danh sách lô thuốc mẫu |
| check_date() | Chuỗi ngày | Ngày hợp lệ hoặc báo lỗi |
| add_lot() | Mã lô, tên thuốc, hạn dùng | Thêm lô mới vào kho |
| sort_by_expiry() | Danh sách lô | Danh sách đã sắp xếp theo hạn dùng |
| next_to_sell() | Danh sách lô | Xuất lô có hạn dùng sớm nhất |
| expired() | Danh sách lô, ngày kiểm tra | Danh sách lô đã hết hạn |
| main() | Lựa chọn menu | Thực hiện chức năng tương ứng |

Một số trường hợp lỗi cần xử lý:
- Ngày sai định dạng: `Ngày phải có dạng YYYY-MM-DD hợp lệ`.
- Mã lô bị trùng: `Mã lô đã có: <mã>`.
- Mã lô hoặc tên thuốc để trống.
- Kho không còn lô để xuất: `Kho trống`.
- Nhập lựa chọn menu ngoài 1 đến 5.

## 2. Luồng chương trình

Đầu tiên, chương trình tạo danh sách lô thuốc mẫu. Sau đó hiển thị menu để người dùng chọn chức năng.

- Chọn 1: Sắp xếp và hiển thị các lô theo hạn dùng.
- Chọn 2: Nhập thông tin và thêm lô thuốc mới.
- Chọn 3: Xuất lô có hạn dùng sớm nhất.
- Chọn 4: Nhập ngày kiểm tra và tìm các lô đã hết hạn.
- Chọn 5: Hiển thị số lô còn lại và thoát chương trình.

Nếu dữ liệu nhập không hợp lệ thì chương trình thông báo lỗi và tiếp tục hiển thị menu.

## 3. So sánh ngày dạng chuỗi

Chương trình sử dụng định dạng `YYYY-MM-DD` nên có thể so sánh ngày trực tiếp bằng chuỗi.

Ví dụ: `2026-08-05` nhỏ hơn `2026-11-30`, nghĩa là ngày 05/08/2026 sớm hơn ngày 30/11/2026.

Nếu dùng định dạng `DD/MM/YYYY` thì có thể cho kết quả sai. Ví dụ `15/03/2027` đứng trước `20/01/2026` khi so sánh chuỗi, mặc dù ngày 20/01/2026 mới sớm hơn.

Vì vậy, sử dụng `YYYY-MM-DD` sẽ thuận tiện hơn khi sắp xếp và kiểm tra hạn dùng.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### Ý tưởng

Insertion Sort lấy từng phần tử từ trái sang phải rồi chèn vào đúng vị trí trong phần danh sách đã sắp xếp.

Trong bài này, ưu tiên hạn dùng tăng dần. Nếu hai lô cùng hạn thì sắp xếp theo mã lô tăng dần.

### Mô phỏng

Danh sách ban đầu: `L01, L02, L03, L04`

| Lượt | Danh sách sau khi sắp xếp |
|---|---|
| Ban đầu | L01, L02, L03, L04 |
| Lượt 1 | L02, L01, L03, L04 |
| Lượt 2 | L02, L03, L01, L04 |
| Lượt 3 | L04, L02, L03, L01 |

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách]
    B --> C[Đặt i = 1]
    C --> D{i < số phần tử?}
    D -- Có --> E[Lấy key tại vị trí i]
    E --> F[So sánh với phần tử phía trước]
    F --> G{Phần tử trước lớn hơn key?}
    G -- Có --> H[Dịch phần tử sang phải]
    H --> I[Giảm j]
    I --> G
    G -- Không --> J[Chèn key vào vị trí đúng]
    J --> K[Tăng i]
    K --> D
    D -- Không --> L([Kết thúc])
```

### Số phép so sánh

- Danh sách đã sắp xếp: khoảng n - 1 phép so sánh.
- Danh sách gần sắp xếp: số phép so sánh ít, chỉ cần dịch chuyển phần tử sai vị trí.
- Danh sách đảo ngược: n(n - 1)/2 phép so sánh.

Với trường hợp 3.001 lô trong đề, có 3.000 lô đã sắp xếp và thêm một lô có hạn dùng sớm nhất vào cuối. Số phép so sánh là:

`2.999 + 3.000 = 5.999`

Qua bài này, em thấy Insertion Sort phù hợp với danh sách gần được sắp xếp vì không cần dịch chuyển quá nhiều phần tử.
