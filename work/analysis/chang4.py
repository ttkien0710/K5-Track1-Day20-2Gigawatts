"""Chặng 4: phân nhóm người học bằng số đếm hành vi, so ba tính năng, đọc nhãn A của 4 pro user.

Chạy từ gốc repo:   python -I work/analysis/chang4.py data
Ghi: work/analysis/chang4_so_lieu.json (kèm html_phan_C cho dashboard), work/dashboard/bang_tong_hop/C2_nhom_nguoi_dung.csv
Đọc: work/3-labeling/labels.csv (nhãn mẫu 300 tin), work/analysis/chang4_nhan_A_pro_user.csv (nhãn A mọi tin của 4 pro user)

Nhóm (tính trên 588 người học hoạt động từ 07/10, như N2):
- ngày học thật = ngày có đoạn video được phát, hoặc tự viết tin cho AI, hoặc viết / nhờ nhận xét trong sổ (như N5)
- Ghé qua:      ≤ 1 ngày học thật
- Học chủ động: ≥ 2 ngày học thật VÀ (≥ 5 tin tự viết, không tính tin bấm nút, HOẶC ≥ 2 lần trả lời bạn học AI HOẶC ≥ 1 ý trong Sổ hiểu bài)
- Học đều:      ≥ 2 ngày học thật, còn lại
Video xem hết KHÔNG dùng để chia nhóm, nên so được giữa các nhóm mà không vòng lặp.
"""
import json
import os
import sys
from html import escape

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preclass import COMMON_START, NOTEBOOK_START, cohort, learner_ids, load, video_pairs  # noqa: E402

D = load(sys.argv[1])
L, s, v, c, a, e, n = (D[k] for k in "L s v c a e n".split())
ids = learner_ids(D)
x = pd.concat([D[k][["ma_hv", "date"]] for k in ("s", "v", "c", "n")])
x = x[x.ma_hv.isin(ids) & (x.date >= COMMON_START)]
act = sorted(set(x.ma_hv))
f = v[(v.su_kien == "video_segments_flushed") & v.cac_doan_da_xem.notna()][["ma_hv", "date"]]
w = c[~c.is_button][["ma_hv", "date"]]
nb = pd.concat([e[["ma_hv", "date"]], n[n.su_kien == "so_hieu_bai_reviewed"][["ma_hv", "date"]]])
ld = pd.concat([f, w, nb])
ld = ld[ld.ma_hv.isin(act) & (ld.date >= COMMON_START)].drop_duplicates()

P = pd.DataFrame(index=pd.Index(act, name="ma_hv"))
P["ngay_hoc"] = ld.groupby("ma_hv").size()
vp = video_pairs(D, act)
vp = vp[vp.len_known]
P["cap_mo"] = vp[vp.n_open > 0].groupby("ma_hv").size()
P["video_xem_het"] = vp[vp.cover >= .8].groupby("ma_hv").size()
cc = c[c.ma_hv.isin(act) & (c.date >= COMMON_START)]
P["tu_viet"] = cc[~cc.is_button].groupby("ma_hv").size()
P["tra_loi_ai"] = cc[~cc.is_button & (cc.kieu == "reply")].groupby("ma_hv").size()
P["bam_nut"] = cc[cc.is_button].groupby("ma_hv").size()
P["y_so"] = e[e.ma_hv.isin(act)].groupby("ma_hv").size()
P["thay_loi_ban_hoc_ai"] = a[a.ma_hv.isin(act) & (a.date >= COMMON_START)].groupby("ma_hv").size()
P["mo_so"] = n[n.ma_hv.isin(act) & (n.su_kien == "so_hieu_bai_opened")].groupby("ma_hv").size()
P = P.fillna(0).astype(int)
P["khoa"] = cohort(D, list(P.index)).values
act17 = set(pd.concat([D[k][["ma_hv", "date"]] for k in ("s", "v", "c", "n")]).query("date >= @NOTEBOOK_START").ma_hv)
P["hd_tu_17_11"] = P.index.isin(act17)

pro = (P.ngay_hoc >= 2) & ((P.tu_viet >= 5) | (P.tra_loi_ai >= 2) | (P.y_so >= 1))
P["nhom"] = "Ghé qua"
P.loc[P.ngay_hoc >= 2, "nhom"] = "Học đều"
P.loc[pro, "nhom"] = "Học chủ động"
ORDER = ["Ghé qua", "Học đều", "Học chủ động"]

