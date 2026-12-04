"""Chặng 3: đọc kết quả nhãn model trên mẫu 300 tin.

Chạy từ gốc repo:   python -I work/analysis/chang3.py data
Ghi: work/analysis/chang3_so_lieu.json, work/dashboard/bang_tong_hop/C1_nhan_A_B.csv
"""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preclass import load  # noqa: E402

D = load(sys.argv[1])
c = D["c"]
lab = pd.read_csv("work/3-labeling/labels.csv")
x = lab.merge(c[["ma_tin", "ma_hv", "kieu", "is_button", "out_of_scope", "video"]], on="ma_tin")
assert len(x) == 300
out = {}
A = ["neu_y_rieng", "hoi_sau", "tu_hoi", "dap_ngan", "bam_nut", "coc_loc", "ngoai_bai"]
B = ["hieu_khai_niem", "kiem_tra_hieu", "lam_bai", "dinh_huong", "giai_thich_them", "ve_lop_va_ai", "khong_nhu_cau_hoc", "khac"]
out["A"] = {k: int((x.nhan_A == k).sum()) for k in A}
out["B"] = {k: int((x.nhan_B == k).sum()) for k in B}
go = x[~x.is_button]
out["tu_go_n"] = len(go)
out["tu_go_A"] = {k: int((go.nhan_A == k).sum()) for k in A}
# nhóm học sâu (I+C) = neu_y_rieng + hoi_sau
out["sau_pct"] = round(x.nhan_A.isin(["neu_y_rieng", "hoi_sau"]).mean() * 100, 1)
out["khong_hoc_pct"] = round(x.nhan_A.isin(["coc_loc", "ngoai_bai"]).mean() * 100, 1)
# H2: AI từ chối "ngoài bài" thì tin đó là loại gì
oos = x[x.out_of_scope]
out["oos_n"] = len(oos)
out["oos_A"] = oos.nhan_A.value_counts().to_dict()
out["oos_B"] = oos.nhan_B.value_counts().to_dict()
# từ chối nhầm: AI từ chối một tin mà nhãn B là nhu cầu học (không phải khong_nhu_cau_hoc / ve_lop_va_ai)
hoc = ~oos.nhan_B.isin(["khong_nhu_cau_hoc", "ve_lop_va_ai", "khac"])
out["tu_choi_nham"] = {"n": int(hoc.sum()), "tren": len(oos)}
out["bo_sung_n"] = int(x.merge(c[["ma_tin", "supplement"]], on="ma_tin").supplement.sum())
out["bo_sung_bam_nut"] = int(x.merge(c[["ma_tin", "supplement"]], on="ma_tin").query("supplement and nhan_A == 'bam_nut'").shape[0])
# H2 phụ: tin tự viết cuối cùng của mỗi người có bị từ chối không, so với tỷ lệ nền
from preclass import learner_ids  # noqa: E402
sw = c[c.ma_hv.isin(learner_ids(D)) & ~c.is_button].sort_values("t")
out["H2_tin_cuoi_bi_tu_choi"] = round(sw.groupby("ma_hv").out_of_scope.last().mean() * 100, 1)
out["H2_ty_le_nen"] = round(sw.out_of_scope.mean() * 100, 1)
out["H2_n_nguoi"] = int(sw.ma_hv.nunique())
# số người khác nhau trong mẫu
out["nguoi_trong_mau"] = int(x.ma_hv.nunique())
out["top1_nguoi_chiem"] = int(x.ma_hv.value_counts().iloc[0])
# theo khoá: dùng cohort của preclass nếu có
from preclass import cohort  # noqa: E402
x["coh"] = cohort(D, x.ma_hv.tolist()).values
out["theo_khoa"] = {k: {"n": len(g), "sau_pct": round(g.nhan_A.isin(["neu_y_rieng", "hoi_sau"]).mean() * 100, 1),
                        "bam_nut_pct": round((g.nhan_A == "bam_nut").mean() * 100, 1)} for k, g in x.groupby("coh")}
# H1 xét lại: trong số người có tin trong mẫu, người có ≥1 tin học sâu (hoi_sau / neu_y_rieng) có xem hết nhiều hơn?
from preclass import video_pairs  # noqa: E402
sau = set(x[x.nhan_A.isin(["neu_y_rieng", "hoi_sau"])].ma_hv)
ppl = list(set(x.ma_hv))
vp = video_pairs(D, ppl)
vp = vp[vp.len_known]
g = vp.assign(sau=vp.ma_hv.isin(sau)).groupby("sau")
out["H1_sau"] = {("co_tin_sau" if k else "khong"): {"nguoi": int(v.ma_hv.nunique()), "cap": len(v),
                 "xem_het_pct": round((v.cover >= .8).mean() * 100, 1)} for k, v in g}
json.dump(out, open("work/analysis/chang3_so_lieu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
t = pd.concat([pd.DataFrame({"bo": "A", "nhan": list(out["A"]), "so_tin": list(out["A"].values())}),
               pd.DataFrame({"bo": "B", "nhan": list(out["B"]), "so_tin": list(out["B"].values())})])
t["pct"] = (t.so_tin / 300 * 100).round(1)
t.to_csv("work/dashboard/bang_tong_hop/C1_nhan_A_B.csv", index=False, encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
