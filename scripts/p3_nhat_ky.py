"""Công cụ của Trưởng nhật ký (P3) · Day 27.

Giữ quỹ 30 lượt mở ảnh (<= 3/track, <= 10/sequence), ghi audit_log.csv có kiểm tra,
gợi ý cờ cần mở cho từng luật và sinh bảng precision "đúng/đã xem" + px xe đỗ/xe chạy
vào ket-qua/check_report.md.

  python scripts/p3_nhat_ky.py quy                         # còn bao nhiêu lượt
  python scripts/p3_nhat_ky.py goi-y                       # mỗi luật nên mở cờ nào
  python scripts/p3_nhat_ky.py ghi --seq sequence_03 --frame 12 --track T07 --cam cam01 \
      --reviewer P3 --reason "size_drift 25%" --finding "dung: box dai dan tu frame 12"
  python scripts/p3_nhat_ky.py bao-cao --data data         # cập nhật check_report.md

Mở lại đúng (seq, frame, track, cam) đã ghi thì không tốn lượt nên không ghi thêm dòng.
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["seq", "frame", "track_id", "cam", "reviewer", "reason", "finding"]
BUDGET, PER_TRACK, PER_SEQ = 30, 3, 10
REVIEWERS = {"P1", "P2", "P3", "P4", "P5"}
MACHINE = {"sequence_01": "P1", "sequence_02": "P2", "sequence_03": "P3", "sequence_04": "P4", "sequence_05": "P5"}
RULES = ["calib_step", "moving_only", "size_plausible", "size_drift", "yaw_flip", "implied_speed", "no_support"]
BEGIN, END = "<!-- P3-AUTO:BEGIN -->", "<!-- P3-AUTO:END -->"


def norm_seq(value):
    value = str(value).strip()
    return f"sequence_{int(value):02d}" if value.isdigit() else value


def read_csv(path):
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def load_log(out):
    return read_csv(out / "audit_log.csv")


def ensure_log(out):
    path = out / "audit_log.csv"
    if not path.is_file() or not path.stat().st_size:
        out.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as handle:
            csv.writer(handle).writerow(FIELDS)
    return path


def counts(rows):
    per_seq, per_track = {}, {}
    for r in rows:
        per_seq[r["seq"]] = per_seq.get(r["seq"], 0) + 1
        key = (r["seq"], r["track_id"])
        per_track[key] = per_track.get(key, 0) + 1
    return per_seq, per_track


def flag_files(out):
    files = sorted(out.glob("flags_0[1-4].csv"))
    if (out / "flags_holdout.csv").is_file():
        files.append(out / "flags_holdout.csv")
    return files


def load_flags(out):
    return [{**r, "_file": p.name} for p in flag_files(out) for r in read_csv(p)]


# ---------------------------------------------------------------- quy
def cmd_quy(args):
    rows = load_log(args.out)
    per_seq, per_track = counts(rows)
    used = len(rows)
    print(f"Đã dùng {used}/{BUDGET} lượt · còn {BUDGET - used} (nên chừa {args.reserve} cho sequence_05)")
    for seq in sorted(set(per_seq) | set(MACHINE)):
        n = per_seq.get(seq, 0)
        warn = "  <-- ĐẦY" if n >= PER_SEQ else ""
        print(f"  {seq}: {n}/{PER_SEQ} (máy {MACHINE.get(seq, '?')}){warn}")
    full = [f"{s}/{t}" for (s, t), n in per_track.items() if n >= PER_TRACK]
    if full:
        print("  Track đã hết 3 lượt:", ", ".join(sorted(full)))
    seen = {}
    for r in rows:
        rule = r["reason"].split()[0] if r["reason"].strip() else "?"
        seen[rule] = seen.get(rule, 0) + 1
    if seen:
        print("  Lượt theo luật (từ đầu cột reason):", ", ".join(f"{k}={v}" for k, v in sorted(seen.items())))
    return 0


# ---------------------------------------------------------------- ghi
def cmd_ghi(args):
    path = ensure_log(args.out)
    rows = load_log(args.out)
    new = {"seq": norm_seq(args.seq), "frame": str(args.frame), "track_id": args.track.strip(),
           "cam": args.cam.strip(), "reviewer": args.reviewer.strip().upper(),
           "reason": args.reason.strip(), "finding": args.finding.strip()}
    errors = []
    if not new["track_id"] or not new["reason"] or not new["finding"]:
        errors.append("cần đủ track_id, reason và finding")
    if new["reviewer"] not in REVIEWERS:
        errors.append(f"reviewer phải là một trong {sorted(REVIEWERS)}")
    key = (new["seq"], new["frame"], new["track_id"], new["cam"])
    if any((r["seq"], r["frame"], r["track_id"], r["cam"]) == key for r in rows):
        print(f"Ảnh {key} đã mở trước đó: xem lại không tốn lượt, không ghi thêm dòng.")
        return 0
    per_seq, per_track = counts(rows)
    if len(rows) >= BUDGET:
        errors.append(f"hết quỹ {BUDGET} lượt")
    elif new["seq"] != "sequence_05" and len(rows) >= BUDGET - args.reserve and not args.force:
        errors.append(f"chỉ còn {BUDGET - len(rows)} lượt, đang chừa {args.reserve} cho sequence_05 (thêm --force nếu nhóm đồng ý)")
    if per_seq.get(new["seq"], 0) >= PER_SEQ:
        errors.append(f"{new['seq']} đã dùng {PER_SEQ} lượt")
    if per_track.get((new["seq"], new["track_id"]), 0) >= PER_TRACK:
        errors.append(f"track {new['track_id']} của {new['seq']} đã dùng {PER_TRACK} lượt")
    if errors:
        print("KHÔNG GHI:", "; ".join(errors))
        return 1
    with path.open("a", newline="", encoding="utf-8") as handle:
        csv.DictWriter(handle, fieldnames=FIELDS).writerow(new)
    print(f"Đã ghi lượt {len(rows) + 1}/{BUDGET}: {new['seq']} frame {new['frame']} {new['track_id']} {new['cam']}")
    print("Nhắc P2 điền checked=yes, correct=yes|no vào dòng cờ tương ứng trong flags_0N.csv.")
    return 0


# ---------------------------------------------------------------- goi-y
def cmd_goi_y(args):
    flags = load_flags(args.out)
    if not flags:
        print("Chưa có ket-qua/flags_0N.csv: chờ P2 chạy fusion_checks_l2.py.")
        return 1
    rows = load_log(args.out)
    per_seq, per_track = counts(rows)
    left = BUDGET - len(rows) - args.reserve
    print(f"Còn {left} lượt cho seq 01–04 (đã chừa {args.reserve} cho seq05). Mỗi luật cần ≥ 3 cờ đã xem.\n")
    for rule in RULES:
        mine = [f for f in flags if f["rule"] == rule and f["seq"] != "sequence_05"]
        done = [f for f in mine if f["checked"] == "yes"]
        need = max(0, min(3, len(mine)) - len(done))
        print(f"[{rule}] {len(mine)} cờ · đã xem {len(done)} · cần thêm {need}")
        picked, used_tracks = 0, set()
        # rải đều qua các sequence/track để không dồn quỹ vào một chỗ
        todo = sorted((f for f in mine if f["checked"] != "yes"), key=lambda f: (per_seq.get(f["seq"], 0), f["seq"]))
        for f in todo:
            if picked >= need:
                break
            track = f["track_id"] or "(chọn 1 xe đỗ + 1 xe chạy)"
            if (f["seq"], f["track_id"]) in used_tracks or per_track.get((f["seq"], f["track_id"]), 0) >= PER_TRACK:
                continue
            if per_seq.get(f["seq"], 0) >= PER_SEQ:
                continue
            used_tracks.add((f["seq"], f["track_id"]))
            picked += 1
            print(f"   -> {f['seq']} máy {MACHINE.get(f['seq'])} · frame {f['frame_from']}–{f['frame_to']}"
                  f" · cam {f['cam'] or 'cả 3'} · track {track} · {f['value']}")
    print("\nCờ calib/sync không có track_id: mở 1 xe đỗ và 1 xe chạy cùng camera, ghi track_id của xe đã xem.")
    return 0


# ---------------------------------------------------------------- bao-cao
def precision_table(flags):
    lines = ["| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |",
             "| --- | --- | ---: | ---: | ---: | ---: | --- | --- |"]
    seqs = sorted({f["seq"] for f in flags})
    totals = {}
    for rule in RULES:
        for seq in seqs:
            sub = [f for f in flags if f["rule"] == rule and f["seq"] == seq]
            seen = [f for f in sub if f["checked"] == "yes"]
            ok = sum(f["correct"] == "yes" for f in seen)
            bad = sum(f["correct"] == "no" for f in seen)
            t = totals.setdefault(rule, [0, 0, 0, 0])
            t[0] += len(sub); t[1] += len(seen); t[2] += ok; t[3] += bad
            if not sub:
                continue
            prec = f"{ok}/{len(seen)}" if seen else "chưa xem"
            lines.append(f"| {rule} | {seq} | {len(sub)} | {len(seen)} | {ok} | {bad} | {prec} | |")
    lines.append("| **Tổng theo luật** | | | | | | | |")
    for rule in RULES:
        n, seen, ok, bad = totals.get(rule, [0, 0, 0, 0])
        prec = f"{ok}/{seen}" if seen else ("không có cờ" if not n else "chưa xem")
        note = "" if n == 0 or seen >= min(3, n) else f"cần xem ≥ {min(3, n)}"
        lines.append(f"| {rule} | tất cả | {n} | {seen} | {ok} | {bad} | {prec} | {note} |")
    clean = [s for s in sorted(MACHINE)[:4] if not any(f["seq"] == s for f in flags)]
    return lines, clean


def px_table(data_dir, out, flags):
    """Median px xe đỗ / xe chạy theo seq × cam, và trong khoảng frame của cờ calib/sync."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import numpy as np
    import yaml
    import fusion_checks_l2 as fc

    th_path = out / "thresholds.yaml"
    th = {**fc.DEFAULTS, **(yaml.safe_load(th_path.read_text(encoding="utf-8")) or {})} if th_path.is_file() else dict(fc.DEFAULTS)
    lines = ["| Sequence | Camera | Khoảng frame | Xe đỗ px (n) | Xe chạy px (n) | Chênh (chạy − đỗ) | Gợi ý |",
             "| --- | --- | --- | ---: | ---: | ---: | --- |"]

    def med(values):
        return f"{np.median(values):.1f} ({len(values)})" if values else "– (0)"

    for seq_dir in sorted(Path(data_dir).glob("sequence_0[1-5]")):
        ctx = fc.load_context(seq_dir, th)
        res = ctx["residuals"]
        for cam in sorted(ctx["calib"]["intrinsic"]):
            windows = [("tất cả", None, None)]
            windows += [(f"{f['rule']} {f['frame_from']}–{f['frame_to']}", int(f["frame_from"]), int(f["frame_to"]))
                        for f in flags if f["seq"] == seq_dir.name and f["cam"] == cam
                        and f["rule"] in ("calib_step", "moving_only")]
            for label, lo, hi in windows:
                rows = [r for r in res if r["cam"] == cam and (lo is None or lo <= r["frame"] <= hi)]
                st = [r["px"] for r in rows if not r["moving"]]
                mv = [r["px"] for r in rows if r["moving"]]
                gap = f"{np.median(mv) - np.median(st):+.1f}" if st and mv else "–"
                hint = ""
                if st and mv:
                    s, m = np.median(st), np.median(mv)
                    if s > 9 and abs(m - s) < th["moving_px"]:
                        hint = "đỗ & chạy cùng lệch → calib (SNS)"
                    elif s <= 9 and m - s > th["moving_px"]:
                        hint = "đỗ khớp, chạy lệch → đồng bộ (SNS/PRC)"
                lines.append(f"| {seq_dir.name} | {cam} | {label} | {med(st)} | {med(mv)} | {gap} | {hint} |")
    return lines


