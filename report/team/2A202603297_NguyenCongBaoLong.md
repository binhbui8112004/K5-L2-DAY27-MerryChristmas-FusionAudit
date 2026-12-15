# Báo cáo cá nhân — NguyenCongBaoLong-2A202603297

## 1. Thông tin thành viên

- Họ tên: Nguyễn Công Bảo Long
- MSSV: 2A202603297
- Email: long.2A202603297@vinai.local
- Bí danh & vai trò trong nhóm: P4 · Trưởng QC & Người chốt cuối (lập `ket-qua/qc6.csv`, `ket-qua/decision.md`, soát chéo số liệu & quy định trước khi nộp; phụ trách CVAT `sequence_04`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Phối hợp cùng P1 và P2 rà soát 7 ngưỡng trong `ket-qua/thresholds.yaml` theo phân bố `track_health_01..04.csv`, đảm bảo giữ nguyên `calib_deg: 0.5` (≈ 9 px ở tâm ảnh) và tách rõ đuôi phân bố (`size_cv: 0.05` tách 39/40 track ≤ 0.021 khỏi track 3 seq01 = 0.111; `moving_px: 6.0` tách 11 cam×seq sạch ≤ 4.5 px khỏi seq03 cam05 = 6.3–13.8 px; `no_support_frames: 3` tách track thật ≥ 336 điểm khỏi track 90 seq04 = 0 điểm trong 8 frame).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Các cờ đã xác nhận bằng mắt của nhóm hiện tập trung ở `sequence_03` (`audit_log.csv` dòng 1–5 do P3 ghi: `moving_only` cam05 frame 3 đúng 1/1, `yaw_flip` track 2 frame 6 đúng 1/1, `implied_speed` track 4 ↔ 6 frame 12 đúng 2/2). Hai cờ ở `sequence_04` (`size_plausible` track 5 `l_mean = 9.50 m` và `no_support` track 90 `< 10 điểm` frame 4–11) chưa mở ảnh CVAT nên tôi ghi trung thực trạng thái **Hold** kèm điều kiện mở 1 lượt CVAT/track trước khi chuyển sang Rework.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu định gắn **Rework** cho toàn bộ `sequence_01` và `sequence_03` khi thấy nhiều cờ. Sau khi đối chiếu bảng độ lệch trung vị theo từng camera trong `check_report.md`, thấy `cam01`/`cam05` của `sequence_01` sạch (2.0–2.4 px) và `cam01`/`cam03` của `sequence_03` sạch (1.7–2.2 px), tôi đổi sang quyết định theo **đơn vị nhỏ nhất** (chỉ tách `cam03` frame 8–19 ở `seq01`, `cam05` frame 0–9 và 3 track lỗi ở `seq03`) và giữ **Hold** cho các cờ chưa xác nhận bằng mắt thay vì vội kết luận Rework.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu trung vị giữa **xe đỗ** và **xe chạy** trên cùng camera. Ở `sequence_01` `cam03` (frame 8–19), xe đỗ (18.7 px) và xe chạy (20.5 px) lệch như nhau và nhảy bậc từ frame 8 rồi giữ nguyên → lỗi **calibration (`SNS`)**. Ở `sequence_03` `cam05` (frame 0–9), xe đỗ khớp (1.9 px) còn xe chạy lệch mạnh (12.5 px, chênh +10.6 px) → lỗi **đồng bộ thời gian (`SNS`/`PRC`)**.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - Lập đầy đủ 15 dòng `camera × sequence` trong `ket-qua/qc6.csv` nhất quán với `flags_01..04.csv`, `audit_log.csv` (5/30 lượt) và `check_report.md`.
  - Chạy hold-out 1 lần trên `sequence_05` với ngưỡng đã khóa tại tag `lock-d27` → `ket-qua/flags_holdout.csv` (3 cờ: `calib_step` `cam01` frame 12–19 `0.75 deg`; `implied_speed` `track 3` `95 m/s` & `track 8` `91 m/s` frame 14–15), qua `python -m labkit --checkpoint holdout`.
  - Viết `ket-qua/decision.md` theo đơn vị nhỏ nhất, ghi đủ con số bằng chứng, mã nguyên nhân gốc (`LBL`/`MDL`/`SNS`/`PRC`) và điều kiện mở lại cho mọi `Hold`/`Rework` (kể cả 3 cờ mới phát hiện ở `sequence_05`).
  - Rà soát chéo `report/team/group_report.md`, các báo cáo cá nhân và chạy `python -m labkit --checkpoint submit` để chốt hồ sơ nộp.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR/nhãn. Vì xe đỗ không di chuyển nên độ trễ thời gian không làm hộp chiếu bị lệch, còn xe đang chạy đã đi thêm một quãng đường theo vận tốc nên hộp chiếu trượt khỏi thân xe (nếu là lỗi calibration thì xe đỗ và xe chạy phải lệch như nhau). Mã nguyên nhân gốc là `SNS` (cảm biến/timestamp) hoặc `PRC` (quy trình ghép dữ liệu).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Vì `sequence_05` là tập kiểm tra độc lập (hold-out) dùng để đánh giá khả năng tổng quát của bộ ngưỡng nhóm đã chọn từ `sequence_01..04`. Nếu xem kết quả `sequence_05` rồi mới chỉnh ngưỡng thì sẽ bị rò rỉ dữ liệu (overfit theo tập kiểm tra), làm sai lệch đánh giá thực tế. Tag `lock-d27` đảm bảo tính minh bạch rằng ngưỡng đã được chốt trước khi chạm tới `sequence_05`.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là: (1) **Nhầm ID (ID swap)** giữa hai xe ở gần nhau (hai track đổi `track_id` cho nhau, như `track 4 ↔ 6` ở `sequence_03` frame 11–12), mã `LBL`; hoặc (2) **Đặt sai vị trí box / nhảy khung hình** (box của một track bị gán nhầm sang vị trí khác hoặc box ma/lỗi thứ tự frame), mã `LBL` hoặc `PRC`. Một lượt mở ảnh để phân biệt: mở đúng frame xảy ra bước nhảy trên camera nhìn thấy track đó — nếu thấy hộp mang ID đó đang ôm một chiếc xe khác trong khi chiếc xe cũ mang ID của xe kia thì là **ID swap**; nếu hộp nằm lệch ra vùng trống không có xe hoặc chỉ một box bị dịch bất thường thì là **đặt sai box**.
