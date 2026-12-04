"""Thư viện dùng chung cho lab ngày 20: đọc data, lọc tài khoản, tính độ phủ video.

Chạy từ gốc repo:  python -I work/analysis/chang2.py data
Không ghi chữ của người học ra bất kỳ file nào.
"""
import pandas as pd

NON_LEARNER_GROUPS = ["dev", "labcoach-k3"]          # nhóm nội bộ, theo tên nhóm
UNASSIGNED_GROUP = "(không ghi)"                       # nhóm không ghi lớp: xử lý ở ngã rẽ N1
COMMON_START = "2026-10-07"                            # ngày đầu mọi file 02, 04, 05, 06 đều ghi
NOTEBOOK_START = "2026-11-17"                          # Sổ hiểu bài ra mắt, file 08 bắt đầu ghi
END = "2026-11-30"
BUTTON_PATTERNS = [r"^\s*giải thích giúp mình đoạn này trong bài giảng", r"^\s*Vì sao mình chọn sai câu này"]
# AI từ chối: câu trả lời nói câu hỏi nằm ngoài bài/phạm vi mà KHÔNG trả lời tiếp, hoặc nói thẳng không trả lời.
# Lưu ý: "Phần này ngoài bài giảng, mình bổ sung: …" là AI VẪN trả lời (kiến thức thêm), không tính là từ chối.
OUT_OF_SCOPE = r"ngoài bài|ngoài phạm vi|không trả lời được|chỉ trả lời trong phạm vi|chỉ nói trong phạm vi|chưa trả lời chắc được"
SUPPLEMENT = r"ngoài bài giảng, mình bổ sung"


def load(d):
    r = lambda f: pd.read_csv(f"{d}/{f}", encoding="utf-8-sig", dtype=str)
    D = {
        "L": r("01_learners.csv"), "s": r("02_app_sessions.csv"), "V": r("03_videos.csv"),
        "v": r("04_video_events.csv"), "c": r("05_tutor_chat.csv"), "a": r("06_ai_classmate_messages.csv"),
        "e": r("07_notebook_entries.csv"), "n": r("08_notebook_events.csv"),
    }
    for k in ["s", "v", "c", "a", "n"]:
        D[k]["t"] = pd.to_datetime(D[k].thoi_diem_vn)
        D[k]["date"] = D[k].t.dt.normalize()
    D["e"]["t"] = pd.to_datetime(D["e"].tao_luc_vn)
    D["e"]["date"] = D["e"].t.dt.normalize()
    D["V"]["len"] = D["V"].do_dai_giay.astype(float)
    D["c"]["is_button"] = D["c"].cau_hoc_vien_viet.fillna("").str.contains("|".join(BUTTON_PATTERNS), case=False, regex=True)
    ans = D["c"].cau_ai_tra_loi.fillna("")
    D["c"]["supplement"] = ans.str.contains(SUPPLEMENT, case=False, regex=True)
    D["c"]["out_of_scope"] = ans.str.contains(OUT_OF_SCOPE, case=False, regex=True) & ~D["c"]["supplement"]
    D["grp"] = D["L"].set_index("ma_hv").nhom_lop
    D["khoa"] = D["L"].set_index("ma_hv").khoa.fillna("(trống)")
    return D


def cohort(D, ids):
    """AI20K = nhóm AI20K Level 2 / 3-4 (tài khoản tạo 05/11). K4 = 3A, 3B. L2-L3 = 2A, 2B."""
    g = pd.Series(ids, index=ids).map(D["grp"])
    return g.map(lambda x: "AI20K" if str(x).startswith("AI20K") else ("K4" if x in ("3A", "3B") else ("L2-L3" if x in ("2A", "2B") else x)))


def learner_ids(D, drop_unassigned=True):
    L = D["L"]
    bad = L.nhom_lop.isin(NON_LEARNER_GROUPS)
    if drop_unassigned:
        bad |= L.nhom_lop.eq(UNASSIGNED_GROUP)
    return set(L.loc[~bad, "ma_hv"])


def parse_segments(s):
    out = []
    if isinstance(s, str):
        for part in s.split(";"):
            if "-" in part:
                a, b = part.split("-", 1)
                try:
                    a, b = float(a), float(b)
                except ValueError:
                    continue
                if b > a:
                    out.append((a, b))
    return out


def union_len(segs):
    tot, cur_a, cur_b = 0.0, None, None
    for a, b in sorted(segs):
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                tot += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        tot += cur_b - cur_a
    return tot


def video_pairs(D, ids=None):
    """Một dòng cho mỗi cặp người × video: độ phủ không trùng, tổng giây phát (có trùng), có video_ended không."""
    v = D["v"] if ids is None else D["v"][D["v"].ma_hv.isin(ids)]
    f = v[v.su_kien == "video_segments_flushed"].copy()
    f["segs"] = f.cac_doan_da_xem.map(parse_segments)
    g = f.groupby(["ma_hv", "video"]).segs.sum().reset_index()
    g["unique_s"] = g.segs.map(union_len)
    g["played_s"] = g.segs.map(lambda x: sum(b - a for a, b in x))
    g["max_end"] = g.segs.map(lambda x: max([b for a, b in x], default=0))
    opened = v[v.su_kien == "video_opened"].groupby(["ma_hv", "video"]).agg(n_open=("su_kien", "size"), first_open=("t", "min"))
    ended = v[v.su_kien == "video_ended"].groupby(["ma_hv", "video"]).size().rename("n_ended")
    seek_q = v[(v.su_kien == "video_seeked") & (v.tua_qua_cau_hoi == "1")].groupby(["ma_hv", "video"]).size().rename("n_skip_q")
    p = opened.join(g.set_index(["ma_hv", "video"])[["unique_s", "played_s", "max_end"]], how="outer").join(ended).join(seek_q).reset_index()
    p = p.fillna({"n_open": 0, "unique_s": 0, "played_s": 0, "max_end": 0, "n_ended": 0, "n_skip_q": 0})
    p = p.merge(D["V"][["video", "ngay_hoc", "len"]], on="video", how="left")
    p["len_known"] = p["len"].notna()
    p["cover"] = (p.unique_s / p["len"]).clip(upper=1)
    p["cov_naive"] = p.played_s / p["len"]
    p["ended"] = p.n_ended > 0
    return p


def per_open(D, ids=None):
    """Một dòng cho mỗi lần mở video: độ phủ của các đoạn phát từ lần mở này tới lần mở kế tiếp cùng video."""
    v = D["v"] if ids is None else D["v"][D["v"].ma_hv.isin(ids)]
    v = v[v.su_kien.isin(["video_opened", "video_segments_flushed", "video_ended"])].sort_values(["ma_hv", "video", "t"]).copy()
    v["open_id"] = (v.su_kien == "video_opened").groupby([v.ma_hv, v.video]).cumsum()
    v = v[v.open_id > 0]
    v["segs"] = v.cac_doan_da_xem.map(parse_segments)
    g = v.groupby(["ma_hv", "video", "open_id"]).agg(segs=("segs", "sum"), ended=("su_kien", lambda s: (s == "video_ended").any())).reset_index()
    g["unique_s"] = g.segs.map(union_len)
    g = g.merge(D["V"][["video", "len"]], on="video", how="left")
    g["cover"] = (g.unique_s / g["len"]).clip(upper=1)
    return g.drop(columns="segs")
