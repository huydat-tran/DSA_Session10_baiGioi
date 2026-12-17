"""Tìm đỉnh số đơn trong từng khung k phút để điều phối nhân sự kho Tiki."""

from collections import deque


def window_max_v1(orders, k):
    """List: phần tử thứ s là số đơn lớn nhất trong các phút s đến s + k - 1; k <= 0 hoặc k > len(orders) trả list rỗng."""
    n = len(orders)
    if k <= 0 or k > n:
        return []

    peaks = []

    for start in range(n - k + 1):
        current_max = orders[start]
        for minute in range(start + 1, start + k):
            if orders[minute] > current_max:
                current_max = orders[minute]
        peaks.append(current_max)
    return peaks


def window_max_v2(orders, k):
    """Cùng kết quả với window_max_v1, cài theo giải pháp thứ hai."""
    n = len(orders)
    if k <= 0 or k > n:
        return []

    peaks = []
    dq = deque()

    for current_idx, value in enumerate(orders):
        while dq and dq[0] <= current_idx - k:
            dq.popleft()

        while dq and orders[dq[-1]] <= value:
            dq.pop()

        dq.append(current_idx)

        if current_idx >= k - 1:
            peaks.append(orders[dq[0]])

    return peaks


def peak_message(orders, k):
    """Thông báo cho trưởng kho, dùng giải pháp đã chọn."""
    if k <= 0:
        return "Độ dài khung phải lớn hơn 0."
    if k > len(orders):
        return f"Chưa đủ dữ liệu cho khung {k} phút."

    peaks = window_max_v2(orders, k)
    highest = peaks[0]
    lowest = peaks[0]
    earliest_start = 0

    for start, peak in enumerate(peaks):
        if peak > highest:
            highest = peak
            earliest_start = start
        if peak < lowest:
            lowest = peak
    return (
        f"Khung {k} phút: đỉnh cao nhất {highest} đơn "
        f"(khung bắt đầu phút {earliest_start}), đỉnh thấp nhất {lowest} đơn."
    )


if __name__ == "__main__":
    minutes = [12, 30, 25, 8, 41, 19, 7, 33, 33, 10]
    print(window_max_v2(minutes, 3))
    print(peak_message(minutes, 3))
    print(peak_message(minutes, 1))
    print(peak_message(minutes, 11))
    print(peak_message(minutes, 0))
    day = [(m * 37) % 211 for m in range(24 * 60 * 30)]
    print(peak_message(day, 600))