r1 = lambda z: round(float(z), 1)
rows = []
for g in ORDER:
    q = P[P.nhom == g]
    q17 = q[q.hd_tu_17_11]
    pv = vp[vp.ma_hv.isin(q.index) & (vp.n_open > 0)]
    rows.append({
        "nhom": g, "so_nguoi": len(q), "pct_nguoi_hoat_dong": r1(len(q) / len(P) * 100),
        "pct_K4": r1((q.khoa == "K4").mean() * 100),
        "ngay_hoc_trung_vi": r1(q.ngay_hoc.median()),
        # video
        "pct_xem_het_it_nhat_1_video": r1((q.video_xem_het > 0).mean() * 100),
        "video_xem_het_trung_vi": r1(q.video_xem_het.median()),
        "ty_le_xem_het_cap_da_mo": r1((pv.cover >= .8).mean() * 100), "cap_da_mo": len(pv),
        # trợ giảng AI
        "pct_co_tin_tu_viet": r1((q.tu_viet > 0).mean() * 100),
        "tin_tu_viet_trung_binh": r1(q.tu_viet.mean()),
        "pct_tra_loi_ban_hoc_ai": r1((q.tra_loi_ai > 0).mean() * 100),
        "pct_tung_thay_loi_ban_hoc_ai": r1((q.thay_loi_ban_hoc_ai > 0).mean() * 100),
        "tra_loi_tren_100_loi_hien_ra": r1(q.tra_loi_ai.sum() / max(q.thay_loi_ban_hoc_ai.sum(), 1) * 100),
        "pct_co_bam_nut": r1((q.bam_nut > 0).mean() * 100),
        "tin_bam_nut_trung_binh": r1(q.bam_nut.mean()),
        # sổ hiểu bài: chỉ tính người còn hoạt động từ 17/11 (sổ ra mắt 17/11)
        "nguoi_hd_tu_17_11": len(q17),
        "pct_mo_so": r1((q17.mo_so > 0).mean() * 100) if len(q17) else None,
        "pct_viet_so": r1((q17.y_so > 0).mean() * 100) if len(q17) else None,
    })
T = pd.DataFrame(rows)
T.to_csv("work/dashboard/bang_tong_hop/C2_nhom_nguoi_dung.csv", index=False, encoding="utf-8")

OUT = {"bang": rows, "nguoi_hoat_dong": len(P)}
cp = P[P.nhom == "Học chủ động"]
OUT["chu_dong_vi_sao"] = {"tu_viet_5": int((cp.tu_viet >= 5).sum()), "tra_loi_ai_2": int((cp.tra_loi_ai >= 2).sum()),
                          "y_so_1": int((cp.y_so >= 1).sum())}
OUT["chu_dong_theo_nhom_lop"] = pd.Series(list(cp.index)).map(D["grp"]).value_counts().to_dict()
# tài khoản "nhiều" chỉ vì bấm nút: nhiều tin nhưng không có tin tự viết
OUT["nhieu_tin_chi_bam_nut"] = int(((P.bam_nut >= 10) & (P.tu_viet == 0)).sum())
OUT["nhieu_tin_chi_bam_nut_o_nhom"] = P[(P.bam_nut >= 10) & (P.tu_viet == 0)].nhom.value_counts().to_dict()

# nhãn mẫu 300 tin theo nhóm của người gửi (chỉ người hoạt động)
lab = pd.read_csv("work/3-labeling/labels.csv").merge(c[["ma_tin", "ma_hv"]], on="ma_tin")
lab = lab[lab.ma_hv.isin(P.index)].assign(nhom=lambda d: d.ma_hv.map(P.nhom))
OUT["mau_300_theo_nhom"] = {g: {"tin": int(len(q)), "nguoi": int(q.ma_hv.nunique()),
                                "pct_hoc_sau": r1(q.nhan_A.isin(["hoi_sau", "neu_y_rieng"]).mean() * 100) if len(q) else None,
                                "pct_bam_nut": r1((q.nhan_A == "bam_nut").mean() * 100) if len(q) else None,
                                "pct_khong_de_hoc": r1(q.nhan_A.isin(["coc_loc", "ngoai_bai"]).mean() * 100) if len(q) else None}
                            for g, q in lab.groupby("nhom")}

