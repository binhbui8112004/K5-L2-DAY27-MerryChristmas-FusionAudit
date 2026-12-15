# Báo cáo cá nhân — PhanDinhGiap-2A202603252

## 1. Thông tin thành viên

- Họ tên: Phan Đình Giáp
- MSSV: 2A202603252
- Email: giappdhe140952@gmail.com
- Bí danh & vai trò trong nhóm: P5 · Điều phối, Slide & Báo cáo nhóm (giữ TEAM.md, present.pdf, group_report.md; nạp CVAT sequence_05)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Không đề xuất ngưỡng (P1 Bình chốt `thresholds.yaml`). Phần của P5 là đưa 7 ngưỡng đã khóa cùng căn cứ lên slide 1 và mục 2.1 của `group_report.md`, ví dụ `moving_px` = 6.0 vì chênh xe chạy − xe đỗ ở các cam×seq sạch tối đa 4.5 px, còn seq03 cam05 là 6.3–13.8 px.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Chưa tự mở lượt nào. Cả 5/30 lượt trong `audit_log.csv` đều do P3 ghi (seq03). 3 cờ seq05 trên máy CVAT của P5 (cam01 frame 12–19 `calib_step` 0.75°; track 3/8 frame 14–15 `implied_speed` 95/91 m/s) hiện vẫn **chưa kiểm**, nên để Hold.
- Một lần đổi ý khi thấy số liệu mới: Bản slide đầu tiên dựng trước hold-out ghi seq05 "chưa có". Khi có `flags_holdout.csv` (3 cờ) và `decision.md`, mình dựng lại slide 4–5 và sửa mục 3–4 của báo cáo nhóm: seq05 không phải "sạch" mà là Hold cam01 từ frame 12 và Hold track 3 & 8, còn cam03/cam05 là Release.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So độ lệch trung vị (px) của xe đỗ với xe chạy trên cùng camera. Calibration thì cả hai cùng lệch (seq01 cam03: 18.7 px / 20.5 px, chênh +1.8). Đồng bộ thì xe đỗ vẫn khớp, chỉ xe chạy lệch (seq03 cam05: 1.9 px / 12.5 px, chênh +10.6).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): `ket-qua/present.pdf` (5 slide), `report/team/group_report.md`, giữ giờ 2 mốc phút 80/135; các dòng reviewer `P5` trong `audit_log.csv`: không có (P5 chưa mở lượt CVAT nào)

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR/nhãn (timestamp ảnh trễ hoặc sớm so với cuboid). Xe đỗ không di chuyển nên vẫn khớp, xe chạy đã đi thêm một đoạn nên hộp trượt khỏi thân xe; lỗi calibration thì xe đỗ cũng phải lệch như xe chạy. Mã gốc `SNS` (hoặc `PRC` nếu do bước xử lý/gán timestamp). Ví dụ của nhóm: seq03 cam05 frame 0–9, xe đỗ 1.9 px, xe chạy 12.5 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu kiểm tra độc lập. Nếu nhìn kết quả seq05 rồi mới chỉnh ngưỡng thì ngưỡng bị "học" theo chính dữ liệu dùng để chấm, kết quả đẹp nhưng không đo được khả năng bắt lỗi trên dữ liệu mới. Tag `lock-d27` chứng minh ngưỡng được chốt chỉ từ seq01–04, và seq05 chỉ chạy đúng một lần với ngưỡng đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) ID swap: hai track gần nhau đổi `track_id` cho nhau, vị trí của một ID nhảy sang xe khác (như seq03 track 4 ↔ 6, 84 m/s) → `LBL`. (2) Box của track bị đặt sai chỗ ở một frame (gán nhãn nhầm/box ma, hoặc frame bị lệch thứ tự/timestamp) → `LBL` hoặc `PRC`. Một lượt mở ảnh: mở frame xảy ra bước nhảy trên camera nhìn thấy xe. Nếu hộp mang ID đó đang ôm một xe khác và xe ban đầu giờ mang ID khác → ID swap; nếu hộp nằm ở chỗ không có xe hoặc chỉ một hộp bị dời → box đặt sai.
