# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Nhập | Kết quả hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| 1. Xem hàng chờ | – | `<stt>. <mã> \| <số>` mỗi dòng, rồi `Đang chờ: <n> cuộc gọi` | Hàng trống: chỉ in `Đang chờ: 0 cuộc gọi` |
| 2. Có cuộc gọi đến | Số điện thoại (chuỗi) | `Đã xếp CG004 (0977555888), vị trí 3.` | Bẫy 3, số đang chờ: `Lỗi: Số <số> đang trong hàng chờ`. Bẫy 4, sai định dạng: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Số đã nghe xong gọi lại thì xếp bình thường, mã mới |
| 3. Nhận cuộc gọi | – | `Đang nghe CG001 (0901234567).` | Hàng trống: `Lỗi: Không có cuộc gọi đang chờ` |
| 4. Xem tiếp theo | – | `Tiếp theo: CG002 (0912000111)`; xem hai lần vẫn thế, số chờ không đổi (Bẫy 2) | Hàng trống: `Không có cuộc gọi đang chờ.` |
| 5. Thoát | – | `Tổng đài kết thúc ca trực. Tạm biệt!` | – |
| Menu sai | Ngoài 1-5 | – | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
queue = make_queue()
lặp: in menu, đọc lựa chọn
  1: in waiting(queue) kèm số thứ tự, rồi "Đang chờ: <size> cuộc gọi"
  2: đọc số; incoming(): cắt khoảng trắng, kiểm tra định dạng, kiểm tra trùng,
     issued += 1, enqueue; in "Đã xếp ..., vị trí <size>."
  3: answer(): hàng trống -> ValueError; ngược lại dequeue; in "Đang nghe ..."
  4: peek(); IndexError -> "Không có cuộc gọi đang chờ."
  5: in lời chào, thoát
  khác: in thông báo lựa chọn không hợp lệ
ValueError -> in "Lỗi: <thông báo>"; chương trình không dừng.
```

## 3. Sơ đồ head, tail

```text
Ban đầu (3):  head -> [CG001] -> [CG002] -> [CG003] <- tail
Nhận CG001:   head -> [CG002] -> [CG003] <- tail
Nhận CG002:   head -> [CG003] <- tail        (head, tail cùng một nút)
Nhận CG003:   head = None, tail = None       (Bẫy 1: đưa CẢ HAI về None)
Có CG004:     head -> [CG004] <- tail        (hàng rỗng: head = tail = nút mới)
Có CG005:     head -> [CG004] -> [CG005] <- tail
```

Nếu quên `tail = None`, `tail` vẫn trỏ nút cũ nên cuộc gọi mới nối vào đó, còn `head` vẫn `None`: cuộc gọi bị mất.

## 4. Big-O và so với list

`head` để lấy ở đầu, `tail` để thêm ở cuối mà không phải duyệt. Thiếu `tail` thì `enqueue` mất O(n).

| Phương thức | Big-O |
|---|---|
| `enqueue`, `dequeue`, `peek`, `is_empty`, `size` | O(1) |

`list.pop(0)` dồn n-1 phần tử lên một ô, mỗi lần nhận tốn O(n); n cuộc gọi tốn O(n²), chậm dần khi hàng chờ dài. `LinkedQueue.dequeue` chỉ đổi `head`, luôn O(1).