def cmd_bao_cao(args):
    flags = load_flags(args.out)
    rows = load_log(args.out)
    per_seq, per_track = counts(rows)
    auto = [BEGIN, "", "## Tự sinh bởi `scripts/p3_nhat_ky.py bao-cao` (chạy lại sẽ ghi đè phần này)", ""]
    auto.append(f"Quỹ mở ảnh: **{len(rows)}/{BUDGET}** lượt; theo sequence: "
                + (", ".join(f"{s} {n}/{PER_SEQ}" for s, n in sorted(per_seq.items())) or "chưa có") + "; "
                + f"track nhiều nhất {max(per_track.values(), default=0)}/{PER_TRACK} lượt.")
    auto.append("")
    if flags:
        table, clean = precision_table(flags)
        auto += ["### Precision theo luật (đúng/đã xem)", ""] + table + [""]
        if clean:
            auto.append("Sequence không có cờ nào: " + ", ".join(clean) + " (xem mục sequence sạch bên dưới).")
            auto.append("")
    else:
        auto += ["_Chưa có flags_0N.csv._", ""]
    if args.data:
        try:
            auto += ["### Độ lệch trung vị xe đỗ / xe chạy theo camera (px, fx = 1000 → 0,5° ≈ 9 px)", ""]
            auto += px_table(args.data, args.out, flags) + [""]
        except (OSError, KeyError, ValueError, ImportError) as exc:
            auto += [f"_Không tính được px từ `{args.data}`: {exc}_", ""]
    auto.append(END)

    path = args.out / "check_report.md"
    if path.is_file():
        text = path.read_text(encoding="utf-8")
    else:
        text = (ROOT / "templates" / "check_report.md").read_text(encoding="utf-8")
    if BEGIN in text and END in text:
        head, rest = text.split(BEGIN, 1)
        text = head + "\n".join(auto) + rest.split(END, 1)[1]
    else:
        text = text.rstrip() + "\n\n" + "\n".join(auto) + "\n"
    path.write_text(text, encoding="utf-8")
    print(f"Đã cập nhật {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")
    return 0


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # console Windows mặc định cp1252
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=ROOT / "ket-qua", help="thư mục ket-qua")
    parser.add_argument("--reserve", type=int, default=5, help="số lượt chừa cho sequence_05 (mặc định 5)")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("quy", help="xem quỹ lượt còn lại")
    g = sub.add_parser("ghi", help="ghi một lượt mở ảnh vào audit_log.csv")
    g.add_argument("--seq", required=True)
    g.add_argument("--frame", required=True)
    g.add_argument("--track", required=True)
    g.add_argument("--cam", default="")
    g.add_argument("--reviewer", required=True)
    g.add_argument("--reason", required=True)
    g.add_argument("--finding", required=True)
    g.add_argument("--force", action="store_true", help="dùng cả phần quỹ chừa cho seq05")
    sub.add_parser("goi-y", help="gợi ý cờ cần mở cho từng luật")
    b = sub.add_parser("bao-cao", help="sinh bảng precision và px vào check_report.md")
    b.add_argument("--data", type=Path, help="thư mục data/ để tính px xe đỗ / xe chạy")
    args = parser.parse_args(argv)
    return {"quy": cmd_quy, "ghi": cmd_ghi, "goi-y": cmd_goi_y, "bao-cao": cmd_bao_cao}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
