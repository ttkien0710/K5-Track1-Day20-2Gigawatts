"""Chặng 2: tính bộ metric, 5 ngã rẽ, số cho dashboard.

Chạy từ gốc repo:   python -I work/analysis/chang2.py data
Ghi ra:
  work/analysis/chang2_so_lieu.json         mọi con số dùng trong 2-metrics-dashboard.md
  work/dashboard/bang_tong_hop/*.csv         bảng đã tổng hợp cho dashboard (không có data gốc, không có chữ người học)
  work/analysis/kiem_tay_10_cap.md           10 cặp người × video ngẫu nhiên để kiểm tay luật "xem hết"
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preclass import (COMMON_START, NOTEBOOK_START, cohort, learner_ids, load, per_open,  # noqa: E402
                      parse_segments, union_len, video_pairs)

pd.options.mode.chained_assignment = None
DATA = sys.argv[1] if len(sys.argv) > 1 else "data"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # work/
TAB = os.path.join(ROOT, "dashboard", "bang_tong_hop")
os.makedirs(TAB, exist_ok=True)

D = load(DATA)
L, s, v, c, a, e, n, V = (D[k] for k in ["L", "s", "v", "c", "a", "e", "n", "V"])
OUT = {}
r3 = lambda x: round(float(x), 3)


def learner_days(ids, start=None, files=("s", "v", "c", "n")):
    """Ngày có ít nhất một dấu vết do người học làm (02, 04, 05, 08). 06 là lời AI hiện ra nên không tính."""
    x = pd.concat([D[k][["ma_hv", "date"]] for k in files])
    x = x[x.ma_hv.isin(ids)]
    if start:
        x = x[x.date >= start]
    return x.drop_duplicates()


def learning_days(ids):
    """Ngày có học thật: có đoạn video được phát, hoặc tự viết tin cho AI, hoặc viết hay nhờ nhận xét trong sổ."""
    f = v[(v.su_kien == "video_segments_flushed") & v.cac_doan_da_xem.notna()][["ma_hv", "date"]]
    w = c[~c.is_button][["ma_hv", "date"]]
    nb = pd.concat([e[["ma_hv", "date"]], n[n.su_kien == "so_hieu_bai_reviewed"][["ma_hv", "date"]]])
    x = pd.concat([f, w, nb])
    return x[x.ma_hv.isin(ids)].drop_duplicates()


# ---------------------------------------------------------------- N1 · lọc tài khoản
ids_f0, ids_f1, ids_f2 = set(L.ma_hv), learner_ids(D, False), learner_ids(D, True)
grp_counts = L.nhom_lop.value_counts().to_dict()
n1 = {"so_tai_khoan": {"F0_khong_loc": len(ids_f0), "F1_bo_dev_labcoach": len(ids_f1), "F2_bo_them_khong_ghi": len(ids_f2)},
      "nhom_lop": grp_counts}
for name, ids in [("F0", ids_f0), ("F1", ids_f1), ("F2", ids_f2)]:
    act_ = set(learner_days(ids, COMMON_START).ma_hv)
    pk_ = video_pairs(D, act_)
    pk_ = pk_[pk_.len_known & (pk_.n_open > 0)]
    cw = c[c.ma_hv.isin(act_) & (c.date >= COMMON_START)]
    sw = cw[~cw.is_button]
    top10 = cw.groupby("ma_hv").size().sort_values(ascending=False).head(10)
    n1[name] = {"nguoi_hoat_dong": len(act_), "ty_le_xem_het_cap": r3((pk_.cover >= .8).mean()),
                "nguoi_tu_viet_tin": sw.ma_hv.nunique(), "ty_le_tu_viet": r3(sw.ma_hv.nunique() / len(act_)),
                "so_tin": len(cw), "so_tin_tu_viet": len(sw),
                "top10_nguoi_nhan_nhieu_nhat_la_dev": int(top10.index.map(D["grp"]).isin(["dev"]).sum()),
                "dong_video_moi_nguoi": round(v[v.ma_hv.isin(act_)].shape[0] / len(act_), 1)}
active_by_group = {}
for gname in ["dev", "labcoach-k3", "(không ghi)"]:
    g_ids = set(L[L.nhom_lop == gname].ma_hv)
    active_by_group[gname] = {"tai_khoan": len(g_ids), "co_dau_vet": len(learner_days(g_ids).ma_hv.unique()),
                              "tin_nhan": int(c.ma_hv.isin(g_ids).sum()), "dong_video": int(v.ma_hv.isin(g_ids).sum())}
n1["nhom_nghi_van"] = active_by_group
n1["khong_ghi_ngay_tao"] = L[L.nhom_lop == "(không ghi)"].ngay_tao_tai_khoan.value_counts().to_dict()
OUT["N1"] = n1

ids = ids_f2  # phương án chọn
ever = set(learner_days(ids).ma_hv)
OUT["tai_khoan_chua_tung_dung"] = {"so": len(ids - set(learner_days(ids, files=("s", "v", "c", "n")).ma_hv) - set(a[a.ma_hv.isin(ids)].ma_hv) - set(e[e.ma_hv.isin(ids)].ma_hv)),
                                   "tren": len(ids)}
by_group_active = pd.Series(list(ever)).map(D["grp"]).value_counts()
OUT["co_dau_vet_theo_nhom"] = {g: f"{int(by_group_active.get(g, 0))}/{int((L.nhom_lop == g).sum())}" for g in ["AI20K Level 3-4", "AI20K Level 2", "3A", "3B", "2A", "2B"]}

# ---------------------------------------------------------------- N2 · ai là người hoạt động
act_full = set(learner_days(ids, None, files=("s", "v", "c", "a", "e", "n")).ma_hv)
act = set(learner_days(ids, COMMON_START).ma_hv)  # phương án chọn
chat_ids, sess_ids = set(c[c.ma_hv.isin(ids)].ma_hv), set(s[s.ma_hv.isin(ids)].ma_hv)
OUT["N2"] = {"A_toan_bo_moi_file_10_09": len(act_full), "B_hanh_dong_nguoi_hoc_tu_07_10": len(act),
             "chi_hoat_dong_truoc_07_10": len(act_full - act),
             "chi_hoat_dong_truoc_07_10_theo_khoa": cohort(D, list(act_full - act)).value_counts().to_dict(),
             "co_chat_khong_co_dong_02": len(chat_ids - sess_ids), "nguoi_co_chat": len(chat_ids),
             "theo_khoa_B": cohort(D, list(act)).value_counts().to_dict(),
             "ty_le_tren_tai_khoan_lop": {"A": r3(len(act_full) / len(ids)), "B": r3(len(act) / len(ids))}}
ai20k = sorted(h for h in act if str(D["grp"][h]).startswith("AI20K"))
k4 = sorted(h for h in act if D["grp"][h] in ("3A", "3B"))

# ---------------------------------------------------------------- N3 · xem hết
p = video_pairs(D, act)
pk = p[p.len_known & (p.n_open > 0)]
po = per_open(D, act)
po = po[po["len"].notna()]
lr = pk.groupby("ma_hv").agg(any80=("cover", lambda x: (x >= .8).any()), anyend=("ended", "any"))
OUT["N3"] = {
    "cap_nguoi_video": len(pk), "cap_khong_co_do_dai": int((~p.len_known).sum()), "luot_mo": len(po),
    "cap_phu_80": r3((pk.cover >= .8).mean()), "cap_video_ended": r3(pk.ended.mean()),
    "luot_mo_phu_80": r3((po.cover >= .8).mean()), "luot_mo_video_ended": r3(po.ended.mean()),
    "nguong": {str(t): r3((pk.cover >= t).mean()) for t in (.5, .8, .9, .95)},
    "cong_thang_doan_trung_>=80": r3((pk.cov_naive >= .8).mean()), "cong_thang_>100pct": int((pk.cov_naive > 1).sum()),
    "ended_nhung_phu_<80": int((pk.ended & (pk.cover < .8)).sum()), "ended_nhung_phu_<50": int((pk.ended & (pk.cover < .5)).sum()),
    "phu_>=80_khong_ended": int(((pk.cover >= .8) & ~pk.ended).sum()),
    "nguoi_xem_het_it_nhat_1_video": r3(lr.any80.mean()), "nguoi_co_mo_video": len(lr),
}
# luot mo bat dau giua video (mo_tu_giay > 0) dan toi ended
op = v[(v.su_kien == "video_opened") & v.ma_hv.isin(act)]
OUT["N3"]["luot_mo_tu_giua_video"] = int((op.mo_tu_giay.astype(float) > 0).sum())

# ---------------------------------------------------------------- N4 · Sổ hiểu bài
act17 = set(learner_days(ids, NOTEBOOK_START).ma_hv)
nb_open = set(n[(n.su_kien == "so_hieu_bai_opened") & n.ma_hv.isin(ids)].ma_hv)
nb_write = set(e[e.ma_hv.isin(ids)].ma_hv)
ee = e[e.ma_hv.isin(ids)]
OUT["N4"] = {"mo_so": len(nb_open), "viet_it_nhat_1_y": len(nb_write),
             "mau_so": {"tai_khoan_lop": len(ids), "hoat_dong_07_10": len(act), "hoat_dong_tu_17_11": len(act17)},
             "mo": {"tren_tai_khoan": r3(len(nb_open) / len(ids)), "tren_hoat_dong": r3(len(nb_open) / len(act)), "tren_hoat_dong_17_11": r3(len(nb_open & act17) / len(act17))},
             "viet": {"tren_tai_khoan": r3(len(nb_write) / len(ids)), "tren_hoat_dong": r3(len(nb_write) / len(act)), "tren_hoat_dong_17_11": r3(len(nb_write & act17) / len(act17))},
             "so_y": len(ee), "y_viet_lai_sau_nhan_xet": r3((ee.so_lan_nho_nhan_xet.astype(float) >= 2).mean()),
             "nguoi_viet_lai": int(ee[ee.so_lan_nho_nhan_xet.astype(float) >= 2].ma_hv.nunique()),
             "nhan_xet_co_phan_can_sua": r3(ee.snoop_nhan_xet.fillna("").str.split("|").map(lambda x: len(x) > 1 and x[1].strip() != "").mean())}

# ---------------------------------------------------------------- N5 · quay lại (khoá AI20K)
anyday = learner_days(ids)
lday = learning_days(ids)
sday = s[(s.su_kien == "session_started") & s.ma_hv.isin(ids)][["ma_hv", "date"]].drop_duplicates()
first = anyday[anyday.ma_hv.isin(ai20k)].groupby("ma_hv").date.min()
base_w1 = first[first <= "2026-11-16"]   # có đủ 14 ngày để xét tuần 1
base_w2 = first[first <= "2026-11-10"]   # có đủ 21 ngày để xét tuần 2


def ret(days_df, base, k):
    x = days_df[days_df.ma_hv.isin(base.index)].copy()
    x["d"] = (x.date - x.ma_hv.map(base)).dt.days
    return x[(x.d >= 7 * k) & (x.d < 7 * k + 7)].ma_hv.nunique() / len(base)


fr = pd.DataFrame({"phien": s[(s.su_kien == "session_started") & s.ma_hv.isin(ai20k)].groupby("ma_hv").size(),
                   "ngay": anyday[anyday.ma_hv.isin(ai20k)].groupby("ma_hv").date.nunique()}).fillna(0)
ld_ai = lday[lday.ma_hv.isin(ai20k)].merge(sday, how="left", indicator=True)
OUT["N5"] = {"mau_so_W1": len(base_w1), "mau_so_W2": len(base_w2),
             "W1_theo_session_started": r3(ret(sday, base_w1, 1)), "W1_theo_ngay_hoc_that": r3(ret(lday, base_w1, 1)),
             "W1_theo_moi_dau_vet": r3(ret(anyday, base_w1, 1)),
             "W2_theo_session_started": r3(ret(sday, base_w2, 2)), "W2_theo_ngay_hoc_that": r3(ret(lday, base_w2, 2)),
             "TB_phien_moi_nguoi": round(fr.phien.mean(), 2), "TB_ngay_hoat_dong_moi_nguoi": round(fr.ngay.mean(), 2),
             "nguoi_co_ngay_nhieu_hon_phien": int((fr.ngay > fr.phien).sum()), "nguoi_AI20K": len(fr),
             "ngay_hoc_that_khong_co_session_started": r3((ld_ai._merge == "left_only").mean()), "so_ngay_hoc_that": len(ld_ai)}

# ---------------------------------------------------------------- Activation, North Star, chỉ báo sớm, canh chừng
st = anyday[anyday.ma_hv.isin(ai20k)].groupby("ma_hv").date.min()
pc = p[p.len_known]
flush_day = v[(v.su_kien == "video_segments_flushed") & v.cac_doan_da_xem.notna()][["ma_hv", "video", "date", "t"]]
comp_first = pc[pc.cover >= .8][["ma_hv", "video"]].merge(flush_day, on=["ma_hv", "video"]).groupby("ma_hv").date.min()
selfw = c[~c.is_button & c.ma_hv.isin(ids)]
selfmade = pd.concat([selfw[["ma_hv", "date"]], e[["ma_hv", "date"]]]).groupby("ma_hv").date.min()
in7 = lambda x: ((x.reindex(st.index) - st).dt.days.between(0, 6))
act_flag, early_flag = in7(comp_first), in7(selfmade)
w1_set = set(lday[lday.ma_hv.isin(base_w1.index)].assign(d=lambda x: (x.date - x.ma_hv.map(base_w1)).dt.days).query("7 <= d < 14").ma_hv)
eb = pd.DataFrame({"early": early_flag.reindex(base_w1.index), "w1": base_w1.index.isin(w1_set)}, index=base_w1.index)
OUT["activation"] = {"mau_so_AI20K": len(st), "xem_het_1_video_trong_7_ngay": r3(act_flag.mean()),
                     "tu_tao_y_trong_7_ngay": r3(early_flag.mean()), "ca_hai": r3((act_flag & early_flag).mean())}
OUT["chi_bao_som"] = {"ty_le_W1_neu_tu_tao_y_7_ngay_dau": r3(eb[eb.early].w1.mean()), "n_co": int(eb.early.sum()),
                      "ty_le_W1_neu_khong": r3(eb[~eb.early].w1.mean()), "n_khong": int((~eb.early).sum())}

# North Star: lượt người × bài học đạt core action = xem hết (≥80%) ≥1 video của bài + ≥1 lượt tự tạo ý cùng bài
done_video = pc[pc.cover >= .8][["ma_hv", "video", "ngay_hoc"]].merge(flush_day, on=["ma_hv", "video"]).groupby(["ma_hv", "ngay_hoc"]).t.max().rename("t_video").reset_index()
sm = pd.concat([selfw[["ma_hv", "ngay_hoc", "t"]], e[e.ma_hv.isin(ids)][["ma_hv", "ngay_hoc", "t"]]]).groupby(["ma_hv", "ngay_hoc"]).t.min().rename("t_self").reset_index()
ns = done_video.merge(sm, on=["ma_hv", "ngay_hoc"], how="left")
ns["core"] = ns.t_self.notna()
ns["t_done"] = ns[["t_video", "t_self"]].max(axis=1)
ns["tuan"] = ns.t_done.dt.to_period("W-SUN").astype(str)
wk_active = learner_days(ids).assign(tuan=lambda x: x.date.dt.to_period("W-SUN").astype(str)).groupby("tuan").ma_hv.nunique()
weekly = pd.DataFrame({"bai_xem_het_video": ns.groupby("tuan").size(), "bai_dat_core_action": ns[ns.core].groupby("tuan").size(),
                       "nguoi_hoat_dong": wk_active}).fillna(0).astype(int)
weekly = weekly[weekly.index >= "2026-10-06"]
weekly.to_csv(os.path.join(TAB, "A_theo_tuan.csv"), encoding="utf-8-sig")
OUT["north_star_theo_tuan"] = weekly.to_dict(orient="index")
OUT["north_star_tong"] = {"bai_xem_het_video": int(len(ns)), "bai_dat_core_action": int(ns.core.sum()),
                          "nguoi_dat_core_action_it_nhat_1_bai": int(ns[ns.core].ma_hv.nunique())}

sw_act = selfw[selfw.ma_hv.isin(act) & (selfw.date >= COMMON_START)]
cw_act = c[c.ma_hv.isin(act) & (c.date >= COMMON_START)]
OUT["tro_giang"] = {"nguoi_tu_viet": sw_act.ma_hv.nunique(), "ty_le_tu_viet": r3(sw_act.ma_hv.nunique() / len(act)),
                    "nguoi_co_tin_ke_ca_bam_nut": cw_act.ma_hv.nunique(), "ty_le_ke_ca_bam_nut": r3(cw_act.ma_hv.nunique() / len(act)),
                    "tin_bam_nut": int(cw_act.is_button.sum()), "tin_tu_viet": len(sw_act), "tong_tin": len(cw_act),
                    "chi_bam_nut": len(set(cw_act.ma_hv) - set(sw_act.ma_hv))}
OUT["canh_chung"] = {"tin_tu_viet_bi_tra_loi_ngoai_pham_vi": r3(sw_act.out_of_scope.mean()), "n": len(sw_act),
                     "moi_tin_ke_ca_bam_nut": r3(cw_act.out_of_scope.mean()),
                     "do_tre_ms_p50": float(sw_act.do_tre_ms.astype(float).quantile(.5)), "do_tre_ms_p90": float(sw_act.do_tre_ms.astype(float).quantile(.9))}
oos_week = sw_act.assign(tuan=sw_act.date.dt.to_period("W-SUN").astype(str)).groupby("tuan").out_of_scope.agg(["mean", "size"])
OUT["canh_chung_theo_tuan"] = {k: {"ty_le": r3(r["mean"]), "n": int(r["size"])} for k, r in oos_week.iterrows()}

# ---------------------------------------------------------------- Giả thuyết
pa = pk[pk.ma_hv.isin(ai20k)]
writers = set(selfw[selfw.ma_hv.isin(ai20k)].ma_hv)
pa["writer"] = pa.ma_hv.isin(writers)
h1_learner = pa.groupby("ma_hv").agg(comp=("cover", lambda x: (x >= .8).sum()))
h1_learner["writer"] = h1_learner.index.isin(writers)
w1_any = set(anyday[anyday.ma_hv.isin(base_w1.index)].assign(d=lambda x: (x.date - x.ma_hv.map(base_w1)).dt.days).query("7 <= d < 14").ma_hv)
hb = pd.DataFrame({"writer": base_w1.index.isin(writers), "w1": base_w1.index.isin(w1_set)}, index=base_w1.index)
cs = c[c.ma_hv.isin(act)].sort_values(["ma_hv", "t"])
cs["gap_min"] = (cs.groupby("ma_hv").t.shift(-1) - cs.t).dt.total_seconds() / 60
cs = cs[~cs.is_button]
vo = v[(v.su_kien == "video_opened") & v.ma_hv.isin(ai20k)]
vo["ngay_hoc"] = vo.ngay_hoc.astype(int)
peak = vo.drop_duplicates(["ma_hv", "ngay_hoc", "date"]).groupby("ngay_hoc").date.agg(lambda x: x.mode()[0])
pa["off"] = (pa.first_open.dt.normalize() - pa.ngay_hoc.astype(int).map(peak)).dt.days
pa["timing"] = pd.cut(pa.off, [-999, -2, 1, 6, 999], labels=["som_>=2_ngay", "quanh_ngay_hoc", "muon_2_6_ngay", "muon_>=7_ngay"])
OUT["gia_thuyet"] = {
    "H1": {"nguoi_tu_viet": len(writers & set(pa.ma_hv)), "nguoi_khong": int((~h1_learner.writer).sum()),
           "ty_le_xem_het_cap_tu_viet": r3((pa[pa.writer].cover >= .8).mean()), "ty_le_xem_het_cap_khong": r3((pa[~pa.writer].cover >= .8).mean()),
           "trung_vi_video_xem_het_tu_viet": float(h1_learner[h1_learner.writer].comp.median()), "trung_vi_khong": float(h1_learner[~h1_learner.writer].comp.median()),
           "W1_hoc_that_tu_viet": r3(hb[hb.writer].w1.mean()), "W1_hoc_that_khong": r3(hb[~hb.writer].w1.mean()),
           "n_W1_tu_viet": int(hb.writer.sum()), "n_W1_khong": int((~hb.writer).sum())},
    "H2": {"hoi_tiep_10_phut_sau_tra_loi_ngoai_pham_vi": r3((cs[cs.out_of_scope].gap_min <= 10).mean()), "n_ngoai": int(cs.out_of_scope.sum()),
           "hoi_tiep_10_phut_sau_tra_loi_binh_thuong": r3((cs[~cs.out_of_scope].gap_min <= 10).mean()), "n_thuong": int((~cs.out_of_scope).sum())},
    "H3": {k: {"n": len(g), "ty_le_xem_het": r3((g.cover >= .8).mean())} for k, g in pa.groupby("timing", observed=True)},
}

# ---------------------------------------------------------------- Bảng cho phần B
# B1: video bỏ dở ở đâu: tỷ lệ cặp người × video (AI20K) đã phát tới mốc x% của video
f_ai = v[(v.su_kien == "video_segments_flushed") & v.ma_hv.isin(ai20k)].copy()
f_ai["segs"] = f_ai.cac_doan_da_xem.map(parse_segments)
segs = pa[["ma_hv", "video", "len"]].merge(f_ai.groupby(["ma_hv", "video"]).segs.sum().reset_index(), on=["ma_hv", "video"], how="left")
segs["segs"] = segs.segs.map(lambda x: x if isinstance(x, list) else [])  # mở mà chưa phát giây nào: không phủ mốc nào
grid = np.arange(0, 101, 2)
hit = np.zeros(len(grid))
for sg, ln in zip(segs.segs, segs["len"]):
    pts = grid / 100 * ln
    pts[-1] = ln - 1  # mốc 100% lấy giây cuối cùng
    m = np.zeros(len(grid), bool)
    for x0, x1 in sg:
        m |= (pts >= x0) & (pts <= x1)
    hit += m
b1 = pd.DataFrame({"moc_pct": grid, "ty_le_cap_da_phat_toi_moc": (hit / len(segs)).round(4)})
b1.to_csv(os.path.join(TAB, "B1_video_bo_do.csv"), index=False, encoding="utf-8-sig")
OUT["B1"] = {"so_cap": len(segs), "cap_mo_khong_phat_giay_nao": r3((pa.unique_s == 0).mean()), "moc_0": float(b1.iloc[0, 1]), "moc_10": float(b1[b1.moc_pct == 10].iloc[0, 1]), "moc_50": float(b1[b1.moc_pct == 50].iloc[0, 1]), "moc_90": float(b1[b1.moc_pct == 90].iloc[0, 1]), "moc_100": float(b1.iloc[-1, 1])}
# theo video: video nào bị bỏ nhiều nhất (cần ít nhất 30 người mở)
by_vid = pa.groupby("video").agg(nguoi=("ma_hv", "nunique"), ty_le_xem_het=("cover", lambda x: (x >= .8).mean()), do_dai=("len", "first"), ngay_hoc=("ngay_hoc", "first"))
by_vid = by_vid[by_vid.nguoi >= 30].sort_values("ty_le_xem_het").round(3)
by_vid.to_csv(os.path.join(TAB, "B1_theo_video.csv"), encoding="utf-8-sig")
OUT["B1_video_kem_nhat"] = by_vid.head(3).reset_index().to_dict(orient="records")
OUT["B1_video_tot_nhat"] = by_vid.tail(3).reset_index().to_dict(orient="records")
OUT["B1_tuong_quan_do_dai"] = r3(by_vid[["do_dai", "ty_le_xem_het"]].corr().iloc[0, 1])

# B2: trợ giảng được hỏi ở đâu: vị trí trong video (% độ dài, nối theo tên bản lời giảng) × ngày học
cb = c[c.ma_hv.isin(act) & (c.kenh != "session_question")].copy()
cb["vid"] = cb.video.str.extract(r"/([^/]+)\.txt$")[0]
cb = cb.merge(V[["video", "len"]].rename(columns={"video": "vid"}), on="vid", how="left")
cb["pos_pct"] = (cb.vi_tri_trong_video_giay.astype(float) / cb["len"] * 100).clip(0, 100)
cb["loai"] = np.where(cb.is_button, "bam_nut", "tu_viet")
b2 = cb[cb.pos_pct.notna()].assign(ngay_hoc=lambda x: x.ngay_hoc.astype(int), bin10=lambda x: (x.pos_pct // 10 * 10).clip(upper=90).astype(int))
b2.groupby(["ngay_hoc", "bin10", "loai"]).size().rename("so_tin").reset_index().to_csv(os.path.join(TAB, "B2_tro_giang_vi_tri.csv"), index=False, encoding="utf-8-sig")
OUT["B2"] = {"tin_noi_duoc_video": int(cb.pos_pct.notna().sum()), "tong_tin": len(cb), "ty_le_noi_duoc": r3(cb.pos_pct.notna().mean()),
             "theo_10pct": b2.groupby("bin10").size().to_dict(),
             "theo_10pct_tu_viet": b2[b2.loai == "tu_viet"].groupby("bin10").size().to_dict(),
             "theo_10pct_bam_nut": b2[b2.loai == "bam_nut"].groupby("bin10").size().to_dict(),
             "theo_gio": c[c.ma_hv.isin(act) & ~c.is_button].t.dt.hour.value_counts().sort_index().to_dict(),
             "theo_ngay_hoc_top": b2.groupby("ngay_hoc").size().sort_values(ascending=False).head(5).to_dict()}
# B3: Sổ hiểu bài theo ngày từ 17/11
nn = n[n.ma_hv.isin(ids)]
b3 = pd.DataFrame({
    "nguoi_mo_so": nn[nn.su_kien == "so_hieu_bai_opened"].groupby("date").ma_hv.nunique(),
    "nguoi_nho_nhan_xet": nn[nn.su_kien == "so_hieu_bai_reviewed"].groupby("date").ma_hv.nunique(),
    "nguoi_viet_lai_sau_nhan_xet": nn[(nn.su_kien == "so_hieu_bai_reviewed") & (nn.lan_nho_nhan_xet.astype(float) >= 2)].groupby("date").ma_hv.nunique(),
    "nguoi_hoat_dong": learner_days(ids, NOTEBOOK_START).groupby("date").ma_hv.nunique(),
}).fillna(0).astype(int)
b3.index = b3.index.strftime("%Y-%m-%d")
b3.to_csv(os.path.join(TAB, "B3_so_hieu_bai_theo_ngay.csv"), encoding="utf-8-sig")
OUT["B3_nguoi_khac_nhau"] = {"mo_so": int(nn[nn.su_kien == "so_hieu_bai_opened"].ma_hv.nunique()),
                             "nho_nhan_xet": int(nn[nn.su_kien == "so_hieu_bai_reviewed"].ma_hv.nunique()),
                             "viet_lai_sau_nhan_xet": int(nn[(nn.su_kien == "so_hieu_bai_reviewed") & (nn.lan_nho_nhan_xet.astype(float) >= 2)].ma_hv.nunique())}

# bảng thẻ A: các thẻ KPI
weeks = ["2026-11-09/2026-11-15", "2026-11-16/2026-11-22", "2026-11-23/2026-11-29"]
wk_pairs = pk.assign(tuan=pk.first_open.dt.to_period("W-SUN").astype(str)).groupby("tuan").cover.apply(lambda x: (x >= .8).mean())
wk_self = sw_act.assign(tuan=sw_act.date.dt.to_period("W-SUN").astype(str)).groupby("tuan").ma_hv.nunique() / wk_active
OUT["so_sanh_tuan"] = {w: {"ty_le_xem_het_cap": r3(wk_pairs.get(w, np.nan)), "ty_le_tu_viet_tren_nguoi_hoat_dong_tuan": r3(wk_self.get(w, np.nan)),
                           "bai_dat_core_action": int(weekly.bai_dat_core_action.get(w, 0)), "nguoi_hoat_dong": int(weekly.nguoi_hoat_dong.get(w, 0))} for w in weeks}

# ---------------------------------------------------------------- 10 cặp kiểm tay
rng = np.random.default_rng(20)
cand = pk[pk.ma_hv.isin(ai20k)].reset_index(drop=True)
pick = cand.iloc[rng.choice(len(cand), 10, replace=False)]
lines = ["# Kiểm tay 10 cặp người × video (Chặng 2, Bước 4)", "",
         "Chọn ngẫu nhiên 10 cặp người × video trong khoá AI20K (hạt giống 20, `numpy.random.default_rng(20)`).",
         "**Cách làm:** đọc các dòng dấu vết của từng cặp, tự kết luận **xem hết hay không** (điền cột `Kết luận tay`), rồi mới mở phần **Kết quả của luật** ở cuối file để so.", ""]
for i, row in enumerate(pick.itertuples(), 1):
    ev = v[(v.ma_hv == row.ma_hv) & (v.video == row.video)].sort_values("t")
    lines += [f"## Cặp {i}: `{row.ma_hv}` × `{row.video}` (độ dài {row.len:.0f} giây)", "",
              "| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r_ in ev.itertuples():
        f = lambda x: "" if pd.isna(x) else x
        tua = f"{f(r_.tua_tu_giay)} → {f(r_.tua_den_giay)}" if r_.su_kien == "video_seeked" else ""
        lines.append(f"| {r_.thoi_diem_vn} | {r_.su_kien} | {f(r_.mo_tu_giay)} | {f(r_.cac_doan_da_xem)} | {f(r_.ly_do_ghi)} | {f(r_.so_lan_dung)} | {f(r_.so_lan_chuyen_tab)} | {f(r_.toc_do_phat)} | {tua} | {f(r_.tua_qua_cau_hoi)} |")
    lines += ["", "**Kết luận tay:** xem hết / không, vì …", ""]
lines += ["---", "", "## Kết quả của luật (chỉ mở sau khi đã kết luận tay)", "",
          "Luật: cộng các đoạn trong `cac_doan_da_xem`, đoạn trùng chỉ tính một lần, chia cho `do_dai_giay`; ≥ 80% là xem hết.", "",
          "| Cặp | Phần video đã phát (không trùng) | Cộng thẳng (có trùng) | Có `video_ended` | Luật kết luận |", "|---|---|---|---|---|"]
for i, row in enumerate(pick.itertuples(), 1):
    lines.append(f"| {i} | {row.cover:.0%} | {row.cov_naive:.0%} | {'có' if row.ended else 'không'} | {'xem hết' if row.cover >= .8 else 'không'} |")
with open(os.path.join(ROOT, "analysis", "kiem_tay_10_cap.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")

with open(os.path.join(ROOT, "analysis", "chang2_so_lieu.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, ensure_ascii=False, indent=1, default=str)
print(json.dumps(OUT, ensure_ascii=False, indent=1, default=str))
