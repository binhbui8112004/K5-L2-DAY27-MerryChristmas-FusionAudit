# Báo cáo cá nhân — PhamVoQuangHung-2A202603259

## 1. Thông tin thành viên

- Họ tên: Phạm Võ Quang Hưng
- MSSV: 2A202603259
- Email: không công khai trên repo public (liên hệ qua LMS, tài khoản GitHub `QuangHung259`)
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh & Git / Hold-out (chạy `labkit`, `fusion_checks_l2.py`, giữ `track_health_01..04.csv`, `flags_01..04.csv`, `flags_holdout.csv`; gắn tag `lock-d27`; máy CVAT `sequence_02`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: soạn bản nháp cả 7 ngưỡng có lý do (P1 duyệt, giữ nguyên khi chốt). Tôi không chỉ đọc `track_health` mà đo đúng đại lượng từng luật so với ngưỡng trên 12 camera × sequence. Ví dụ `moving_px: 6.0`: chênh px trung vị xe chạy − xe đỗ theo frame ở 11 camera × sequence sạch cao nhất 4.5 px (seq02 cam03 frame 1), còn seq03 cam05 frame 0–9 là 6.3–13.8 px, nên 6.0 nằm giữa khoảng trống. `v_max_car_ms: 50`: track thật nhảy tối đa 14.1 m/s, seq03 track 4/6 nhảy 84 m/s.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_02` trên máy tôi có 0 cờ nên chưa mở lượt nào để xác nhận cờ. Thay vào đó tôi kiểm sequence sạch bằng số: chênh xe chạy − xe đỗ theo frame trên seq02 cao nhất 4.5 px (cam03 frame 1) < `moving_px` 6.0, residual 1.4–4.6 px.
- Một lần đổi ý khi thấy số liệu mới: ban đầu định giữ `moving_speed_ms: 1.0` của mẫu. Khi thấy tốc độ trung vị xe đỗ lên tới 0.75 m/s (chỉ cách 1.0 có 0.25 m/s) và xe chạy thấp nhất 6.77 m/s, tôi đổi thành 3.0 để chia xe đỗ/xe chạy không phụ thuộc vào nhiễu tốc độ của xe đỗ. Chạy lại vẫn ra đúng 8 cờ, nên kết luận không đổi.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch của xe đỗ với xe chạy trên cùng camera. Ở seq01 cam03 xe đỗ 18.7 px, xe chạy 20.5 px (lệch như nhau), và nhảy bậc từ frame 8 rồi giữ: calibration. Ở seq03 cam05 xe đỗ 1.9 px khớp, xe chạy 12.5 px: đồng bộ.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - `track_health_01..04.csv` (chạy `labkit --health`), `thresholds.yaml` (bản nháp 7 dòng lý do), `flags_01..04.csv` (8 cờ: seq01 2, seq02 0, seq03 4, seq04 2).
  - Điền `checked=yes, correct=yes` cho 4 cờ `flags_03.csv` theo `audit_log.csv` dòng 1–5 của P3.
  - Nạp task CVAT `D27-MERRYCHRISTMAS-seq02` (task 49, 10 track cuboid) sau khi nâng CVAT local 2.81 → 2.85 để chiếu được cuboid lên ảnh.
  - Commit `2e991fd` "khoa nguong day 27" và tag `lock-d27`: chạy `labkit --checkpoint flags` (đạt) rồi push nhánh và tag; `thresholds.yaml` không đổi sau tag.
  - `flags_holdout.csv` do P4 chạy một lần sau tag (commit `6c8d06c`), tôi kiểm lại: commit nằm sau `lock-d27` và `thresholds.yaml` giống hệt bản khóa. Kết quả 3 cờ: calib cam01 frame 12–19 (0.75°), implied_speed track 3 và 8 frame 14–15 (95 và 91 m/s).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR. Xe đỗ không di chuyển nên dù ảnh và LiDAR lệch thời điểm vẫn trùng nhau; xe chạy đã đi thêm một đoạn trong khoảng lệch đó nên hộp chiếu bị lệch, càng nhanh càng lệch. Nếu là calibration thì xe đỗ cũng phải lệch. Mã `SNS` (cảm biến, timestamp) hoặc `PRC` (bước ghép dữ liệu). Ví dụ của nhóm: seq03 cam05 frame 0–9, xe đỗ 1.9 px, xe chạy 12.5 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Ngưỡng được chọn bằng cách nhìn seq01–04, nên kết quả trên chính 4 sequence đó luôn đẹp hơn thực tế. Seq05 là dữ liệu mà ngưỡng chưa từng thấy, chạy một lần với ngưỡng đã khóa mới đo trung thực bộ luật dùng được trên lô mới không. Sửa ngưỡng sau khi thấy seq05 là chỉnh cho khớp đáp án, con số precision mất giá trị. Tag `lock-d27` là bằng chứng ngưỡng có trước seq05.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) Nhầm ID (ID swap): hai xe đổi `track_id` cho nhau, nên tâm của một track nhảy sang vị trí xe kia. (b) Đặt sai box trong một frame (hoặc sai timestamp): box bị kéo lệch khỏi xe rồi quay lại. Mở frame ngay sau bước nhảy trên CVAT: nếu box của track đó nằm đúng trên một chiếc xe khác và có một track khác nhảy ngược lại cùng lúc thì là ID swap (như seq03 track 4 ↔ 6 frame 11→12, mỗi track nhảy 8.5 m trong 0.1 s), còn nếu box nằm trên nền đường không có xe/điểm LiDAR thì là đặt sai box. Cả hai đều mã `LBL`.
