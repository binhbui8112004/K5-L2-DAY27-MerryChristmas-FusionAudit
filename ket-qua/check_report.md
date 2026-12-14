# Bảng đúng/sai của bộ kiểm tra · Day 27

Người giữ tệp: P3 (Trưởng nhật ký). Nguồn số liệu: `ket-qua/flags_01..04.csv` (cột `checked`/`correct` do P2 điền), `ket-qua/audit_log.csv` (P3 ghi) và độ lệch chiếu cuboid → detection 2D tính bằng `residuals()` của `fusion_checks_l2.py`. Bảng tự sinh ở cuối tệp tạo bằng:

```sh
python scripts/p3_nhat_ky.py bao-cao --data data
```

## Precision theo luật (đúng/đã xem)

*Cập nhật theo `audit_log.csv`. Luật chưa xem ghi "chưa kiểm" (đang chờ lượt xem seq01 của P1, seq04 của P4).*

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 0 | | | chưa kiểm | cam03 frame 8–19, 1.10° |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 frame 3: xe đỗ track 3 khớp, xe chạy track 8 lệch (audit dòng 4–5) |
| size_plausible | 04 | 1 | 0 | | | chưa kiểm | track 5, l = 9.50 m |
| size_drift | 01 | 1 | 0 | | | chưa kiểm | track 3, l 4.35 → 5.44 m từ frame 10 |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 | track 2: hướng quay ngược từ frame 6 (audit dòng 3) |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | track 4 ↔ 6 đổi ID từ frame 12 (audit dòng 1–2) |
| no_support | 04 | 1 | 0 | | | chưa kiểm | track 90, frame 4–11, < 10 điểm |

*Số cờ khớp `flags_01..04.csv` chạy với ngưỡng nhóm đã chốt (`ket-qua/thresholds.yaml`, commit dfc33ed).*

## Sequence sạch

`sequence_02`: **0 cờ** trên cả 6 luật. Bảng `track_health_02.csv`: 10/10 track có `size_cv = 0`, `max_yaw_jump_deg = 0`, `median_residual_px` 1.4–4.6 px (dưới 9 px, mức ứng với 0,5°). Trên từng camera, độ lệch trung vị của xe đỗ và xe chạy chênh nhau ≤ 1.5 px (cam01 1.7/2.3, cam03 1.6/3.1, cam05 2.1/2.5). Vì vậy 0 cờ phản ánh dữ liệu sạch thật, không phải do ngưỡng quá lỏng: ở cùng ngưỡng đó, ba sequence còn lại đều bắt được lỗi. P1 rà soát phân bố số liệu của sequence_02 và không đề xuất chỉnh ngưỡng sau khi khóa: cả 10/10 track có `size_cv = 0`, `max_yaw_jump_deg = 0`, residual 1.4–4.6 px; chênh trung vị xe chạy − xe đỗ ở ba camera chỉ 0.4–1.5 px. Các ngưỡng đã khóa vì vậy vẫn tách được các đuôi lỗi ở sequence_01/03/04 mà không gắn cờ sequence sạch.

## Phân biệt đồng bộ và calibration

Phân loại xe đỗ / xe chạy theo tốc độ trung vị của track. Phân bố tốc độ tách hẳn hai nhóm: xe đỗ 0.36–0.75 m/s, xe chạy 6.77–13.36 m/s, nên ngưỡng `moving_speed_ms = 3.0` của nhóm (hay 1.0 của mẫu) không ảnh hưởng kết quả.

**Calibration: `sequence_01`, `cam03`, từ frame 8.** Xe đỗ track 2/4/5/6 lệch 16.2 / 18.9 / 29.9 / 17.7 px. Xe chạy track 7/8/9/10 lệch 21.7 / 15.7 / 20.6 / 16.7 px. Trung vị cả nhóm: xe đỗ **18.7 px**, xe chạy **20.5 px**, chênh +1.8 px, tức hai nhóm lệch như nhau. Theo thời gian, độ lệch trung vị mỗi frame ở frame 0–7 là 1.2–3.0 px, đến **frame 8 nhảy lên 20.3 px** rồi giữ ở 17.9–20.3 px tới frame 19. Đó là một bước nhảy rồi giữ nguyên. ≈ 19 px ứng với ≈ 1.1° (fx = 1000), vượt tiêu chí lô 0,5° (≈ 9 px). `cam01` (2.4/2.0 px) và `cam05` (2.4/2.2 px) cùng sequence vẫn khớp, nên lỗi chỉ ở cam03. → Mã gốc **`SNS`**.

**Đồng bộ thời gian: `sequence_03`, `cam05`, frame 0–9.** Xe đỗ track 1/3/4/5/6 lệch 4.0 / 1.7 / 2.1 / 1.5 / 1.8 px, trung vị **1.9 px**, tức khớp. Xe chạy track 7/9/8 lệch 10.9 / 7.5 / 20.1 px, trung vị **12.5 px**, chênh **+10.6 px**. Ở frame 10–19, xe đỗ vẫn 1.6–3.6 px còn xe chạy track 7/9 giảm về 5.0 / 4.1 px. `cam01` (2.2/1.7 px) và `cam03` (2.1/2.2 px) không có dấu hiệu này. → Mã gốc **`SNS`** hoặc **`PRC`**. Track 10 (79.8 px, n = 5) và track 8 ở frame 10–19 (81.6 px, n = 6) là trường hợp ghép nhầm detection gần cổng 120 px, nên không dùng làm bằng chứng.

