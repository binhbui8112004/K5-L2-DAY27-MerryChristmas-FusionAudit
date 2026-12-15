# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: MerryChristmas (lớp K5 · L2)
- Nhánh thực hiện: A
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)
- Phân công máy CVAT: seq01 P1 Bình · seq02 P2 Hưng · seq03 P3 Ngọc · seq04 P4 Long · seq05 P5 Giáp

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `5 / 30` lượt (chi tiết trong `ket-qua/audit_log.csv`, còn dư 25 lượt cho seq01/seq04/seq05)

### 2.1 Ngưỡng chính và căn cứ

| Ngưỡng | Giá trị | Căn cứ (tóm tắt từ `track_health_01..04.csv`) |
| --- | ---: | --- |
| `calib_deg` | 0.5 | Tiêu chí lô, giữ nguyên |
| `calib_min_frames` | 3 | Frame sạch ≤ 0.38°; seq01 cam03 vượt liên tục 12 frame (1.03–1.16°) |
| `moving_px` | 6.0 | Chênh xe chạy − xe đỗ ở cam×seq sạch ≤ 4.5 px; seq03 cam05 6.3–13.8 px |
| `size_cv` | 0.05 | 39/40 track ≤ 0.021; seq01 track 3 = 0.111 |
| `yaw_jump_deg` | 120 | 39/40 track 0°; seq03 track 2 = 180° |
| `v_max_car_ms` | 50 | Track thật ≤ 14.1 m/s; seq03 track 4/6 nhảy 84 m/s |
| `no_support_frames` | 3 | Track thật ≥ 336 điểm/box; seq04 track 90 có 0 điểm suốt 8 frame |

### 2.2 Cờ trên sequence 01–04

| Sequence | Luật | Camera / track | Frame | Số đo | Đã xem → đúng/đã xem | Họ lỗi · mã gốc |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | calib_step | cam03 | 8–19 | 1.10° (≈ 19 px), xe đỗ 18.7 px / xe chạy 20.5 px | chưa kiểm (0/0) | Calibration · `SNS` |
| 01 | size_drift | track 3 | 10–19 | l 4.35 → 5.44 m (+25%) | chưa kiểm (0/0) | Size drift · `LBL` |
| 02 | — | — | — | 0 cờ; residual 1.4–4.6 px, chênh đỗ/chạy ≤ 1.5 px | — | Sạch |
| 03 | moving_only | cam05 | 0–9 | xe đỗ 1.9 px / xe chạy 12.5 px (+10.6) | 1/1 | Đồng bộ · `SNS`/`PRC` |
| 03 | yaw_flip | track 2 | 6–9 | yaw −180° → 0° | 1/1 | Yaw lật · `LBL` |
| 03 | implied_speed | track 4 ↔ 6 | 11–12 | 84 m/s (đổi chỗ 8.5 m / 0.1 s) | 2/2 | ID swap · `LBL` |
| 04 | size_plausible | track 5 | 0–19 | l = 9.50 m (40 track khác 4.21–4.90 m) | chưa kiểm (0/0) | Size bất thường · `LBL` |
| 04 | no_support | track 90 | 4–11 | < 10 điểm LiDAR, không ghép được detection 2D | chưa kiểm (0/0) | Box ma · `LBL`/`MDL` |

**Calibration hay đồng bộ:** seq01 cam03 có xe đỗ và xe chạy lệch như nhau (+1.8 px), độ lệch nhảy từ frame 8 (20.3 px) rồi giữ nguyên, nên là **calibration**. seq03 cam05 có xe đỗ khớp (1.9 px) còn xe chạy lệch 12.5 px, nên là **đồng bộ thời gian**.

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

- Chạy một lần tại commit tag `lock-d27`, không sửa ngưỡng.
- Số cờ theo luật: **3 cờ** — `calib_step` (1 cờ: `cam01` frame 12–19, `0.75 deg`), `implied_speed` (2 cờ: `track 3` = `95 m/s` và `track 8` = `91 m/s` tại frame 14–15, nghi ID swap).
- Cờ đã xác nhận trên CVAT (đúng/đã xem): chưa kiểm (0/0; còn 25/30 lượt mở ảnh để xác nhận trước khi chốt Rework).

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

| Sequence | Đơn vị | Quyết định | Bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03 (frame 8–19) | Hold | 1.10° (xe đỗ 18.7 px / xe chạy 20.5 px), chưa mở ảnh | Mở ≥ 1 lượt CVAT xác nhận calib_step trước khi Rework (`SNS`) |
| 01 | track 3 (frame 10–19) | Hold | l = 4.35 → 5.44 m (+25%, `size_cv` 0.111), chưa mở ảnh | Mở 1 lượt CVAT xác nhận trước khi Rework (`LBL`) |
| 01 | cam01, cam05 (track còn lại) | Release | 2.0–2.4 px, không có cờ | Không có |
| 02 | Cả sequence | Release | 0 cờ; residual 1.4–4.6 px, chênh đỗ/chạy ≤ 1.5 px | Không có |
| 03 | cam05 (frame 0–9) | Rework (`SNS`/`PRC`) | Xe đỗ 1.9 px / xe chạy 12.5 px (+10.6 px), đã xem 1/1 | Đồng bộ lại timestamp cam05 frame 0–9 (chênh < 6 px) |
| 03 | track 2 (6–9), track 4 & 6 (11–12) | Rework (`LBL`) | `yaw_flip` 1/1, `implied_speed` 84 m/s (ID swap) 2/2 | Sửa yaw track 2; gán lại ID liên tục cho track 4 & 6 |
| 04 | track 5 (0–19), track 90 (4–11) | Hold | `l_mean` 9.50 m; `< 10` điểm LiDAR 8 frame, chưa mở ảnh | Mở 1 lượt CVAT/track xác nhận trước khi Rework (`LBL`/`MDL`) |
| 04 | cam01, cam03, cam05 (track còn lại) | Release | 1.8–3.1 px, chênh ≤ 1.1 px | Không có |
| 05 | cam01 (frame 12–19) | Hold | `calib_step` 0.75° (> 0.5°), chưa mở ảnh | Mở ≥ 1 lượt CVAT xác nhận trước khi Rework (`SNS`) |
| 05 | track 3 & 8 (frame 14–15) | Hold | `implied_speed` 95 m/s & 91 m/s (nghi ID swap), chưa mở ảnh | Mở 1 lượt CVAT xác nhận trước khi Rework (`LBL`) |
| 05 | cam03, cam05 (track còn lại) | Release | 0 cờ camera trong `flags_holdout.csv` | Không có |

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- P1 Bình: ngưỡng `thresholds.yaml`, CVAT seq01 · P2 Hưng: chạy `labkit`/`fusion_checks_l2.py`, tag `lock-d27`, hold-out · P3 Ngọc: `audit_log.csv`, `check_report.md`, công cụ `scripts/p3_nhat_ky.py` · P4 Long: `qc6.csv`, `decision.md` · P5 Giáp: điều phối giờ, `group_report.md`, `present.pdf`, CVAT seq05.
- Phần cộng điểm Xưởng tính năng CVAT: Nhóm tập trung hoàn thiện phần lõi nhánh A; chưa nộp phần tùy chọn `ket-qua/cvat_features.md`.
