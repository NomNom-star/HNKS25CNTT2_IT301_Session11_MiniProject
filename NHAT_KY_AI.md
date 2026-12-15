# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | Chưa tạo link chia sẻ; sinh viên cần tự tạo link từ cuộc trò chuyện nếu giảng viên yêu cầu | Hỗ trợ hoàn thiện và kiểm thử FR-05 đến FR-11, phân tích mã `ai_*` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 10}, {"kwh": 20}]` cho kết quả `30` | Đúng yêu cầu tổng kWh, duyệt một lượt O(n) |
| ai_bo_phien_xong | Loại bỏ cách cài đặt cũ, dùng `bo_phien_xong` thay thế | Hai phiên liên tiếp có trạng thái `"xong"` và một phiên `"dang_sac"`; hàm cũ có thể bỏ sót một phần tử và làm thay đổi list gốc | Xoá phần tử trong lúc duyệt là lỗi; bản sửa lọc tạo list mới O(n) |
| ai_dem_luot | Giữ | `["A", "B", "A", "C", "B", "A"]` cho `[("A", 3), ("B", 2), ("C", 1)]` | Kết quả đúng, giữ thứ tự xuất hiện đầu tiên; độ phức tạp O(n²), chấp nhận được với mục tiêu hiện tại |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` xoá trực tiếp phần tử khỏi `ds_phien` trong lúc duyệt. Với dữ liệu thử gồm hai phiên `"xong"` liên tiếp ở đầu danh sách và một phiên `"dang_sac"` phía sau, sau khi xoá phiên đầu, phần tử kế tiếp dịch sang vị trí hiện tại nhưng vòng lặp chuyển sang vị trí tiếp theo; vì vậy một phiên `"xong"` có thể bị bỏ sót. Hàm còn trả lại chính list đầu vào đã bị sửa. Bản sửa `bo_phien_xong` dùng lọc một lượt để tạo list mới, không thay đổi đầu vào và chạy O(n).

**Lưu ý tuân thủ đề:** SRS quy định nhóm A (FR-01–FR-04) không dùng AI. Trong quá trình hỗ trợ ở cuộc trò chuyện này, phần nhóm A cũng đã được tạo/chỉnh sửa bằng AI; vì vậy không nên khai báo nhóm A là hoàn toàn tự làm. Sinh viên cần đọc, tự kiểm tra, tự viết lại theo quy định của giảng viên và phải giải thích được từng thao tác của LinkedQueue, LinkedStack, LichSac và các test.
