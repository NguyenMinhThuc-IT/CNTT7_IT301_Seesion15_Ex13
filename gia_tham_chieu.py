"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices.

    Ý tưởng: Sao chép danh sách prices thành bản sao work, sắp xếp toàn bộ work tăng dần bằng
    Insertion sort, sau đó trả về phần tử ở chỉ số k - 1.
    Độ phức tạp: Thời gian O(n^2) trong trường hợp trung bình/xấu nhất; bộ nhớ phụ O(n).
    """
    work = list(prices)  # Sao chép để không làm thay đổi list gốc (Bẫy 4)
    n = len(work)

    for i in range(1, n):
        key = work[i]
        j = i - 1
        while j >= 0 and work[j] > key:
            work[j + 1] = work[j]
            j -= 1
        work[j + 1] = key

    return work[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices.

    Ý tưởng: Sao chép prices thành work, chạy Selection sort nhưng chỉ lặp đúng k lượt đầu tiên
    để đưa k giá nhỏ nhất về đúng vị trí 0..k-1 rồi dừng sớm, trả về work[k - 1].
    Độ phức tạp: Thời gian O(k * n) (nhanh hơn nhiều khi k nhỏ); bộ nhớ phụ O(n).
    """
    work = list(prices)  # Sao chép để không làm thay đổi list gốc (Bẫy 4)
    n = len(work)

    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if work[j] < work[min_idx]:
                min_idx = j
        if min_idx != i:
            work[i], work[min_idx] = work[min_idx], work[i]

    return work[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn (kth_cheapest_v2); kiểm tra dữ liệu trước."""
    n = len(prices)
    # Bẫy 3: Kiểm tra danh mục rỗng trước khi kiểm tra k
    if n == 0:
        return "Không có sản phẩm"
    # Bẫy 2: Kiểm tra k ngoài khoảng [1, n]
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > n:
        return f"k phải từ 1 đến {n}"

    value = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {value} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)