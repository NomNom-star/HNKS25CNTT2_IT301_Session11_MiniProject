# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Sinh viên tự điền)
- **Lớp:** (Sinh viên tự điền)
- **Link repository:** (Dán link sau khi tạo GitHub)
- **Máy đo:** Môi trường kiểm thử Linux x86_64; Python 3.13.5. Số liệu dưới đây là số đo trong môi trường chạy hiện tại, không phải máy cá nhân của sinh viên.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue tự cài bằng Node, có head/tail/size | enqueue O(1), dequeue O(1), tìm xe O(n) | Thêm cuối và lấy đầu đúng FIFO; không phải dịch chuyển phần tử | list.pop(0) là O(n); deque nhanh nhưng không đáp ứng yêu cầu tự cài LinkedQueue |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và một biến đếm liên tiếp | goi_xe O(1) | Mỗi xe được lấy ở đầu hàng; biến đếm thực hiện quy tắc 3 ưu tiên rồi 1 thường | Một hàng chung cần tìm/chọn phần tử theo mức ưu tiên, phức tạp hơn |
| Xe rời hàng chờ (FR-07) | Duyệt hai LinkedQueue | O(n) | Tìm và bỏ node đúng biển số, không cần cấu trúc tra cứu phụ | dict/set bị ràng buộc C-03; mảng phải dịch chuyển khi xoá |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list lưu thứ tự lịch; hai LinkedStack lưu lịch sử và redo | đặt O(n) do kiểm tra trùng; huỷ O(n); undo/redo O(n) khi cập nhật list | list giữ thứ tự và hỗ trợ chèn/xoá theo vị trí; stack quản lý thao tác gần nhất | Queue không hỗ trợ chèn/xoá theo vị trí; chỉ lưu trạng thái hiện tại không đủ để undo/redo |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1), đọc danh sách O(5) = O(1) | Tự loại xe cũ nhất khi thêm xe thứ sáu | list cần tự xoá đầu; deque có giới hạn phù hợp trực tiếp |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá | O(b), b là số bậc giá đi qua | Mỗi lời gọi xử lý một bậc và phần kWh còn lại | Vòng lặp/comprehension bị cấm trong yêu cầu |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới qua tail và cập nhật tail/size |
| LinkedQueue.dequeue | O(1) | Dời head sang node kế tiếp |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ node để tìm giá trị |
| LichSac.huy_lich | O(n) | Tìm vị trí rồi xoá phần tử trong list |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn lại biển số vào vị trí cũ của list |
| TramSac.xe_den | O(n) | Chuẩn hoá/kiểm tra pin O(1), dò trùng trong hai hàng O(n) |
| TramSac.goi_xe | O(1) | Chỉ dequeue ở một hàng và cập nhật bộ đếm/deque |

## 3. Số đo hiệu năng

Đo bằng `timeit`, `number=1`; thời gian dựng sẵn ba cấu trúc không tính vào thời gian lấy hết phần tử.

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 23.2 | 3.3 | 0.6
40000 | 126.0 | 5.8 | 1.3
80000 | 392.0 | 15.3 | 3.1
```

Khi n tăng gấp đôi, LinkedQueue và deque nhìn chung tăng gần tuyến tính, dù số đo thực tế dao động do tải hệ thống. `list.pop(0)` tăng nhanh hơn vì mỗi lần lấy đầu phải dịch chuyển các phần tử còn lại. Với hàng chờ VoltGo cần thêm cuối và lấy đầu thường xuyên, LinkedQueue đáp ứng độ phức tạp O(1) cho hai thao tác và phù hợp ràng buộc bài tập; deque có tốc độ tốt nhưng không thay thế được yêu cầu tự cài LinkedQueue.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu phiên hợp lệ có khoá `kwh` | O(n) | Duyệt mỗi phiên đúng một lần và cộng kWh |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu | Xoá phần tử ngay trên list đang duyệt nên có thể bỏ sót hai phiên "xong" đứng cạnh nhau; đồng thời làm thay đổi list đầu vào |
| ai_dem_luot | Đúng về kết quả | O(n²) | Giữ thứ tự xuất hiện đầu tiên và đếm số lần; mỗi vòng tạo danh sách biển số đã có và gọi count trên toàn bộ đầu vào |

Bản sửa `bo_phien_xong` tạo list mới bằng cách lọc một lượt, giữ thứ tự và không thay đổi list đầu vào nên có độ phức tạp O(n).
