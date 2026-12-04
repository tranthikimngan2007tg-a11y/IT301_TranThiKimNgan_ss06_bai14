# Phân tích: hiện hoạt động mới nhất trước

## 1. Phân tích Input / Output

Quy ước: `events` là list các chuỗi sự kiện, được lưu từ cũ đến mới. `k` là số nguyên dương cần hiển thị. Với `recent_message`, nhật ký rỗng được xét trước nên luôn trả lời `"Chưa có hoạt động nào."`, kể cả khi `k <= 0`.

| Hàm | Input | Trường hợp thường | Bẫy 1: rỗng / 1 sự kiện | Bẫy 2: `k > n` | Bẫy 3: `k <= 0` | Bẫy 4: giữ nguyên dữ liệu | Bẫy 5: 200.000 sự kiện |
|---|---|---|---|---|---|---|---|
| `latest_first_v1(events)` | List chuỗi từ cũ đến mới | Trả list mới theo thứ tự mới nhất đến cũ nhất | `[]` cho `[]` mới; `["X"]` cho `["X"]` mới | Không áp dụng, hàm không nhận `k` | Không áp dụng | Không sửa `events`; list kết quả luôn là một đối tượng khác | Đúng nhưng chậm `O(n²)`, không dùng cho luồng hiển thị lớn |
| `latest_first_v2(events)` | List chuỗi từ cũ đến mới | Trả list mới theo thứ tự mới nhất đến cũ nhất | `[]` mới; một sự kiện vẫn được sao chép vào list kết quả mới | Không áp dụng, hàm không nhận `k` | Không áp dụng | Không sửa `events`; list kết quả luôn là một đối tượng khác | `O(n)` thời gian; tạo list đầy đủ nếu cần toàn bộ lịch sử |
| `recent_message(events, k)` | List chuỗi và số nguyên `k` | Trả chuỗi gồm tối đa `k` sự kiện, mới nhất trước; số đếm bằng số sự kiện thực tế | Rỗng: `"Chưa có hoạt động nào."`; một phần tử với `k > 0`: `"1 hoạt động gần nhất: X"` | Hiện tất cả; tiền tố đếm là `n`, không phải `k` | Khi nhật ký không rỗng: `"Số sự kiện cần hiện phải lớn hơn 0."` | Không sửa `events`; trả về chuỗi, không trả list | Chỉ đọc tối đa `min(k, n)` phần tử cuối, không đảo toàn bộ log |

Với hai hàm `latest_first_*`, “list mới” áp dụng cả khi `events == []`; không trả lại chính list đầu vào. Với `recent_message`, kiểm tra log rỗng trước kiểm tra `k`, phù hợp thông báo “Chưa có hoạt động nào.” khi không có gì để hiển thị.

## 2. Hai giải pháp đảo thứ tự

Ví dụ nhật ký năm sự kiện:

```text
events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao",
          "Đặt GrabFood", "Nhận ưu đãi"]
Kết quả = ["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao",
           "Thanh toán 25.000đ", "Đặt GrabBike"]
```

### Giải pháp 1 — chèn vào đầu list mới

Đọc sự kiện theo thứ tự ban đầu, mỗi lần dùng `insert(0, event)` để đưa sự kiện vừa đọc lên đầu. Cách này ngắn gọn, nhưng mỗi lần chèn phải dịch các tham chiếu đã có sang phải; tổng công việc tăng bậc hai.

Mã giả:

```text
latest = list rỗng
với mỗi event trong events từ đầu đến cuối:
    chèn event vào vị trí 0 của latest
trả latest
```

Áp dụng ví dụ năm sự kiện: sau mỗi lần đọc lần lượt `Đặt GrabBike`, `Thanh toán 25.000đ`, `Đánh giá 5 sao`, `Đặt GrabFood`, `Nhận ưu đãi`, list kết quả lần lượt có sự kiện vừa đọc ở đầu. Kết quả cuối cùng đúng như dòng `Kết quả` ở trên.

- Thời gian: `O(n²)`; tổng tham chiếu phải dịch là `0 + 1 + ... + (n - 1) = n(n - 1)/2`.
- Bộ nhớ phụ: `O(n)` cho list kết quả.

### Giải pháp 2 — duyệt chỉ số từ cuối về đầu

Duyệt các chỉ số của `events` từ `n - 1` về `0`, rồi `append` sự kiện vào list mới. `append` giữ thứ tự vừa duyệt nên không cần chèn giữa/đầu và không dịch tham chiếu cũ.

Mã giả:

```text
latest = list rỗng
với index từ len(events) - 1 giảm dần đến 0:
    thêm events[index] vào cuối latest
trả latest
```

Áp dụng ví dụ năm sự kiện: đọc `Nhận ưu đãi`, `Đặt GrabFood`, `Đánh giá 5 sao`, `Thanh toán 25.000đ`, `Đặt GrabBike`; mỗi mục được nối vào cuối list theo đúng thứ tự mong muốn.

- Thời gian: `O(n)`.
- Bộ nhớ phụ: `O(n)` cho list kết quả.
- Cũng có thể cấp phát `[None] * n` và ghi theo chỉ số đích, nhưng cách `append` đơn giản hơn mà vẫn tuyến tính.

## 3. Chạy tay với `["A", "B", "C", "D"]`

