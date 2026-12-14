
# Phân tích và thiết kế: chỉnh sửa danh sách phát Zing MP3

## 1. Input / Output

| Chức năng                           | Đầu vào (kiểu dữ liệu)                    | Trả về khi hợp lệ                                           | Trả về trong các bẫy                                                                                                                                                                                                                              |
| :------------------------------------ | :---------------------------------------------- | :-------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| add_song(code, title)                 | code: String, title: String                     | Đã thêm: ZM001 - Bình minh trên phố                       | Trùng mã: Bài ZM001 đã có trong danh sách phát.                                                                                                                                                                                               |
| insert_after(after_code, code, title) | after_code: String, code: String, title: String | Đã chèn: ZM004 - Phố cũ (sau ZM001)                        | Bẫy 1 (trùng mã code): Bài ZM003 đã có trong danh sách phát. Bẫy 2 (không có bài mốc hoặc danh sách trống): Không tìm thấy bài ZM999 để chèn sau. Bẫy 3 (chèn sau bài cuối): Dời tail sang node mới.                    |
| move_to_top(code)                     | code: String                                    | Đã đưa lên đầu: ZM002 - Mưa đêm                       | Bẫy 4 (bài ở cuối): Lùi tail về node kế cuối, tail.next = None. Bẫy 5a (bài đã ở đầu): Bài ZM001 đã ở đầu danh sách phát. Bẫy 5b (không thấy hoặc danh sách trống): Không tìm thấy bài ZM999 trong danh sách phát. |
| to_lines()                            | Không có                                      | List chuỗi đánh số từ 1 (1. ZM001 - Bình minh trên phố) | Danh sách phát đang trống.                                                                                                                                                                                                                        |

## 2. Giải pháp cho insert_after và move_to_top

### Giải pháp cho insert_after

Có hai liên kết phải gán: new_node.next (node mới) và curr.next (node mốc). Bắt buộc gán new_node.next = curr.next trước, rồi mới gán curr.next = new_node. Nếu curr là tail, cập nhật tail = new_node.

Gán đúng thứ tự:

1. new_node.next = curr.next (node mới trỏ tới node đứng sau curr)
2. curr.next = new_node (node mốc trỏ tới node mới)
   Kết quả: curr nối tới new_node, new_node nối tới next_node.

Nếu gán ngược (curr.next = new_node trước):

1. curr.next = new_node làm mất tham chiếu tới next_node.
2. new_node.next = curr.next làm new_node tự trỏ vào chính nó (tạo vòng lặp vô tận) và rơi mất toàn bộ phần sau danh sách.

### Giải pháp cho move_to_top

Khi duyệt tìm bài cần đưa lên (curr), phải giữ node đứng ngay trước nó (prev) để nối tắt liên kết khi gỡ curr.

Trường hợp 1 - Bài nằm ở giữa: Sửa 3 liên kết: prev.next = curr.next, curr.next = head, head = curr (tail giữ nguyên).

* Trước: head là ZM001 (prev), nối tới ZM002 (curr), nối tới ZM003 (tail), nối tới None.
* Sau: head là ZM002, nối tới ZM001, nối tới ZM003 (tail), nối tới None.

Trường hợp 2 - Bài nằm ở cuối (Bẫy 4): Sửa 4 liên kết: prev.next = None, tail = prev, curr.next = head, head = curr.

* Trước: head là ZM001, nối tới ZM002 (prev), nối tới ZM003 (curr, tail), nối tới None.
* Sau: head là ZM003, nối tới ZM001, nối tới ZM002 (tail), nối tới None.

## 3. Mã giả

### insert_after(after_code, code, title)

Chuẩn hóa after_code, code (xóa khoảng trắng hai đầu, in hoa) và title (xóa khoảng trắng hai đầu)

Kiểm tra mã code đã tồn tại chưa (kiểm tra trước khi tìm bài mốc)

Nếu tồn tại thì trả về thông báo đã có trong danh sách phát

Tìm node mốc anchor có mã after_code

Nếu không thấy (hoặc danh sách trống) thì trả về thông báo không tìm thấy bài mốc

Tạo new_node

Gán new_node.next = anchor.next, sau đó gán anchor.next = new_node

Nếu anchor là tail thì cập nhật tail = new_node

Tăng size lên 1 và trả về thông báo đã chèn

### move_to_top(code)

Chuẩn hóa code (xóa khoảng trắng hai đầu, in hoa)

Nếu danh sách trống thì trả về thông báo không tìm thấy bài

Nếu head.code == code thì trả về thông báo bài đã ở đầu danh sách phát

Duyệt từ đầu giữ hai con trỏ prev và curr để tìm curr.code == code

Nếu không thấy thì trả về thông báo không tìm thấy bài

Gỡ curr: prev.next = curr.next

Nếu curr là tail thì lùi tail = prev

Nối curr lên đầu: curr.next = head và head = curr

Trả về thông báo đã đưa lên đầu

## 4. Big-O thời gian (n là số bài trong danh sách phát)

| Chức năng  | Big-O | Lý do                                               |
| :----------- | :---: | :--------------------------------------------------- |
| add_song     | O(n) | phải duyệt O(n) để kiểm tra trùng mã bài     |
| insert_after | O(n) | Duyệt O(n) kiểm tra trùng mã và tìm bài mốc; |
| move_to_top  | O(n) | Phần tìm prev và curr tốn O(n)                   |
| to_lines     | O(n) | Duyệt qua toàn bộ n node trong danh sách         |

So sánh với list Python: Cả hai đều tốn O(n) khi tìm kiếm tuyến tính. Tuy nhiên, sau khi đứng ở đúng vị trí, danh sách liên kết đơn chỉ tốn O(1) để chèn giữa hoặc đưa lên đầu (chỉ đổi liên kết), trong khi list Python tốn thêm O(n) để dời (shift) hàng loạt phần tử phía sau.
