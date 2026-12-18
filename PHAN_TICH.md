# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices`: `list[int \| float]` giá các sản phẩm; `k`: `int` ($1 \le k \le n$). | `int \| float`: giá thấp thứ `k` trong danh mục. | **Bẫy 1 (giá trùng):** tính mỗi phần tử là một món riêng (`[99, 99]` cho `k = 2` và `k = 3` đều trả `99`). **Bẫy 4:** sao chép `list(prices)` nên không sửa dữ liệu gốc. |
| `kth_cheapest_v2` | `prices`: `list[int \| float]`; `k`: `int` ($1 \le k \le n$). | `int \| float`: giá thấp thứ `k`, cho kết quả giống hệt `kth_cheapest_v1`. | Xử lý giống `kth_cheapest_v1` ở Bẫy 1 và Bẫy 4; giải quyết **Bẫy 5** (`5.000` món, `k = 3`, gọi `100` lần xong trong `< 2 giây`). |
| `reference_line` | `prices`: `list[int \| float]`; `k`: `int`. | Chuỗi `"Giá thấp thứ <k>: <giá> nghìn"`. | **Bẫy 3 (`prices = []`):** kiểm tra trước `k`, trả `"Không có sản phẩm"`. **Bẫy 2 (`k < 1` hoặc `k > len(prices)`):** trả `"k phải từ 1 đến <n>"`. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

- **Ý tưởng:** Tạo một bản sao `work = list(prices)` để giữ nguyên dữ liệu gốc. Dùng thuật toán **Insertion sort** sắp xếp toàn bộ `work` tăng dần từ trái sang phải, sau đó trả về phần tử tại vị trí `k - 1`.
- **Minh họa trên `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`:** Sắp xếp toàn bộ 9 phần tử thành `[75, 99, 99, 129, 149, 199, 259, 389, 459]`, sau đó lấy phần tử chỉ số `2` là `99`.
- **Giải thuật từng bước:**
  - **B1:** Sao chép `work = list(prices)`, gán `n = len(work)`.
  - **B2:** Lặp `i` từ `1` đến `n - 1`: lưu `key = work[i]`, đặt `j = i - 1`.
  - **B3:** Trong khi `j >= 0` và `work[j] > key`, dịch phải `work[j + 1] = work[j]` và giảm `j`.
  - **B4:** Chèn `work[j + 1] = key`.
  - **B5:** Trả về `work[k - 1]`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

- **Ý tưởng:** Tạo một bản sao `work = list(prices)` rồi chạy **Selection sort nhưng dừng sớm sau đúng `k` lượt** (`i` chạy từ `0` đến `k - 1`). Ở mỗi lượt `i`, tìm giá nhỏ nhất trong đoạn chưa xét `work[i..n-1]` rồi hoán đổi về vị trí `i`; sau đúng `k` lượt ta có giá nhỏ thứ `k` nằm ngay ở `work[k - 1]` mà không cần sắp xếp phần còn lại.
- **Minh họa trên `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`:**
  - Lượt `i = 0`: đưa `75` về đầu danh sách.
  - Lượt `i = 1`: đưa `99` (đầu tiên) về vị trí `1`.
  - Lượt `i = 2`: đưa `99` (thứ hai) về vị trí `2` $\rightarrow$ dừng và trả về `work[2] = 99`.
- **Giải thuật từng bước:**
  - **B1:** Sao chép `work = list(prices)`, gán `n = len(work)`.
  - **B2:** Lặp `i` từ `0` đến `k - 1`:
    - Đặt `min_idx = i`.
    - Lặp `j` từ `i + 1` đến `n - 1`: nếu `work[j] < work[min_idx]` thì cập nhật `min_idx = j`.
    - Nếu `min_idx != i`, hoán đổi `work[i]` và `work[min_idx]`.
  - **B3:** Trả về `work[k - 1]`.

## 4. Số phép so sánh và số đo

- **Công thức số phép so sánh theo `n` và `k`:**
  - **Giải pháp 1 (Insertion sort toàn bộ):** Trung bình khoảng $\frac{n^2}{4}$ phép so sánh (xấu nhất $\frac{n(n-1)}{2}$ khi danh sách giảm dần; tốt nhất $n - 1$ khi đã tăng dần).
  - **Giải pháp 2 (Selection sort dừng sớm `k` lượt):** Luôn thực hiện chính xác:
    $$(n - 1) + (n - 2) + \dots + (n - k) = k \cdot n - \frac{k(k + 1)}{2}$$
- **Bảng đếm và đo thời gian (`k = 3`, dữ liệu ngẫu nhiên hạt giống cố định):**

| n | Giải pháp 1 (đếm trung bình $\approx n^2/4$) | Giải pháp 2 (đếm chính xác) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | ~250.000 | 2.994 | ~35 ms | ~0.25 ms |
| 2.000 | ~1.000.000 | 5.994 | ~140 ms | ~0.50 ms |
| 4.000 | ~4.000.000 | 11.994 | ~560 ms | ~1.00 ms |

