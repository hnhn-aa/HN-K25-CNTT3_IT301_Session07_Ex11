"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _get_code(self, node):
        """Tách mã bài hát từ chuỗi value 'MÃ_BÀI - TÊN_BÀI'."""
        return node.value.split(" - ", 1)[0]

    def _find_node(self, code):
        """Tìm node có mã code đã chuẩn hóa; trả về None nếu không tồn tại."""
        curr = self.head
        while curr is not None:
            if self._get_code(curr) == code:
                return curr
            curr = curr.next
        return None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        norm_code = code.strip().upper()
        norm_title = title.strip()

        if self._find_node(norm_code) is not None:
            return f"Bài {norm_code} đã có trong danh sách phát."

        song_value = f"{norm_code} - {norm_title}"
        new_node = Node(song_value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_value}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        norm_after = after_code.strip().upper()
        norm_code = code.strip().upper()
        norm_title = title.strip()

        if self._find_node(norm_code) is not None:
            return f"Bài {norm_code} đã có trong danh sách phát."

        anchor = self._find_node(norm_after)
        if anchor is None:
            return f"Không tìm thấy bài {norm_after} để chèn sau."

        song_value = f"{norm_code} - {norm_title}"
        new_node = Node(song_value)

        new_node.next = anchor.next
        anchor.next = new_node

        if anchor is self.tail:
            self.tail = new_node

        self.size += 1
        return f"Đã chèn: {song_value} (sau {norm_after})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        norm_code = code.strip().upper()

        if self.head is None:
            return f"Không tìm thấy bài {norm_code} trong danh sách phát."

        if self._get_code(self.head) == norm_code:
            return f"Bài {norm_code} đã ở đầu danh sách phát."

        prev = self.head
        curr = self.head.next
        while curr is not None and self._get_code(curr) != norm_code:
            prev = curr
            curr = curr.next

        if curr is None:
            return f"Không tìm thấy bài {norm_code} trong danh sách phát."

        prev.next = curr.next

        if curr is self.tail:
            self.tail = prev

        curr.next = self.head
        self.head = curr

        return f"Đã đưa lên đầu: {curr.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        curr = self.head
        index = 1
        while curr is not None:
            lines.append(f"{index}. {curr.value}")
            curr = curr.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)