# 4 pro user
pl = pd.read_csv("work/analysis/chang4_nhan_A_pro_user.csv")
A = ["neu_y_rieng", "hoi_sau", "tu_hoi", "dap_ngan", "bam_nut", "coc_loc", "ngoai_bai"]
OUT["pro_user"] = {}
for h, q in pl.groupby("ma_hv"):
    ct = q.nhan_A.value_counts().reindex(A, fill_value=0).astype(int).to_dict()
    cq = c[c.ma_hv == h]
    vv = v[(v.ma_hv == h) & (v.su_kien == "video_opened")]
    OUT["pro_user"][h] = {"nhom_lop": D["grp"][h], "nhom": P.nhom.get(h), "tin": len(q), "nhan_A": ct,
                          "pct_hoc_sau": r1((ct["hoi_sau"] + ct["neu_y_rieng"]) / len(q) * 100),
                          "ngay_hoc": int(P.ngay_hoc.get(h, 0)), "video_xem_het": int(P.video_xem_het.get(h, 0)),
                          "y_so": int(P.y_so.get(h, 0)), "tra_loi_ai": int((cq.kieu == "reply").sum()),
                          "ngay_nhan_tin": int(cq.date.nunique()),
                          "gio_mo_video_nhieu_nhat": vv.t.dt.hour.value_counts().head(3).index.tolist(),
                          "ngay_dau": str(ld[ld.ma_hv == h].date.min().date()), "ngay_cuoi": str(ld[ld.ma_hv == h].date.max().date()),
                          "tu_choi": int(cq.out_of_scope.sum()), "bo_sung_ngoai_bai": int(cq.supplement.sum())}
allp = pl.nhan_A.value_counts()
OUT["pro_user_tong"] = {"tin": len(pl), "pct_hoc_sau": r1(allp.reindex(["hoi_sau", "neu_y_rieng"]).fillna(0).sum() / len(pl) * 100)}

# ---------------------------------------------------------------- phần C cho dashboard (HTML tĩnh, chỉ số tổng hợp)
C1, C2, C3 = "#257de0", "#f47230", "#00b894"
COL = {"Ghé qua": "#9aa5b1", "Học đều": C1, "Học chủ động": C2}
vn = lambda z, d=1: (f"{z:,.{d}f}").replace(",", "X").replace(".", ",").replace("X", ".")


def bars(metric, title, unit="%", note=""):
    mx = max(r[metric] or 0 for r in rows) or 1
    h = f'<div class="card"><h3>{escape(title)}</h3>'
    if note:
        h += f'<p class="q">{escape(note)}</p>'
    h += '<svg viewBox="0 0 520 130" width="100%" role="img" aria-label="' + escape(title) + '">'
    for i, r in enumerate(rows):
        val = r[metric] or 0
        y = 12 + i * 38
        wbar = 300 * val / mx
        h += (f'<text x="0" y="{y + 17}" class="lab">{escape(r["nhom"])}</text>'
              f'<rect x="120" y="{y}" width="{wbar:.1f}" height="24" rx="3" fill="{COL[r["nhom"]]}"/>'
              f'<text x="{126 + wbar:.1f}" y="{y + 17}" class="lab"><tspan font-weight="600">{vn(val)}{unit}</tspan></text>')
    return h + "</svg></div>"


trs = "".join(
    f'<tr><td><span class="sw" style="background:{COL[r["nhom"]]}"></span>{escape(r["nhom"])}</td>'
    f'<td style="text-align:right">{vn(r["so_nguoi"], 0)}</td><td style="text-align:right">{vn(r["pct_nguoi_hoat_dong"])}%</td>'
    f'<td style="text-align:right">{vn(r["ty_le_xem_het_cap_da_mo"])}%</td><td style="text-align:right">{vn(r["tin_tu_viet_trung_binh"])}</td>'
    f'<td style="text-align:right">{vn(r["pct_co_bam_nut"])}%</td>'
    f'<td style="text-align:right">{"–" if r["pct_viet_so"] is None else vn(r["pct_viet_so"]) + "%"}</td></tr>' for r in rows)
