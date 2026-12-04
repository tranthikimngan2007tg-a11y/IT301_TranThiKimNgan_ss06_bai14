"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """Chèn từng sự kiện vào đầu list mới; O(n^2) thời gian, O(n) bộ nhớ phụ."""
    latest = []
    for event in events:
        latest.insert(0, event)
    return latest


def latest_first_v2(events):
    """Duyệt chỉ số từ cuối về đầu và append; O(n) thời gian, O(n) bộ nhớ phụ."""
    latest = []
    for index in range(len(events) - 1, -1, -1):
        latest.append(events[index])
    return latest


def recent_message(events, k):
    """Chỉ duyệt tối đa k sự kiện cuối; O(min(n, k)) thời gian và bộ nhớ."""
    if not events:
        return "Chưa có hoạt động nào."
    if k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."

    count = min(k, len(events))
    newest = (
        events[index]
        for index in range(len(events) - 1, len(events) - count - 1, -1)
    )
    return f"{count} hoạt động gần nhất: {', '.join(newest)}"


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])
