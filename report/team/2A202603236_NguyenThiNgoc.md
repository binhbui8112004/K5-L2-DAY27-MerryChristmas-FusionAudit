# Báo cáo cá nhân — NguyenThiNgoc-2A202603236

## 1. Thông tin thành viên

- Họ tên: Nguyễn Thị Ngọc
- MSSV: 2A202603236
- Email: (điền)
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký & quỹ 30 lượt ảnh; phụ trách nạp và mở CVAT local cho `sequence_03`.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Là người duy nhất ghi `ket-qua/audit_log.csv` để quỹ 30 lượt không bị đếm trùng (≤ 3 lượt/track, ≤ 10 lượt/sequence, chừa 5 lượt cho `sequence_05`).
- Viết `scripts/p3_nhat_ky.py`: `quy` (xem quỹ còn lại), `ghi` (ghi một lượt, từ chối nếu thiếu `track_id`/`reason`/`finding`, vượt quỹ, hoặc ảnh đã mở rồi), `goi-y` (mỗi luật chọn ≥ 3 cờ, rải qua nhiều track), `bao-cao` (sinh bảng precision "đúng/đã xem" và bảng px xe đỗ / xe chạy theo camera vào `check_report.md`).
- Ngưỡng đã đề xuất và con số làm căn cứ: (điền tại lớp, từ `track_health_0N.csv`)
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq03 / frame 11→12 / track 4 và 6 / khung 3D. Cờ `implied_speed` 84 m/s là **đúng**: hai box đổi ID cho nhau từ frame 12 (ID swap, `LBL`), trong khi cả hai xe thực tế đều đang đỗ (0.55 và 0.45 m/s). Ngoài ra đã xem `yaw_flip` track 2 (đúng) và `moving_only` cam05 (xe đỗ track 3 khớp, xe chạy track 8 lệch → đúng). Audit dòng 1–5.
- Một lần đổi ý khi thấy số liệu mới: (điền tại lớp)
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị của xe đỗ với xe chạy trên cùng camera, cùng khoảng frame. Calibration: xe đỗ cũng lệch (≈ 9 px với 0,5°, fx = 1000 px), xe chạy lệch xấp xỉ như xe đỗ, xuất hiện như một bước nhảy từ một frame rồi giữ nguyên. Đồng bộ: xe đỗ khớp, xe chạy lệch và độ lệch tăng theo tốc độ. Số liệu nhóm: seq01 cam03 từ frame 8, xe đỗ 18.7 px và xe chạy 20.5 px, độ lệch trung vị mỗi frame nhảy từ ≤ 3.0 lên 20.3 px → calibration. seq03 cam05 frame 0–9, xe đỗ 1.9 px và xe chạy 12.5 px → đồng bộ.

## 3. Bằng chứng

- `ket-qua/audit_log.csv`: toàn bộ các dòng (P3 ghi; cột `reviewer` là người mở ảnh).
- `ket-qua/check_report.md`: bảng precision theo luật và bảng px xe đỗ / xe chạy.
- `scripts/p3_nhat_ky.py`: công cụ giữ quỹ và sinh bảng.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa camera và LiDAR, không phải calibration. Nếu calibration bị xoay thì xe đỗ cũng phải lệch (khoảng 9 px với 0,5°). Ở đây chỉ vật đang chuyển động mới lệch, vì trong khoảng chênh Δt giữa hai cảm biến xe chạy đã đi được một đoạn bằng v·Δt, còn xe đỗ thì không. Mã nguyên nhân: `SNS` (lệch đồng hồ cảm biến) hoặc `PRC` (bước ghép timestamp trong xử lý dữ liệu). Để khẳng định, kiểm thêm xem độ lệch có tăng theo tốc độ xe không.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu hold-out, dùng để đo xem ngưỡng có tổng quát hóa sang dữ liệu chưa thấy hay không. Nếu đã xem kết quả seq05 rồi mới chỉnh ngưỡng thì ngưỡng bị "học thuộc" đúng sequence đó: precision/recall báo ra cao hơn thực tế và không còn là phép đo trung thực. Tag `lock-d27` ghi lại commit chứa ngưỡng trước khi thấy seq05, nên coach chấm được đúng điều đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: 80 m/s (≈ 288 km/h) là không thể với xe con trong đô thị. Hai nguyên nhân có thể: (a) nhầm ID (ID swap, mã `LBL`): giữa frame k và k+1, `track_id` bị gán sang một xe khác ở xa nên tâm box "nhảy"; (b) lỗi vị trí/timestamp: box của frame k+1 bị đặt sai chỗ (box ma, `LBL`/`MDL`), hoặc hai frame có timestamp quá sát hay trùng nên Δt rất nhỏ (`PRC`). Lượt mở ảnh: dùng 1 lượt mở track đó trên CVAT, lật qua frame k và k+1 rồi so sánh. Nếu box ở k+1 nằm trên một xe khác (khác kích thước/hình dạng trên camera, điểm LiDAR thuộc vật khác) thì là ID swap. Nếu vẫn đúng chiếc xe đó, vị trí hợp lý, chỉ có số tốc độ bất thường thì nghi Δt/timestamp và kiểm `labels.json`.
