"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Mẫu in chứa biến trong ngoặc như {ten_khach}, [ma_don], (tong_tien). Các cặp ngoặc (), [], {} phải mở, đóng đúng cặp,
đúng thứ tự. Phần nằm giữa hai dấu nháy kép "..." là văn bản in nguyên, ngoặc trong đó không tính.
Kiểm tra dùng LinkedStack (danh sách liên kết, đỉnh ở head); không dùng list Python làm ngăn xếp.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENING_TO_CLOSING = {"(": ")", "[": "]", "{": "}"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        """Đặt value lên đỉnh."""
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        removed = self.head
        self.head = removed.next
        self._size -= 1
        return removed.value

    def peek(self):
        """Phần tử ở đỉnh, không lấy ra; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def is_empty(self):
        """True nếu rỗng."""
        return self.head is None

    def size(self):
        """Số phần tử, không duyệt."""
        return self._size


def check_template(text):
    """Kiểm tra mẫu in (vị trí đếm từ 1 theo ký tự của text). Hợp lệ trả None; không thì trả về thông báo lỗi ĐẦU TIÊN gặp khi đọc
    từ trái sang phải:
      - "Vị trí <p>: dấu '<c>' không có dấu mở"
      - "Vị trí <p>: dấu '<c>' không khớp với '<o>' ở vị trí <q>"
      - hết chuỗi còn nháy kép mở: "Vị trí <q>: dấu nháy kép chưa được đóng"
      - hết chuỗi còn ngoặc mở: "Vị trí <q>: dấu '<o>' chưa được đóng" (ngoặc mở gần cuối nhất)."""
    stack = LinkedStack()
    in_quote = False
    quote_pos = None

    for idx, ch in enumerate(text, start=1):
        if ch == '"':
            if not in_quote:
                in_quote = True
                quote_pos = idx
            else:
                in_quote = False
                quote_pos = None
            continue

        if in_quote:
            continue

        if ch in OPENING_TO_CLOSING:
            stack.push((ch, idx))
        elif ch in PAIRS:
            if stack.is_empty():
                return f"Vị trí {idx}: dấu '{ch}' không có dấu mở"
            open_ch, open_pos = stack.peek()
            if open_ch != PAIRS[ch]:
                return f"Vị trí {idx}: dấu '{ch}' không khớp với '{open_ch}' ở vị trí {open_pos}"
            stack.pop()

    if in_quote and quote_pos is not None:
        return f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        open_ch, open_pos = stack.peek()
        return f"Vị trí {open_pos}: dấu '{open_ch}' chưa được đóng"

    return None


def is_balanced(text):
    return check_template(text) is None


def clean(text):
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    cleaned = clean(text)
    error = check_template(cleaned)
    if error is not None:
        raise ValueError(error)
    templates.append(cleaned)
    return cleaned


def make_templates():
    return ["Khách: {ten_khach} - Đơn [ma_don]", "Tổng tiền: (tong_tien) đồng", 'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}']
