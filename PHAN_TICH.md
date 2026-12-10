# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử (1. Mới nhất trước) | Menu `1`, thứ tự `1` (str) | Chuỗi duyệt ngược từ `tail` (`to_text_backward()`) và `<size> mục` | Lịch sử rỗng in `None` và `0 mục` |
| 1. Xem lịch sử (2. Cũ nhất trước) | Menu `1`, thứ tự `2` (str) | Chuỗi duyệt xuôi từ `head` (`to_text()`) và `<size> mục` | Lịch sử rỗng in `None` và `0 mục` |
| 1. Menu phụ sai | Menu `1`, thứ tự khác `1`, `2` (str) | — | `Lựa chọn không hợp lệ.` |
| 2. Xem một phim | Tên phim `text` (str, sau khi bỏ khoảng trắng hai đầu có độ dài `1..40`) | `Đã ghi <tên> vào lịch sử.`<br>Nếu vượt quá 6 mục, in thêm: `Đã bỏ mục cũ nhất: <tên cũ nhất>.` | Tên rỗng, toàn khoảng trắng hoặc > 40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự` |
| 3. Xóa mục vừa xem | Không nhập thêm (chọn menu `3`) | `Đã xóa <tên> khỏi lịch sử.` | Lịch sử đang rỗng (`remove_last()` báo `IndexError("danh sách rỗng, không có phần tử để xóa")`, nghiệp vụ chuyển thành `ValueError`): `Lỗi: Lịch sử xem đang trống` |
| 4. Nhập mục cũ từ thiết bị khác | Tên phim cũ `text` (str, dài `1..40` sau `strip()`) | `Đã nhập <tên> vào đầu lịch sử.` | Kiểm tra tên trước:<br>Tên sai độ dài: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`<br>Đã đủ 6 mục: `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ` |
| 5. Thoát | Menu `5` (str) | `Hẹn gặp lại trên Galaxy Play!` và thoát chương trình | — |
| Menu chính sai | Chuỗi ngoài `1..5` (str) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử mẫu `history = make_history()` gồm 4 phim (từ cũ nhất ở `head` đến mới nhất ở `tail`).
2. Lặp vô hạn (`while True`):
   - In menu chính bằng `show_menu()`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`:
     - In `1. Mới nhất trước  2. Cũ nhất trước`, đọc `order_choice`.
     - Nếu `"1"`: in `history.to_text_backward()` và `<history.size> mục`.
     - Nếu `"2"`: in `history.to_text()` và `<history.size> mục`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - Nếu `choice == "2"`: đọc `title_text`, gọi `watch(history, title_text)` trong `try/except ValueError`. In `Đã ghi <title> vào lịch sử.`; nếu có mục bị bỏ do vượt 6 mục thì in thêm `Đã bỏ mục cũ nhất: <removed_title>.`.
   - Nếu `choice == "3"`: gọi `undo_last(history)` trong `try/except ValueError`, in `Đã xóa <title> khỏi lịch sử.` hoặc `Lỗi: Lịch sử xem đang trống`.
   - Nếu `choice == "4"`: đọc `title_text`, gọi `import_old(history, title_text)` (kiểm tra tên trước, kiểm tra đầy 6 mục sau) trong `try/except ValueError`, in xác nhận hoặc thông báo lỗi.
   - Nếu `choice == "5"`: in `Hẹn gặp lại trên Galaxy Play!` và `break`.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ prev, next

### a) Khi có 3 node: `A <-> B <-> C`

Trạng thái ban đầu (`size = 3`):
```text
           head                         tail
            |                            |
None <- [prev|A|next] <-> [prev|B|next] <-> [prev|C|next] -> None
```
(`A.prev = None`, `A.next = B`, `B.prev = A`, `B.next = C`, `C.prev = B`, `C.next = None`)

#### Sau `remove_first()` (xóa `A`):
- Đọc `removed_value = head.value` (`"A"`).
- Chuyển `head = head.next` (tới `B`).
- Đặt `head.prev = None` (`B.prev = None`, cắt liên kết ngược về `A`).
- Giảm `size` từ `3` xuống `2`. `tail` giữ nguyên tại `C`.
```text
           head             tail
            |                |
None <- [prev|B|next] <-> [prev|C|next] -> None
```

#### Sau `remove_last()` từ trạng thái 3 node ban đầu (xóa `C`):
- Đọc `removed_value = tail.value` (`"C"`).
- Chuyển `tail = tail.prev` (tới `B`).
- Đặt `tail.next = None` (`B.next = None`, cắt liên kết xuôi tới `C`).
- Giảm `size` từ `3` xuống `2`. `head` giữ nguyên tại `A`.
```text
           head             tail
            |                |
None <- [prev|A|next] <-> [prev|B|next] -> None
```

### b) Khi có 1 node duy nhất: `B`

Trạng thái ban đầu (`size = 1`):
```text
           head, tail
               |
None <- [prev|B|next] -> None
```
(`head is tail`, `B.prev = None`, `B.next = None`)

#### Sau `remove_first()` hoặc `remove_last()` (xóa `B`):
- Đọc `removed_value = B`.
- Vì `head is tail`, đặt cả `head = None` và `tail = None`.
- Giảm `size` từ `1` xuống `0`.
```text
head = None
tail = None
size = 0
```

## 4. Danh sách đơn và danh sách đôi

| Thao tác | Danh sách đơn có `head`, `tail` (Big-O) | Danh sách đôi có `head`, `tail`, `size` (Big-O) | Ghi chú |
|---|---|---|---|
| `add_first` | $O(1)$ | $O(1)$ | Đều cập nhật trực tiếp tại `head` |
| `add_last` | $O(1)$ | $O(1)$ | Đều cập nhật trực tiếp qua `tail` |
| `remove_first` | $O(1)$ | $O(1)$ | Đều dịch `head` sang `head.next` (danh sách đôi gán thêm `head.prev = None`) |
| `remove_last` | $O(n)$ | $O(1)$ | Danh sách đơn không có con trỏ `prev` nên phải duyệt từ `head` để tìm node đứng trước `tail`; danh sách đôi chỉ cần lùi `tail = tail.prev` |
| In mới nhất trước (`to_text_backward`) | $O(n)$ thời gian, tốn thêm $O(n)$ bộ nhớ (hoặc phải đảo danh sách / dùng stack phụ) | $O(n)$ thời gian, đi trực tiếp theo `prev` từ `tail` | Danh sách đôi duyệt ngược tự nhiên như duyệt xuôi, không cần đảo danh sách hay đệ quy |

Bộ nhớ thêm mỗi node:
- **Danh sách liên kết đơn**: mỗi node lưu thêm **1 con trỏ** (`next`).
- **Danh sách liên kết đôi**: mỗi node lưu thêm **2 con trỏ** (`prev` và `next`) — tốn thêm 1 tham chiếu con trỏ mỗi node để đổi lấy `remove_last()` trong $O(1)$ và duyệt ngược trực tiếp từ `tail`.