pu = OUT["pro_user"]
pro_rows = "".join(
    f'<tr><td><code>{h}</code></td><td style="text-align:right">{d["tin"]}</td><td style="text-align:right">{d["nhan_A"]["neu_y_rieng"] + d["nhan_A"]["hoi_sau"]}</td>'
    f'<td style="text-align:right">{d["nhan_A"]["bam_nut"]}</td><td style="text-align:right">{d["nhan_A"]["coc_loc"] + d["nhan_A"]["ngoai_bai"]}</td>'
    f'<td style="text-align:right">{vn(d["pct_hoc_sau"])}%</td></tr>' for h, d in sorted(pu.items(), key=lambda kv: -kv[1]["pct_hoc_sau"]))
m3 = OUT["mau_300_theo_nhom"]
html = f'''<div class="row">
<div class="card"><h3>Ba nhóm người học và cách họ dùng ba tính năng</h3>
<p class="q">{vn(len(P), 0)} người học hoạt động từ 07/10. Ghé qua: ≤1 ngày học thật. Học chủ động: ≥2 ngày học thật và (≥5 tin tự viết, hoặc ≥2 lần trả lời bạn học AI, hoặc ≥1 ý trong sổ). Học đều: ≥2 ngày học thật, còn lại.</p>
<table><tr><th>Nhóm</th><th style="text-align:right">Người</th><th style="text-align:right">% hoạt động</th><th style="text-align:right">Xem hết (cặp đã mở)</th><th style="text-align:right">Tin tự viết / người</th><th style="text-align:right">Có bấm nút</th><th style="text-align:right">Viết sổ (từ 17/11)</th></tr>{trs}</table>
<p class="note">Xem hết <b>không</b> dùng để chia nhóm, nên so được: Học chủ động xem hết {vn(rows[2]["ty_le_xem_het_cap_da_mo"])}% cặp đã mở, Học đều {vn(rows[1]["ty_le_xem_het_cap_da_mo"])}%, Ghé qua {vn(rows[0]["ty_le_xem_het_cap_da_mo"])}%. Ghé qua chiếm {vn(rows[0]["pct_nguoi_hoat_dong"])}% người hoạt động.</p></div>
{bars("ty_le_xem_het_cap_da_mo", "Tỷ lệ xem hết theo nhóm", note="Cặp người × video đã mở, luật ≥80% như N3")}
</div>
<div class="row">
<div class="card"><h3>4 pro user: chủ động, nhưng có sâu không?</h3>
<p class="q">Nhãn A cho mọi tin của 4 người (bộ nhãn Chặng 3). Học sâu = <code>hoi_sau</code> + <code>neu_y_rieng</code>.</p>
<table><tr><th>Mã</th><th style="text-align:right">Tin</th><th style="text-align:right">Học sâu</th><th style="text-align:right">Bấm nút</th><th style="text-align:right">Cộc lốc / ngoài bài</th><th style="text-align:right">% học sâu</th></tr>{pro_rows}</table>
<p class="note">Cả 4 người cùng nhắn nhiều, nhưng tỷ lệ tin học sâu chênh từ {vn(min(d["pct_hoc_sau"] for d in pu.values()))}% tới {vn(max(d["pct_hoc_sau"] for d in pu.values()))}%. Trên mẫu 300 tin, tin của nhóm Học chủ động có {vn(m3["Học chủ động"]["pct_hoc_sau"])}% học sâu, của nhóm Học đều {vn(m3["Học đều"]["pct_hoc_sau"])}%.</p></div>
{bars("pct_tra_loi_ban_hoc_ai", "Đã từng trả lời bạn học AI", note=f"Dù {vn(rows[1]['pct_tung_thay_loi_ban_hoc_ai'])}% người Học đều đã thấy ít nhất 1 lời bạn học AI. Trả lời là một điều kiện vào nhóm chủ động, nên chỉ để mô tả")}
</div>'''
OUT["html_phan_C"] = html
json.dump(OUT, open("work/analysis/chang4_so_lieu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(T.to_string())
print(json.dumps({k: v_ for k, v_ in OUT.items() if k not in ("html_phan_C", "bang")}, ensure_ascii=False, indent=1))
