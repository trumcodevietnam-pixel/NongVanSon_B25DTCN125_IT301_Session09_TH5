# PHÂN TÍCH – TIKI ORDER NOTICES CLI

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem k thông báo mới nhất | Số nguyên dương k | Danh sách tối đa k thông báo, bắt đầu từ head. Nếu k lớn hơn size thì trả tất cả; bảng rỗng trả danh sách rỗng. k sai báo `Số thông báo phải là số nguyên dương`. |
| Thêm thông báo | Nội dung được bỏ khoảng trắng hai đầu | Thêm vào head và trả nội dung đã thêm. Nội dung rỗng hoặc dài hơn 60 ký tự báo `Thông báo phải có từ 1 đến 60 ký tự`. |
| Xem thông báo thứ i | Số thứ tự từ 1 đến size | Trả nội dung ở vị trí i. Sai định dạng hoặc ngoài phạm vi báo `Thứ tự phải từ 1 đến <size>`. |
| Đo thêm đầu | n = 10.000, 20.000, 40.000 | Thời gian thêm n phần tử vào đầu list và NoticeFeed, đơn vị ms. |
| Đo đọc vị trí | n = 2.000, 4.000, 8.000 | Thời gian đọc 200 vị trí rải đều; dữ liệu được dựng trước khi tính giờ. |
| Thoát | Chọn 5 | In lời cảm ơn và kết thúc. |

## 2. Thiết kế và luồng chương trình

- `Node` lưu `value` và con trỏ `next`.
- `NoticeFeed` quản lý `head` và `size`. Không dùng list Python để lưu thông báo.
- `add_first(value)`: tạo node mới trỏ đến head cũ, cập nhật head, tăng size.
- `get(index)`: kiểm tra chỉ số, đi từ head qua đúng index node rồi trả value.
- `push`: loại khoảng trắng đầu/cuối, kiểm tra độ dài 1–60 rồi gọi add_first.
- `latest`: kiểm tra k, duyệt từ head tối đa k node và tạo list kết quả.
- `notice_at`: kiểm tra thứ tự 1..size, sau đó gọi get(i - 1).
- Menu đọc lựa chọn, gọi hàm nghiệp vụ và bắt ValueError để chương trình tiếp tục khi nhập sai.
- Menu đo thời gian có hai lựa chọn: đo thêm đầu hoặc đo đọc vị trí.

## 3. Độ phức tạp Big-O

| Thao tác | Python list | Danh sách liên kết đơn |
|---|---:|---:|
| Thêm vào đầu | O(n) | O(1) |
| Đọc vị trí i | O(1) | O(n) |

**Lý do:** Với list, `insert(0, value)` phải dời các phần tử hiện có sang phải nên tốn O(n). Với linked list, thêm đầu chỉ tạo node và đổi con trỏ head nên O(1). Ngược lại, list truy cập trực tiếp bằng chỉ số O(1), còn linked list phải đi qua từng node từ head đến vị trí i nên O(n).

## 4. Đo thực nghiệm

Bảng dưới được đo bằng Python trong môi trường thực hiện câu trả lời, với cùng cách dựng dữ liệu và đo riêng thao tác. Số liệu phụ thuộc CPU, phiên bản Python và tải hệ thống; khi chạy trên máy cá nhân có thể khác.

| n | list (ms) | danh sách liên kết (ms) |
|---:|---:|---:|
| 10.000 | 11.03 | 4.24 |
| 20.000 | 39.01 | 6.96 |
| 40.000 | 158.50 | 13.34 |

Khi n gấp đôi, list tăng khoảng 3,54 lần rồi 4,06 lần; danh sách liên kết tăng khoảng 1,64 lần rồi 1,92 lần. Kết quả gần với dự đoán: tổng thời gian thêm đầu của list có độ phức tạp O(n²), còn linked list là O(n).

| n | list (ms) | danh sách liên kết (ms) |
|---:|---:|---:|
| 2.000 | 0.008 | 3.40 |
| 4.000 | 0.009 | 9.81 |
| 8.000 | 0.009 | 16.99 |

Khi n gấp đôi, thời gian list tăng khoảng 1,14 lần rồi 1,03 lần (gần như không đổi); linked list tăng khoảng 2,89 lần rồi 1,73 lần. Xu hướng phù hợp với Big-O: list là O(1) cho mỗi lần đọc, linked list là O(n). Tỷ lệ chưa đúng 2 ở từng lần do số lần đo hữu hạn và chi phí cố định của vòng lặp.

## 5. Kết luận cho Tiki

Nếu màn hình thường xuyên thêm thông báo mới nhất ở đầu, danh sách liên kết đơn phù hợp hơn vì thao tác thêm đầu O(1), không phải dời hàng chục nghìn phần tử. Nếu màn hình chủ yếu cho người dùng nhảy trực tiếp đến thông báo thứ i, Python list phù hợp hơn vì đọc theo chỉ số O(1). Với luồng thông báo của Tiki, thao tác thêm mới ở đầu là trọng tâm nên có thể chọn linked list; cần cân nhắc cấu trúc khác hoặc chỉ mục phụ nếu việc truy cập ngẫu nhiên theo thứ tự cũng diễn ra thường xuyên.
