"""Chặng 3: xuất các lô tin kèm ngữ cảnh để model gắn nhãn.

Chạy từ gốc repo:   python -I work/analysis/chang3_lo.py data <thư_mục_tạm_ngoài_repo>
Các lô CÓ chữ người học, nên chỉ ghi ra thư mục tạm ngoài repo, không commit.
Mẫu 300 tin: pandas sample(300, random_state=300) trên 2.019 tin đã lọc (bỏ dev, labcoach-k3, (không ghi), bỏ 30 tin phiếu tay).
"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preclass import learner_ids, load  # noqa: E402

DATA, OUTDIR = sys.argv[1], sys.argv[2]
os.makedirs(OUTDIR, exist_ok=True)
D = load(DATA)
c = D["c"].sort_values(["ma_hv", "t"]).copy()
ids = learner_ids(D)
hs = pd.read_csv(f"{DATA}/hand_label_sheet.csv", encoding="utf-8-sig")

# tin trước của cùng người, cùng video, cách ≤45 phút
c["prev_txt"] = c.groupby(["ma_hv", "video"]).cau_hoc_vien_viet.shift(1)
c["prev_ans"] = c.groupby(["ma_hv", "video"]).cau_ai_tra_loi.shift(1)
c["prev_gap"] = (c.t - c.groupby(["ma_hv", "video"]).t.shift(1)).dt.total_seconds() / 60
c.loc[~(c.prev_gap <= 45), ["prev_txt", "prev_ans"]] = None

clip = lambda x, k: "" if not isinstance(x, str) else " ".join(x.split())[:k]


def line(r):
    s = f"{r.ma_tin} | {r.kieu} | bam_nut={int(r.is_button)} | TIN: {clip(r.cau_hoc_vien_viet, 300)}"
    if isinstance(r.loi_ai_dang_duoc_tra_loi, str):
        s += f" | AI_DANG_TRA_LOI: {clip(r.loi_ai_dang_duoc_tra_loi, 160)}"
    if isinstance(r.prev_txt, str):
        s += f" | TIN_TRUOC: {clip(r.prev_txt, 120)} → AI: {clip(r.prev_ans, 80)}"
    return s


pool = c[c.ma_hv.isin(ids) & ~c.ma_tin.isin(set(hs.ma_tin))]
sample = pool.sample(300, random_state=300).sort_values("ma_tin")
for i in range(0, 300, 50):
    with open(os.path.join(OUTDIR, f"lo_{i // 50 + 1}.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(line(r) for r in sample.iloc[i:i + 50].itertuples()) + "\n")
with open(os.path.join(OUTDIR, "phieu_30.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(line(r) for r in c[c.ma_tin.isin(set(hs.ma_tin))].set_index("ma_tin").loc[hs.ma_tin].reset_index().itertuples()) + "\n")
sample[["ma_tin"]].to_csv(os.path.join(OUTDIR, "mau_300_ma_tin.csv"), index=False)
print("pool", len(pool), "sample", len(sample))
