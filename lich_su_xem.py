"""Nghiệp vụ lịch sử xem của ứng dụng Galaxy Play.

Lịch sử là danh sách liên kết đôi: head là mục xem cũ nhất, tail là mục vừa xem. Giữ tối đa MAX_ITEMS mục.
Không dùng list Python để lưu lịch sử.
"""

MAX_ITEMS = 6
EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để xóa"


class DNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


class WatchHistory:
    """Danh sách liên kết đôi có head, tail và size (số node, cập nhật trong mọi phương thức thêm, xóa)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        """Có sẵn. Duyệt xuôi từ head: "A -> B -> None"."""
        parts, current = [], self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def to_text_backward(self):
        """Duyệt ngược từ tail theo prev, cùng dạng với to_text."""
        parts, current = [], self.tail
        while current is not None:
            parts.append(str(current.value))
            current = current.prev
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm value trước head."""
        new_node = DNode(value, prev=None, next=self.head)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    def add_last(self, value):
        """Thêm value sau tail."""
        new_node = DNode(value, prev=self.tail, next=None)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove_first(self):
        """Xóa node head, trả về giá trị; rỗng báo IndexError(EMPTY_MESSAGE). head mới có prev là None."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)
        removed_value = self.head.value
        if self.head is self.tail:
            # Danh sách chỉ có một node duy nhất
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        self.size -= 1
        return removed_value

    def remove_last(self):
        """Xóa node tail, trả về giá trị; rỗng báo IndexError(EMPTY_MESSAGE). tail mới có next là None."""
        if self.tail is None:
            raise IndexError(EMPTY_MESSAGE)
        removed_value = self.tail.value
        if self.head is self.tail:
            # Danh sách chỉ có một node duy nhất
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        self.size -= 1
        return removed_value


def make_history():
    """Có sẵn. Lịch sử mẫu, cũ nhất trước."""
    history = WatchHistory()
    for title in ["Hành trình biển xanh", "Bếp nhà mình tập 3", "Trận cầu đỉnh cao", "Hoạt hình Thỏ con"]:
        history.add_last(title)
    return history


def check_title(text):
    """Tên bỏ khoảng trắng hai đầu; rỗng hoặc dài hơn 40 ký tự báo ValueError("Tên phim phải có từ 1 đến 40 ký tự")."""
    title = text.strip()
    if len(title) == 0 or len(title) > 40:
        raise ValueError("Tên phim phải có từ 1 đến 40 ký tự")
    return title


def watch(history, text):
    """Ghi phim vừa xem vào cuối; vượt MAX_ITEMS thì bỏ mục cũ nhất. Trả về (tên, tên mục bị bỏ hoặc None)."""
    title = check_title(text)
    history.add_last(title)
    removed_title = None
    if history.size > MAX_ITEMS:
        removed_title = history.remove_first()
    return title, removed_title


def undo_last(history):
    """Xóa mục vừa xem, trả về tên; lịch sử trống báo ValueError("Lịch sử xem đang trống")."""
    try:
        return history.remove_last()
    except IndexError:
        raise ValueError("Lịch sử xem đang trống")


def import_old(history, text):
    """Nhập một mục cũ từ thiết bị khác vào đầu lịch sử, trả về tên; đã đủ MAX_ITEMS mục báo
    ValueError("Lịch sử đã đủ 6 mục, không nhập thêm mục cũ"). Kiểm tra tên trước."""
    title = check_title(text)
    if history.size >= MAX_ITEMS:
        raise ValueError(f"Lịch sử đã đủ {MAX_ITEMS} mục, không nhập thêm mục cũ")
    history.add_first(title)
    return title