## Bằng chứng số cho các cờ nhãn (chưa mở ảnh, dùng để chọn lượt xem)

- `size_drift` seq01 track 3: `l` = 4.35 m ở frame 0–9, nhảy lên 5.44 m (+25%) ở frame 10–19 và giữ nguyên. Đây là bước nhảy kích thước, không phải trôi dần.
- `implied_speed` seq03 track 4 và 6: ở frame 11 track 4 nằm tại x = 23.0 (l = 4.42), track 6 tại x = 31.5 (l = 4.48). Đến frame 12 hai vị trí và kích thước **đổi chỗ cho nhau** (track 4 → x = 31.5, l = 4.48; track 6 → x = 23.1, l = 4.42). Cả hai đều là xe đỗ (0.55 và 0.45 m/s). 8.5 m / 0.1 s ≈ 84 m/s. Dấu hiệu nhầm ID (ID swap) → `LBL`.
- `yaw_flip` seq03 track 2: yaw = −180° ở frame 4–5, đổi thành 0° ở frame 6–9, rồi quay về −180° ở frame 10–11. Hướng xe bị lật 180° trong 4 frame → `LBL`.
- `size_plausible` seq04 track 5: `l_mean` = 9.50 m, trong khi 40 track còn lại (4 sequence) có `l_mean` từ 4.21 đến 4.90 m. Residual 8.5 px là cao nhất seq04.
- `no_support` seq04 track 90: chỉ có 8 frame, < 10 điểm LiDAR ở frame 4–11, và không có giá trị residual nào (không ghép được với detection 2D nào trong cổng 120 px). Nghi box ma → `LBL`/`MDL`.

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm đã xác nhận; đây là ước lượng).

<!-- P3-AUTO:BEGIN -->

## Tự sinh bởi `scripts/p3_nhat_ky.py bao-cao` (chạy lại sẽ ghi đè phần này)

Quỹ mở ảnh: **5/30** lượt; theo sequence: sequence_03 5/10; track nhiều nhất 1/3 lượt.

### Precision theo luật (đúng/đã xem)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 0 | 0 | 0 | chưa xem | |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | |
| size_plausible | sequence_04 | 1 | 0 | 0 | 0 | chưa xem | |
| size_drift | sequence_01 | 1 | 0 | 0 | 0 | chưa xem | |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | |
| no_support | sequence_04 | 1 | 0 | 0 | 0 | chưa xem | |
| **Tổng theo luật** | | | | | | | |
| calib_step | tất cả | 1 | 0 | 0 | 0 | chưa xem | cần xem ≥ 1 |
| moving_only | tất cả | 1 | 1 | 1 | 0 | 1/1 |  |
| size_plausible | tất cả | 1 | 0 | 0 | 0 | chưa xem | cần xem ≥ 1 |
| size_drift | tất cả | 1 | 0 | 0 | 0 | chưa xem | cần xem ≥ 1 |
| yaw_flip | tất cả | 1 | 1 | 1 | 0 | 1/1 |  |
| implied_speed | tất cả | 2 | 2 | 2 | 0 | 2/2 |  |
| no_support | tất cả | 1 | 0 | 0 | 0 | chưa xem | cần xem ≥ 1 |

Sequence không có cờ nào: sequence_02 (xem mục sequence sạch bên dưới).

### Độ lệch trung vị xe đỗ / xe chạy theo camera (px, fx = 1000 → 0,5° ≈ 9 px)

| Sequence | Camera | Khoảng frame | Xe đỗ px (n) | Xe chạy px (n) | Chênh (chạy − đỗ) | Gợi ý |
| --- | --- | --- | ---: | ---: | ---: | --- |
| sequence_01 | cam01 | tất cả | 2.4 (120) | 2.0 (69) | -0.4 |  |
| sequence_01 | cam03 | tất cả | 15.8 (80) | 13.3 (69) | -2.6 | đỗ & chạy cùng lệch → calib (SNS) |
| sequence_01 | cam03 | calib_step 8–19 | 18.7 (48) | 20.5 (37) | +1.8 | đỗ & chạy cùng lệch → calib (SNS) |
| sequence_01 | cam05 | tất cả | 2.4 (100) | 2.2 (60) | -0.3 |  |
| sequence_02 | cam01 | tất cả | 1.7 (100) | 2.3 (70) | +0.6 |  |
| sequence_02 | cam03 | tất cả | 1.6 (60) | 3.1 (71) | +1.5 |  |
| sequence_02 | cam05 | tất cả | 2.1 (80) | 2.5 (60) | +0.4 |  |
| sequence_03 | cam01 | tất cả | 2.2 (120) | 1.7 (69) | -0.5 |  |
| sequence_03 | cam03 | tất cả | 2.1 (80) | 2.2 (69) | +0.2 |  |
| sequence_03 | cam05 | tất cả | 2.1 (100) | 9.6 (61) | +7.5 | đỗ khớp, chạy lệch → đồng bộ (SNS/PRC) |
| sequence_03 | cam05 | moving_only 0–9 | 1.9 (50) | 12.5 (35) | +10.6 | đỗ khớp, chạy lệch → đồng bộ (SNS/PRC) |
| sequence_04 | cam01 | tất cả | 2.6 (120) | 2.1 (76) | -0.5 |  |
| sequence_04 | cam03 | tất cả | 1.8 (60) | 2.9 (76) | +1.1 |  |
| sequence_04 | cam05 | tất cả | 3.1 (80) | 2.3 (63) | -0.8 |  |

<!-- P3-AUTO:END -->