| Bước | Giải pháp 1: xử lý và list kết quả | Tham chiếu dịch ở bước này | Giải pháp 2: xử lý và list kết quả | Tham chiếu dịch ở bước này |
|---:|---|---:|---|---:|
| 0 | Khởi tạo `[]` | 0 | Khởi tạo `[]` | 0 |
| 1 | Chèn `A` → `[A]` | 0 | Lấy `events[3] = D` → `[D]` | 0 |
| 2 | Chèn `B` → `[B, A]` | 1 | Lấy `events[2] = C` → `[D, C]` | 0 |
| 3 | Chèn `C` → `[C, B, A]` | 2 | Lấy `events[1] = B` → `[D, C, B]` | 0 |
| 4 | Chèn `D` → `[D, C, B, A]` | 3 | Lấy `events[0] = A` → `[D, C, B, A]` | 0 |
| **Tổng** | **`[D, C, B, A]`** | **6** | **`[D, C, B, A]`** | **0** |

Giải pháp 1 dịch chính xác `0 + 1 + 2 + 3 = 6` tham chiếu. Giải pháp 2 không dịch tham chiếu đã có; nó thực hiện bốn lần `append` (ghi/thêm bốn tham chiếu).

## 4. Đo thời gian bằng `timeit`

Đo một lần cho mỗi kích thước, không tính thời gian tạo dữ liệu. Bộ đếm thao tác được tính riêng để tránh làm sai lệch thời gian của hai hàm được đo. Với giải pháp 1, biến đếm cộng chiều dài kết quả trước mỗi lần `insert`; với giải pháp 2, số tham chiếu dịch luôn bằng 0, ngoài `n` lần append.

Đoạn mã có thể chạy độc lập:

```python
import timeit

def insert_front(events):
    result = []
    for event in events:
        result.insert(0, event)
    return result

def reverse_indices(events):
    result = []
    for index in range(len(events) - 1, -1, -1):
        result.append(events[index])
    return result

for n in (25_000, 50_000, 100_000):
    events = [f"SK{i}" for i in range(n)]
    shifts_v1 = 0
    appends_v2 = 0
    for current_length in range(n):
        shifts_v1 += current_length
        appends_v2 += 1

    seconds_v1 = timeit.timeit(lambda: insert_front(events), number=1)
    seconds_v2 = timeit.timeit(lambda: reverse_indices(events), number=1)
    print(n, seconds_v1, seconds_v2, shifts_v1, 0, appends_v2)
```

Kết quả đo thực tế (mỗi thuật toán chạy một lần; số giây có thể thay đổi theo máy và tải hệ thống):

| Số sự kiện | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Tham chiếu dịch GP1 | Tham chiếu dịch GP2 | Append GP2 |
|---:|---:|---:|---:|---:|---:|
| 25.000 | 0,054438 | 0,000507 | 312.487.500 | 0 | 25.000 |
| 50.000 | 0,238977 | 0,002195 | 1.249.975.000 | 0 | 50.000 |
| 100.000 | 1,103177 | 0,002430 | 4.999.950.000 | 0 | 100.000 |

**Môi trường đo:** Python 3.14.6 64-bit; Windows 11 (10.0.26200); bộ xử lý được hệ thống báo là Intel64 Family 6 Model 186 Stepping 2. Đặc biệt, kết quả 100.000 sự kiện cho thấy giải pháp 1 đã vượt một giây; phép đo không tính thời gian tạo log.

## 5. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1: `insert(0, ...)` | Giải pháp 2: chỉ số ngược + `append` |
|---|---|---|
| Big-O thời gian | `O(n²)` | `O(n)` |
| Big-O bộ nhớ phụ | `O(n)` | `O(n)` |
| Kết quả đo thực tế | Tăng từ 0,054438 giây ở 25.000 lên 1,103177 giây ở 100.000; số dịch chuyển tăng theo bình phương | 0,000507–0,002430 giây ở các mốc đo; không dịch tham chiếu |
| Dễ đọc / bảo trì | Rất trực quan nhưng dễ gây lỗi hiệu năng khi đầu vào lớn | Dễ đọc; chiều duyệt thể hiện rõ thứ tự mới nhất trước |
| Mức phù hợp | Chỉ phù hợp minh họa thao tác chèn với dữ liệu nhỏ | Phù hợp khi cần tạo list đảo thứ tự đầy đủ; phù hợp hơn cho dữ liệu lớn |

`recent_message` chọn cách duyệt chỉ số ngược của giải pháp 2, nhưng không gọi `latest_first_v2` để tạo list đảo toàn bộ. Hàm chỉ lấy đúng `min(k, n)` sự kiện cuối rồi ghép chuỗi, nên với `k = 2` và 200.000 sự kiện chỉ cần đọc hai mục, không tốn thời gian/bộ nhớ để dựng phần lịch sử không hiển thị. Độ phức tạp là `O(min(k, n))` thời gian và `O(min(k, n))` bộ nhớ cho các mục/chuỗi hiển thị (không tính đầu vào).

## 6. Kiểm thử các bẫy

`test_moi_nhat.py` kiểm tra nhật ký rỗng và một phần tử, list kết quả mới kể cả với đầu vào rỗng, không sửa đầu vào, hai giải pháp cho cùng kết quả, `k` lớn hơn số sự kiện, `k` bằng 0/âm, cùng giới hạn một giây cho 200.000 sự kiện.
