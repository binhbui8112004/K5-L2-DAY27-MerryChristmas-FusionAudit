# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): MerryChristmas (mã task CVAT: `MERRYCHRISTMAS`)
- Lớp / Level: K5 · L2
- Nhánh thực hiện: A
- Repo nhóm: `K5-L2-DAY27-MerryChristmas-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Bùi Quốc Bình | 2A202603260 | binhbui8112004@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố); máy CVAT `sequence_01` |
|   2 | Phạm Võ Quang Hưng | 2A202603259 | (tự điền) | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp), Git/tag `lock-d27`, hold-out; máy CVAT `sequence_02` |
|   3 | Nguyễn Thị Ngọc | 2A202603236 | (tự điền) | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt, `check_report.md`); máy CVAT `sequence_03` |
|   4 | Nguyễn Công Bảo Long | 2A202603297 | blong8444@gmail.com| P4 | Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số); máy CVAT `sequence_04` |
|   5 | Phan Đình Giáp | 2A202603252 | (tự điền) | P5 | Điều phối (giữ giờ, 5 slide `present.pdf`, `group_report.md`); máy CVAT `sequence_05` |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 1, 2, 3, 4, 5, 6 (tốc độ trung vị 0.36–0.58 m/s)
- Xe chạy track: 7, 8, 9, 10 (6.77–13.36 m/s)
- Nhân chứng đang bất đồng (nếu có): ở frame 0 cả ba nhân chứng đồng ý trên cam01/cam03/cam05: cuboid ôm điểm LiDAR (≥ 345 điểm/box) và hình chiếu khớp ảnh (lệch trung vị cam03 1.2 px ≈ 0.07°). Bất đồng chỉ xuất hiện về sau: cam03 từ frame 8 lệch ≈ 19 px (calib, `flags_01` dòng 1) và track 3 đổi kích thước từ frame 10.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
