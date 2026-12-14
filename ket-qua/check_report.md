# Bảng đúng/sai của bộ kiểm tra · Day 27

Người giữ tệp: P3 (Trưởng nhật ký). Nguồn số liệu: `ket-qua/flags_01..04.csv` (cột `checked`/`correct` do P2 điền), `ket-qua/audit_log.csv` (P3 ghi) và độ lệch chiếu cuboid → detection 2D tính bằng `residuals()` của `fusion_checks_l2.py`. Bảng tự sinh ở cuối tệp tạo bằng:

```sh
python scripts/p3_nhat_ky.py bao-cao --data data
```

## Precision theo luật (đúng/đã xem)

*Điền sau khi xác nhận trên CVAT. Bảng đầy đủ theo từng sequence nằm ở phần tự sinh cuối tệp.*

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | | | | | cam03 frame 8–19, 1.10° |
| moving_only | 03 | 1 | | | | | cam05 frame 0–9, chạy − đỗ 9.7 px |
| size_plausible | 04 | 1 | | | | | track 5, l = 9.50 m |
| size_drift | 01 | 1 | | | | | track 3, l 4.35 → 5.44 m từ frame 10 |
| yaw_flip | 03 | 1 | | | | | track 2, frame 6–9 |
| implied_speed | 03 | 2 | | | | | track 4 và 6, frame 11–12, 84 m/s |
| no_support | 04 | 1 | | | | | track 90, frame 4–11, < 10 điểm |

*Số cờ ở trên lấy từ lượt chạy thử với ngưỡng mẫu (`templates/thresholds.yaml`). Nếu P1 chốt ngưỡng khác thì cập nhật lại theo `flags_0N.csv` chính thức.*

## Sequence sạch

`sequence_02`: **0 cờ** trên cả 6 luật. Bảng `track_health_02.csv`: 10/10 track có `size_cv = 0`, `max_yaw_jump_deg = 0`, `median_residual_px` 1.4–4.6 px (dưới 9 px, mức ứng với 0,5°). Trên từng camera, độ lệch trung vị của xe đỗ và xe chạy chênh nhau ≤ 1.5 px (cam01 1.7/2.3, cam03 1.6/3.1, cam05 2.1/2.5). Vì vậy 0 cờ phản ánh dữ liệu sạch thật, không phải do ngưỡng quá lỏng: ở cùng ngưỡng đó, ba sequence còn lại đều bắt được lỗi. Ngưỡng điều chỉnh vì sequence này: *(P1 ghi nếu có)*.

## Phân biệt đồng bộ và calibration

Phân loại xe đỗ / xe chạy theo tốc độ trung vị của track. Phân bố tốc độ tách hẳn hai nhóm: xe đỗ 0.36–0.75 m/s, xe chạy 6.77–13.36 m/s, nên ngưỡng `moving_speed_ms = 1.0` không ảnh hưởng kết quả.

**Calibration: `sequence_01`, `cam03`, từ frame 8.** Xe đỗ track 2/4/5/6 lệch 16.2 / 18.9 / 29.9 / 17.7 px. Xe chạy track 7/8/9/10 lệch 21.7 / 15.7 / 20.6 / 16.7 px. Trung vị cả nhóm: xe đỗ **18.7 px**, xe chạy **20.5 px**, chênh +1.8 px, tức hai nhóm lệch như nhau. Theo thời gian, độ lệch trung vị mỗi frame ở frame 0–7 là 1.2–3.0 px, đến **frame 8 nhảy lên 20.3 px** rồi giữ ở 17.9–20.3 px tới frame 19. Đó là một bước nhảy rồi giữ nguyên. ≈ 19 px ứng với ≈ 1.1° (fx = 1000), vượt tiêu chí lô 0,5° (≈ 9 px). `cam01` (2.4/2.0 px) và `cam05` (2.4/2.2 px) cùng sequence vẫn khớp, nên lỗi chỉ ở cam03. → Mã gốc **`SNS`**.

**Đồng bộ thời gian: `sequence_03`, `cam05`, frame 0–9.** Xe đỗ track 1/3/4/5/6 lệch 4.0 / 1.7 / 2.1 / 1.5 / 1.8 px, trung vị **1.9 px**, tức khớp. Xe chạy track 7/9/8 lệch 10.9 / 7.5 / 20.1 px, trung vị **12.5 px**, chênh **+10.6 px**. Ở frame 10–19, xe đỗ vẫn 1.6–3.6 px còn xe chạy track 7/9 giảm về 5.0 / 4.1 px. `cam01` (2.2/1.7 px) và `cam03` (2.1/2.2 px) không có dấu hiệu này. → Mã gốc **`SNS`** hoặc **`PRC`**. Track 10 (79.8 px, n = 5) và track 8 ở frame 10–19 (81.6 px, n = 6) là trường hợp ghép nhầm detection gần cổng 120 px, nên không dùng làm bằng chứng.

## Bằng chứng số cho các cờ nhãn (chưa mở ảnh, dùng để chọn lượt xem)

- `size_drift` seq01 track 3: `l` = 4.35 m ở frame 0–9, nhảy lên 5.44 m (+25%) ở frame 10–19 và giữ nguyên. Đây là bước nhảy kích thước, không phải trôi dần.
- `implied_speed` seq03 track 4 và 6: ở frame 11 track 4 nằm tại x = 23.0 (l = 4.42), track 6 tại x = 31.5 (l = 4.48). Đến frame 12 hai vị trí và kích thước **đổi chỗ cho nhau** (track 4 → x = 31.5, l = 4.48; track 6 → x = 23.1, l = 4.42). Cả hai đều là xe đỗ (0.55 và 0.45 m/s). 8.5 m / 0.1 s ≈ 84 m/s. Dấu hiệu nhầm ID (ID swap) → `LBL`.
- `yaw_flip` seq03 track 2: yaw = −180° ở frame 4–5, đổi thành 0° ở frame 6–9, rồi quay về −180° ở frame 10–11. Hướng xe bị lật 180° trong 4 frame → `LBL`.
- `size_plausible` seq04 track 5: `l_mean` = 9.50 m, trong khi 40 track còn lại (4 sequence) có `l_mean` từ 4.21 đến 4.90 m. Residual 8.5 px là cao nhất seq04.
- `no_support` seq04 track 90: chỉ có 8 frame, < 10 điểm LiDAR ở frame 4–11, và không có giá trị residual nào (không ghép được với detection 2D nào trong cổng 120 px). Nghi box ma → `LBL`/`MDL`.

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm đã xác nhận; đây là ước lượng).
