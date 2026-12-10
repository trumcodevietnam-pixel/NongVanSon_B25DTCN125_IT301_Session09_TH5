"""Nghiep vu bang thong bao don hang Tiki."""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sach lien ket don, thong bao moi nhat nam o head."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        """Them mot node vao dau danh sach trong O(1)."""
        new_node = Node(value, self.head)
        self.head = new_node
        self.size += 1

    def get(self, index):
        """Lay gia tri tai chi so bat dau tu 0."""
        if index < 0 or index >= self.size:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        for _ in range(index):
            current = current.next
        return current.value


def make_feed():
    """Co san: tao bang mau gom 5 thong bao."""
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed, text):
    """Kiem tra noi dung, sau do them thong bao moi vao dau."""
    text = text.strip()
    if len(text) < 1 or len(text) > 60:
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(text)
    return text


def parse_count(text, low, high, message):
    """Co san: doi chuoi thanh so nguyen trong khoang cho phep."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    """Tra ve toi da k thong bao moi nhat."""
    k = parse_count(k_text, 1, 10**18, "Số thông báo phải là số nguyên dương")
    result = []
    current = feed.head
    count = 0
    while current is not None and count < k:
        result.append(current.value)
        current = current.next
        count += 1
    return result


def notice_at(feed, i_text):
    """Lay thong bao thu i, dem tu 1 o head."""
    message = f"Thứ tự phải từ 1 đến {feed.size}"
    i = parse_count(i_text, 1, feed.size, message)
    return feed.get(i - 1)


def bench_front(sizes, number=1):
    """Do thoi gian them n phan tu vao dau list va danh sach lien ket."""
    rows = []
    for n in sizes:
        def add_to_list():
            items = []
            for i in range(n):
                items.insert(0, i)

        def add_to_feed():
            feed = NoticeFeed()
            for i in range(n):
                feed.add_first(i)

        list_ms = timeit.timeit(add_to_list, number=number) * 1000 / number
        feed_ms = timeit.timeit(add_to_feed, number=number) * 1000 / number
        rows.append((n, list_ms, feed_ms))
    return rows


def bench_index(sizes, probes=200, number=1):
    """Dung du lieu truoc khi bam gio, sau do do 200 lan doc vi tri rai deu."""
    rows = []
    for n in sizes:
        items = list(range(n))
        feed = NoticeFeed()
        for i in range(n):
            feed.add_first(i)

        positions = [(i * (n - 1)) // max(probes - 1, 1) for i in range(probes)]

        def read_list():
            total = 0
            for index in positions:
                total += items[index]
            return total

        def read_feed():
            total = 0
            for index in positions:
                total += feed.get(index)
            return total

        list_ms = timeit.timeit(read_list, number=number) * 1000 / number
        feed_ms = timeit.timeit(read_feed, number=number) * 1000 / number
        rows.append((n, list_ms, feed_ms))
    return rows