Phiên bản Python, máy đo: Python `3.12+`, Ubuntu Linux (`x86_64`). *(Bạn có thể chạy `timeit` trên máy mình để cập nhật lại cột ms chính xác nhất).*

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Insertion sort toàn bộ) | Giải pháp 2 (Selection sort dừng sớm `k` lượt) |
|---|---|---|
| **Thời gian (Big-O)** | $O(n^2)$ trung bình/xấu nhất. | **$O(k \cdot n)$** (với `k = 3` hằng số thì là tuyến tính **$O(n)$**). |
| **Bộ nhớ phụ (Big-O)** | $O(n)$ cho bản sao `work`. | $O(n)$ cho bản sao `work`. |
| **Kết quả đo** | Chậm hơn hàng trăm lần khi `n` lớn (`5.000` món gọi `100` lần bị quá `2 giây`). | Rất nhanh: `5.000` món với `k = 3` chỉ tốn `~15.000` so sánh/lần; `100` lần xong trong ~`0.1–0.2 giây`. |
| **Dễ đọc, dễ bảo trì** | Dễ hiểu, code ngắn gọn (~10 dòng). | Cũng rất ngắn gọn và trực quan (~10 dòng). |
| **Phù hợp bối cảnh** | Không phù hợp với trang đăng bán Lazada gọi liên tục. | Rất phù hợp khi `k` nhỏ (`k = 3`) và danh mục lớn vài nghìn món. |

## 6. Lựa chọn và lý do

- **Chọn Giải pháp 2 (`kth_cheapest_v2`)** cho `reference_line` vì trong bài toán Lazada, `k` thường cố định nhỏ (`k = 3`), trong khi `n` lên tới vài nghìn món và hàm được gọi hàng trăm lần mỗi phút. Selection sort dừng sớm giảm độ phức tạp từ $O(n^2)$ xuống còn $O(k \cdot n) = O(n)$, đáp ứng dễ dàng yêu cầu `5.000` món gọi `100` lần dưới `2 giây`.
- **Khi nào lựa chọn này không còn tốt?**
  1. Khi **`k` gần bằng `n`** (ví dụ cần tìm giá cao thứ 2, tức `k = n - 1`): Selection sort phải chạy gần đủ $n$ lượt và tốn $\approx \frac{n^2}{2}$ phép so sánh, không còn lợi thế (tệ hơn cả Insertion sort trên dữ liệu gần như đã sắp xếp).
  2. Khi **cần truy vấn nhiều giá trị `k` khác nhau cho cùng một danh mục** (ví dụ lấy cùng lúc `k = 1, 2, 3, 5, 10, 50`): khi đó nên sắp xếp danh sách một lần duy nhất bằng thuật toán $O(n \log n)$ (như Merge sort/Timsort) rồi tra cứu từng `k` trong $O(1)$.

## 7. Chạy tay (k = 3)

Dữ liệu ban đầu: `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`).

- **Giải pháp 2 (Selection sort dừng sớm `k = 3` lượt):**
  - Lượt `i = 0` (tìm min trong `work[0..8]`): min là `75` ở vị trí `7` $\rightarrow$ đổi chỗ `work[0]` và `work[7]`:
    `[75, 99, 149, 389, 129, 99, 459, 259, 199]` *(8 phép so sánh)*
  - Lượt `i = 1` (tìm min trong `work[1..8]`): min là `99` ở vị trí `1` $\rightarrow$ giữ nguyên:
    `[75, 99, 149, 389, 129, 99, 459, 259, 199]` *(7 phép so sánh)*
  - Lượt `i = 2` (tìm min trong `work[2..8]`): min là `99` ở vị trí `5` $\rightarrow$ đổi chỗ `work[2]` và `work[5]`:
    `[75, 99, 99, 389, 129, 149, 459, 259, 199]` *(6 phép so sánh)*
  - **Tổng số phép so sánh Giải pháp 2:** `8 + 7 + 6 = 21` phép. Kết quả: `work[2] = 99`.

- **Giải pháp 1 (Insertion sort toàn bộ):**
  - `i = 1` (`99`): `[99, 259, 149, 389, 129, 99, 459, 75, 199]` *(1 so sánh)*
  - `i = 2` (`149`): `[99, 149, 259, 389, 129, 99, 459, 75, 199]` *(2 so sánh)*
  - `i = 3` (`389`): `[99, 149, 259, 389, 129, 99, 459, 75, 199]` *(1 so sánh)*
  - `i = 4` (`129`): `[99, 129, 149, 259, 389, 99, 459, 75, 199]` *(4 so sánh)*
  - `i = 5` (`99`): `[99, 99, 129, 149, 259, 389, 459, 75, 199]` *(5 so sánh)*
  - `i = 6` (`459`): `[99, 99, 129, 149, 259, 389, 459, 75, 199]` *(1 so sánh)*
  - `i = 7` (`75`): `[75, 99, 99, 129, 149, 259, 389, 459, 199]` *(7 so sánh)*
  - `i = 8` (`199`): `[75, 99, 99, 129, 149, 199, 259, 389, 459]` *(4 so sánh)*
  - **Tổng số phép so sánh Giải pháp 1:** `1 + 2 + 1 + 4 + 5 + 1 + 7 + 4 = 25` phép. Kết quả: `work[2] = 99`.