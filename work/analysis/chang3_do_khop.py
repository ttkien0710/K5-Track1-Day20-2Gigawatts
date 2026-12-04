"""Chặng 3: đo độ khớp sau khi hai bạn gắn tay xong.

Chạy từ gốc repo:   python -I work/analysis/chang3_do_khop.py [model-30-v2.csv]
Đọc work/3-labeling/hand-labels.csv (cột nhan_nguoi_1, nhan_nguoi_2, nhan_chot) và model-30-v1.csv.
In: khớp người 1 với người 2, khớp model với nhãn chốt (cả 30, tin 1–15, tin 16–30), bảng nhầm lẫn, các tin lệch.
"""
import sys

import pandas as pd

NHAN = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
W = "work/3-labeling"
h = pd.read_csv(f"{W}/hand-labels.csv", dtype=str).fillna("")
for col in ["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]:
    h[col] = h[col].str.strip()
    bad = h[(h[col] != "") & ~h[col].isin(NHAN)]
    if len(bad):
        sys.exit(f"{col} có nhãn lạ: {bad[['ma_tin', col]].values.tolist()}")
if (h[["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]] == "").any().any():
    sys.exit("Chưa gắn đủ 30 tin ở cả ba cột nhan_nguoi_1, nhan_nguoi_2, nhan_chot.")

k = (h.nhan_nguoi_1 == h.nhan_nguoi_2).sum()
print(f"Người 1 với người 2: {k}/30 = {k / 30:.0%}")


def do(file, ten):
    m = pd.read_csv(f"{W}/{file}", dtype=str)
    x = h.merge(m[["ma_tin", "nhan_A"]], on="ma_tin")
    assert len(x) == 30
    ok = x.nhan_chot == x.nhan_A
    print(f"\n{ten}: {ok.sum()}/30 = {ok.mean():.0%} | tin 1–15: {ok[:15].sum()}/15 | tin 16–30: {ok[15:].sum()}/15")
    cm = pd.crosstab(pd.Categorical(x.nhan_chot, NHAN), pd.Categorical(x.nhan_A, NHAN), dropna=False)
    print("Bảng nhầm lẫn (hàng = nhãn chốt, cột = model):")
    print("| | " + " | ".join(NHAN) + " |\n|---|" + "---|" * len(NHAN))
    for r in NHAN:
        print(f"| {r} | " + " | ".join(str(v) if v else "" for v in cm.loc[r]) + " |")
    print("Tin lệch:")
    print(x.loc[~ok, ["stt", "ma_tin", "nhan_chot", "nhan_A"]].to_string(index=False))


do("model-30-v1.csv", "Model v1 với nhãn chốt")
if len(sys.argv) > 1:
    do(sys.argv[1], "Model v2 với nhãn chốt (chỉ tính tin 16–30)")
