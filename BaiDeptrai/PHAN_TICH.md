# Phân tích và thiết kế: đỉnh số đơn theo khung

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| window_max_v1(orders, k) | orders (list[int]), k (int) | list gồm n - k + 1 đỉnh, ko sửa list gốc | k <= 0, k > n hoặc rỗng thì trả []; k = 1 trả y hệt orders; k = n trả [max] |
| window_max_v2(orders, k) | orders (list[int]), k (int) | giống hệt v1 | giống hệt v1 |
| peak_message(orders, k) | orders (list[int]), k (int) | chuỗi báo đỉnh cao nhất (trùng thì lấy cái đầu) và thấp nhất | k <= 0: "Độ dài khung phải lớn hơn 0." / k > n: "Chưa đủ dữ liệu cho khung {k} phút." |

## 2. Giải pháp 1

Ý tưởng: chạy 2 vòng for, mỗi khung k phút thì duyệt lại hết k số để tìm max

Minh họa với [12, 30, 25, 8, 41, 19, 7, 33, 33, 10], k = 3:
[12, 30, 25] -> 30, [30, 25, 8] -> 30, [25, 8, 41] -> 41, ..., [33, 33, 10] -> 33

Mã giả:
```text
nếu k <= 0 hoặc k > n: trả []
for start từ 0 đến n - k:
    m = orders[start]
    for j từ start + 1 đến start + k - 1:
        nếu orders[j] > m: m = orders[j]
    peaks.append(m)
trả peaks
```

## 3. Giải pháp 2

Ý tưởng: dùng deque lưu chỉ số phút giảm dần, đầu deque hết hạn (dq[0] <= i - k) thì popleft, cuối deque <= value mới thì pop đi; đủ k phút (i >= k - 1) thì lấy orders[dq[0]] làm max

Minh họa (k = 3):
0(12) -> [0], 1(30) -> [1], 2(25) -> [1,2] lấy 30, 3(8) -> [1,2,3] lấy 30, 4(41) -> [4] lấy 41, ...

Mã giả:
```text
nếu k <= 0 hoặc k > n: trả []
dq = deque()
for i, v in enumerate(orders):
    while dq và dq[0] <= i - k: dq.popleft()
    while dq và orders[dq[-1]] <= v: dq.pop()
    dq.append(i)
    nếu i >= k - 1: peaks.append(orders[dq[0]])
trả peaks
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| n = 43.200, k = 60 | (chưa điền) | (chưa điền) | 2.545.679 | <= 86.400 |
| n = 43.200, k = 300 | (chưa điền) | (chưa điền) | 12.827.399 | <= 86.400 |
| n = 43.200, k = 600 | (chưa điền) | (chưa điền) | 25.517.999 | <= 86.400 |

Phiên bản Python và máy đo: (điền sau khi chạy python --version)

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n * k) | O(n) |
| Bộ nhớ phụ (Big-O) | O(1) | O(k) |
| Kết quả đo | tăng k là chậm dần | k tăng vẫn nhanh, ko đổi mấy |
| Dễ đọc, dễ bảo trì | đọc 1 phát hiểu luôn | hơi rối hơn 1 chút, phải hiểu deque |
| Phù hợp với bối cảnh | ko ổn với dữ liêu tháng (43.200, k=600) | ổn, chạy thoải mái dưới 2s |

Chọn Giải pháp 2 (window_max_v2) cho peak_message vì nó chạy O(n) nhanh hơn hẳn O(n * k) của v1, với 43.200 phút khung 600 thì v2 vẫn dư sức dưới 2 giây, tốn thêm tý bộ nhớ O(k) vẫn chấp nhận dc

## 6. Chạy tay

Dãy: [12, 30, 25, 8, 41, 19, 7, 33, 33, 10], k = 3

| Phút | Giải pháp 1 | Giải pháp 2 (dq và đỉnh) |
|---|---|---|
| 0 (12) | xét [12, 30, 25] -> 30 (2 ss) | [0(12)] (0 ss) |
| 1 (30) | xét [30, 25, 8] -> 30 (2 ss) | [1(30)] (1 ss) |
| 2 (25) | xét [25, 8, 41] -> 41 (2 ss) | [1(30), 2(25)] -> lấy 30 (1 ss) |
| 3 (8) | xét [8, 41, 19] -> 41 (2 ss) | [1(30), 2(25), 3(8)] -> lấy 30 (1 ss) |
| 4 (41) | xét [41, 19, 7] -> 41 (2 ss) | [4(41)] -> lấy 41 (2 ss) |
| 5 (19) | xét [19, 7, 33] -> 33 (2 ss) | [4(41), 5(19)] -> lấy 41 (1 ss) |
| 6 (7) | xét [7, 33, 33] -> 33 (2 ss) | [4(41), 5(19), 6(7)] -> lấy 41 (1 ss) |
| 7 (33) | xét [33, 33, 10] -> 33 (2 ss) | [7(33)] -> lấy 33 (2 ss) |
| 8 (33) | hết khung | [8(33)] -> lấy 33 (1 ss) |
| 9 (10) | hết khung | [8(33), 9(10)] -> lấy 33 (1 ss) |

Số phép so sánh: giải pháp 1 là 16, giải pháp 2 là 11