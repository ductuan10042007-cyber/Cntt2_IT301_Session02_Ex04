# PHÂN TÍCH IT301 – SESSION01 – EX04

## 1. Phân tích lỗi

### 1.1. Lỗi trong hàm top_prices

Mã cũ sử dụng:

```python
prices.sort(reverse=True)
```

Phương thức `sort()` sắp xếp trực tiếp list ban đầu. Vì vậy, thứ tự giá niêm yết của gian hàng bị thay đổi sau khi gọi hàm.

Cách sửa:

```python
ranked = sorted(prices, reverse=True)
return ranked[:k]
```

`sorted()` tạo một list mới đã được sắp xếp giảm dần, không thay đổi list `prices`.

Bộ nhớ phụ của hàm sau khi sửa là O(n), vì `sorted()` cần tạo list mới chứa n phần tử trước khi lấy k giá cao nhất.

### 1.2. Nếu gán kết quả của sort() vào ranked

Nếu viết:

```python
ranked = prices.sort(reverse=True)
return ranked[:k]
```

Chương trình sẽ gặp lỗi `TypeError: 'NoneType' object is not subscriptable`.

Nguyên nhân là `list.sort()` sắp xếp tại chỗ và trả về `None`, không trả về list đã sắp xếp. Vì vậy, `ranked` nhận giá trị `None`, không thể dùng lát cắt `ranked[:k]`.

### 1.3. Lỗi trong hàm average_price

Mã cũ sử dụng:

```python
copy = prices[:]
```

Lát cắt `prices[:]` tạo một list mới chứa toàn bộ phần tử của list ban đầu.

Với gian hàng có 100.000 sản phẩm, câu lệnh này tạo thêm một list gồm 100.000 phần tử.

Hàm không cần bản sao vì chỉ đọc giá để tính tổng, không thay đổi dữ liệu. Có thể duyệt trực tiếp `prices`.

- Trước khi sửa: bộ nhớ phụ O(n).
- Sau khi sửa: bộ nhớ phụ O(1), chỉ sử dụng các biến `total` và các biến đơn cần thiết.

### 1.4. Vì sao average_price([]) gây lỗi?

Mã cũ thực hiện:

```python
return total / len(copy)
```

Khi danh sách rỗng:

- `total = 0`.
- `len(copy) = 0`.
- Chương trình thực hiện phép chia `0 / 0`.

Python không cho phép chia cho 0 nên phát sinh `ZeroDivisionError`.

Cách sửa là kiểm tra danh sách rỗng trước khi tính trung bình:

```python
if len(prices) == 0:
    return None
```

Nếu danh sách có phần tử, duyệt trực tiếp để tính tổng rồi chia cho số phần tử.

### 1.5. Lỗi trong hàm cheapest_after_discount

Mã cũ sử dụng:

```python
discounted = prices
```

`discounted` và `prices` không phải hai list khác nhau. Đây là hai tên cùng tham chiếu đến một list.

Vì vậy, khi sửa phần tử thông qua `discounted`, dữ liệu trong `prices` cũng bị thay đổi.

Lệnh gây giảm giá trực tiếp trên giá niêm yết là:

```python
discounted[i] = discounted[i] * (100 - percent) // 100
```

Cách sửa là duyệt trực tiếp từng giá, tính giá sau giảm bằng một biến tạm và chỉ lưu lại giá thấp nhất. Không gán giá mới vào list ban đầu.

```python
cheapest = None

for p in prices:
    discounted = p * (100 - percent) // 100

    if cheapest is None or discounted < cheapest:
        cheapest = discounted

return cheapest
```

Hàm không cần tạo list giá sau giảm vì mục tiêu chỉ là tìm giá nhỏ nhất. Có thể tính từng giá rồi so sánh ngay với kết quả hiện tại.

Bộ nhớ phụ của cách sửa là O(1).

Nếu gian hàng chưa có sản phẩm, hàm trả về `None` vì không tồn tại giá thấp nhất.

## 2. Bảng độ phức tạp sau khi sửa

Gọi n là số sản phẩm trong gian hàng.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `top_prices(prices, k)` | O(n log n) | O(n) |
| `average_price(prices)` | O(n) | O(1) |
| `cheapest_after_discount(prices, percent)` | O(n) | O(1) |

### Giải thích

**top_prices:**

- `sorted()` sắp xếp n phần tử, có độ phức tạp O(n log n).
- Lấy k phần tử bằng lát cắt có chi phí O(k).
- Tổng thể là O(n log n).
- `sorted()` tạo list mới nên bộ nhớ phụ là O(n).

**average_price:**

- Duyệt qua n phần tử đúng một lần để tính tổng.
- Chỉ sử dụng biến `total` và độ dài list.
- Thời gian O(n), bộ nhớ phụ O(1).

**cheapest_after_discount:**

- Duyệt qua n phần tử đúng một lần.
- Mỗi lượt chỉ tính giá giảm và so sánh với giá thấp nhất hiện tại.
- Không tạo list mới.
- Thời gian O(n), bộ nhớ phụ O(1).

## 3. Kết luận

Mã cũ có ba vấn đề chính:

1. `sort()` làm thay đổi thứ tự giá niêm yết.
2. `prices[:]` tạo bản sao không cần thiết, làm tăng bộ nhớ phụ.
3. `discounted = prices` chỉ tạo thêm tên tham chiếu đến cùng list, khiến phép gán giá giảm làm thay đổi dữ liệu gốc.

Ngoài ra, `average_price()` chưa xử lý danh sách rỗng nên phát sinh lỗi chia cho 0.

Sau khi sửa:

- `top_prices()` dùng `sorted()` để giữ nguyên thứ tự list ban đầu.
- `average_price()` duyệt trực tiếp list và trả về `None` khi list rỗng.
- `cheapest_after_discount()` tính và so sánh từng giá bằng biến đơn, không sửa list và không tạo list mới.

Như vậy, cả ba hàm đều giữ nguyên giá niêm yết của gian hàng. Hai hàm `average_price()` và `cheapest_after_discount()` chỉ sử dụng bộ nhớ phụ O(1).