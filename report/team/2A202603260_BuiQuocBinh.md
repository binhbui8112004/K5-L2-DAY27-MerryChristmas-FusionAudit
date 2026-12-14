# Báo cáo cá nhân — Bùi Quốc Bình

## 1. Thông tin thành viên

- Họ tên: Bùi Quốc Bình
- MSSV: 2A202603260
- Email: binhbui8112004@gmail.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline và ngưỡng; phụ trách sequence_01.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng: rà soát và chốt bản nhóm tại `ket-qua/thresholds.yaml`, giữ `calib_deg = 0.5` theo tiêu chí lô. `calib_min_frames = 3` bỏ qua nhiễu ngắn nhưng vẫn bắt bước lệch cam03 kéo dài 12 frame ở sequence_01; `moving_px = 6.0` nằm trên đuôi sạch 4.5 px và dưới mức 6.3–13.8 px ở sequence_03 cam05; `moving_speed_ms = 3.0` tách xe đỗ 0.36–0.75 m/s khỏi xe chạy 6.77–13.36 m/s. Các ngưỡng còn lại có căn cứ phân bố ghi ngay trong YAML.
- Cờ đã kiểm bằng số liệu: `sequence_01`, `calib_step`, `cam03`, frame 8–19 báo 1.10°. Độ lệch trung vị xe đỗ 18.7 px và xe chạy 20.5 px (chênh 1.8 px); từ frame 8 độ lệch nhảy lên khoảng 20.3 px và duy trì. Chữ ký này phù hợp calibration hơn đồng bộ. Mình đã tái chạy bộ kiểm tra trên đầu vào số của sequence_01–04 và đối chiếu các cờ với CSV đã nộp. Đây là xác minh số liệu, không phải một lượt mở/xác nhận ảnh CVAT; mình không tính lượt audit cho nó.
- Cờ `size_drift` ở sequence_01, track 3, frame 10–19 báo chiều dài tăng từ 4.35 m lên 5.44 m (+25%). Đây cũng là tín hiệu số liệu; chưa ghi nhận xác nhận trực quan CVAT trong báo cáo này.
- Sequence sạch: sequence_02 có 0 cờ; 10/10 track có `size_cv = 0`, `max_yaw_jump_deg = 0`, residual 1.4–4.6 px. Chênh độ lệch xe chạy − xe đỗ ở từng camera không quá 1.5 px, nên không cần nới ngưỡng sau khi khóa.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ là so xe đỗ với xe chạy trên cùng camera: calibration làm cả hai lệch tương tự; lệch đồng bộ thường để xe đỗ khớp nhưng xe chạy lệch theo tốc độ.

## 3. Bằng chứng

- `ket-qua/thresholds.yaml`: 7 ngưỡng có lý do; `calib_deg` vẫn là 0.5.
- Đã tái chạy `fusion_checks_l2.py` với đầu vào số trong `day27_practice.zip`: số lượng và các giá trị cờ phát hiện ở sequence_01–04 khớp với CSV đã nộp. Các cột `checked/correct` của sequence_03 được giữ theo nhật ký P3, không bị coi là kết quả tái chạy.
- `ket-qua/flags_01.csv`: calibration cam03 frame 8–19 và size drift track 3 frame 10–19. Các cờ này chưa được mình ghi nhận là đã xác nhận bằng mắt trên CVAT.
- `ket-qua/check_report.md`: căn cứ ngưỡng, sequence sạch, so sánh xe đỗ/chạy và chữ ký calibration/đồng bộ.
- Tag `lock-d27` trỏ tới commit `2e991fd`; không thay đổi ngưỡng sau tag.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nhiều khả năng là lệch đồng bộ thời gian: xe đỗ không di chuyển nên vẫn khớp, còn xe chạy dịch chuyển giữa thời điểm ảnh và nhãn. Mã gốc phù hợp là `SNS` hoặc `PRC`, tùy nguyên nhân nằm ở cảm biến/timestamp hay bước xử lý.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Sequence 05 là hold-out. Khóa ngưỡng trước khi xem kết quả giúp kiểm tra khả năng áp dụng lên dữ liệu chưa dùng để chọn ngưỡng; chỉnh sau khi thấy kết quả sẽ làm mất tính độc lập của phép kiểm tra. Tag `lock-d27` ghi lại mốc ngưỡng.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Có thể là ID swap giữa hai xe, hoặc một box/timestamp bị gán sai ở một frame. Mở frame ngay sau bước nhảy: nếu box mang ID đó nằm trên xe khác và một track khác đồng thời đổi ngược lại thì phù hợp ID swap; nếu chỉ một box lệch khỏi xe/điểm LiDAR thì nghi lỗi box hoặc đồng bộ. Cần ghi frame, track, camera, lý do và phát hiện vào audit nếu thực sự mở ảnh.
