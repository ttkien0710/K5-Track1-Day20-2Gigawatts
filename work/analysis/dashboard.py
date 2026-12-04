"""Dựng dashboard từ các bảng đã tổng hợp (không đọc data gốc).

Chạy sau chang2.py (và chang4.py nếu có):   python -I work/analysis/dashboard.py
Ghi ra work/dashboard/dashboard.html; ảnh dashboard.png chụp bằng trình duyệt headless (xem README trong dashboard/).
"""
import json
import os
from html import escape

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # work/
TAB = os.path.join(ROOT, "dashboard", "bang_tong_hop")
J = json.load(open(os.path.join(ROOT, "analysis", "chang2_so_lieu.json"), encoding="utf-8"))
J4_PATH = os.path.join(ROOT, "analysis", "chang4_so_lieu.json")
J4 = json.load(open(J4_PATH, encoding="utf-8")) if os.path.exists(J4_PATH) else None

C1, C2, C3 = "#257de0", "#f47230", "#00b894"   # 3 slot đầu của bảng màu tham chiếu (qua kiểm CVD mọi cặp)
GRID, TXT2 = "#e6e6e6", "#666666"


def vn(x, d=0):
    """Định dạng số kiểu Việt Nam: 4.930 · 42,5."""
    s = f"{x:,.{d}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def pct(x, d=1):
    return vn(x * 100, d) + "%"


def bars(data, w=560, h=220, color=C1, ylab="", fmt=lambda v: vn(v), label_every=1, highlight=None, tip=lambda k, v: ""):
    """Biểu đồ cột một chuỗi. data: list (nhãn, giá trị)."""
    ml, mr, mt, mb = 44, 10, 18, 34
    iw, ih = w - ml - mr, h - mt - mb
    vmax = max(v for _, v in data) or 1
    n = len(data)
    bw = iw / n
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">']
    for i in range(5):
        y = mt + ih - ih * i / 4
        out.append(f'<line x1="{ml}" x2="{w-mr}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" class="ax">{fmt(vmax*i/4)}</text>')
    for i, (k, val) in enumerate(data):
        bh = ih * val / vmax
        x = ml + i * bw + 1
        col = color if (highlight is None or k in highlight) else "#b6d5f8"
        r = min(4, bh / 2)
        out.append(f'<path d="M{x:.1f},{mt+ih:.1f} v{-(bh-r):.1f} q0,{-r:.1f} {r:.1f},{-r:.1f} h{bw-2-2*r:.1f} q{r:.1f},0 {r:.1f},{r:.1f} v{bh-r:.1f} z" fill="{col}"><title>{escape(tip(k, val) or f"{k}: {fmt(val)}")}</title></path>')
        if i % label_every == 0:
            out.append(f'<text x="{x+bw/2-1:.1f}" y="{mt+ih+14}" text-anchor="middle" class="ax">{escape(str(k))}</text>')
    if ylab:
        out.append(f'<text x="{ml}" y="{h-4}" class="ax">{escape(ylab)}</text>')
    out.append("</svg>")
    return "".join(out)


def stacked(data, series, colors, w=560, h=230, xlab=""):
    """Cột chồng: data list (nhãn, [v1, v2]). Khe 2px giữa các đoạn."""
    ml, mr, mt, mb = 44, 10, 18, 36
    iw, ih = w - ml - mr, h - mt - mb
    vmax = max(sum(vs) for _, vs in data) or 1
    bw = iw / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">']
    for i in range(5):
        y = mt + ih - ih * i / 4
        out.append(f'<line x1="{ml}" x2="{w-mr}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" class="ax">{vn(vmax*i/4)}</text>')
    for i, (k, vs) in enumerate(data):
        x, base = ml + i * bw + 1, mt + ih
        for j, val in enumerate(vs):
            bh = ih * val / vmax
            if bh <= 0:
                continue
            out.append(f'<rect x="{x:.1f}" y="{base-bh:.1f}" width="{bw-2:.1f}" height="{max(bh-2,0.5):.1f}" rx="2" fill="{colors[j]}"><title>{escape(f"{k} · {series[j]}: {vn(val)} tin")}</title></rect>')
            base -= bh
        out.append(f'<text x="{x+bw/2-1:.1f}" y="{mt+ih+14}" text-anchor="middle" class="ax">{escape(str(k))}</text>')
    if xlab:
        out.append(f'<text x="{w-mr}" y="{h-4}" text-anchor="end" class="ax">{escape(xlab)}</text>')
    out.append("</svg>")
    return "".join(out)


def lines(xs, ys_list, names, colors, w=560, h=230, yfmt=lambda v: vn(v), ymax=None, xlabels=None, xlab="", end_labels=True):
    ml, mr, mt, mb = 44, 170 if end_labels else 12, 16, 34
    iw, ih = w - ml - mr, h - mt - mb
    vmax = ymax or max(max(y) for y in ys_list) or 1
    n = len(xs)
    X = lambda i: ml + iw * i / (n - 1)
    Y = lambda val: mt + ih - ih * val / vmax
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">']
    for i in range(5):
        y = mt + ih - ih * i / 4
        out.append(f'<line x1="{ml}" x2="{ml+iw}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" class="ax">{yfmt(vmax*i/4)}</text>')
    for i, lab in (xlabels or []):
        out.append(f'<text x="{X(i):.1f}" y="{mt+ih+14}" text-anchor="middle" class="ax">{escape(lab)}</text>')
    for ys, nm, col in zip(ys_list, names, colors):
        pts = " ".join(f"{X(i):.1f},{Y(y):.1f}" for i, y in enumerate(ys))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
        for i, y in enumerate(ys):
            out.append(f'<circle cx="{X(i):.1f}" cy="{Y(y):.1f}" r="6" fill="transparent"><title>{escape(f"{xs[i]} · {nm}: {yfmt(y)}")}</title></circle>')
        if end_labels:
            out.append(f'<circle cx="{X(n-1):.1f}" cy="{Y(ys[-1]):.1f}" r="4" fill="{col}" stroke="#fff" stroke-width="2"/>')
    if end_labels:  # nhãn cuối đường, giãn cách để không đè nhau
        ends = sorted([(Y(ys[-1]), nm, ys[-1]) for ys, nm in zip(ys_list, names)])
        last = -99
        for yv, nm, val in ends:
            yv = max(yv, last + 14)
            last = yv
            out.append(f'<text x="{ml+iw+8}" y="{yv+4:.1f}" class="lab">{escape(nm)} · {yfmt(val)}</text>')
    if xlab:
        out.append(f'<text x="{ml+iw}" y="{h-4}" text-anchor="end" class="ax">{escape(xlab)}</text>')
    out.append("</svg>")
    return "".join(out)


def tile(label, value, sub, kind, mau_so):
    return f'''<div class="tile"><div class="tlabel">{escape(label)}<span class="kind {kind}">{"outcome" if kind=="oc" else ("canh chừng" if kind=="gr" else "output")}</span></div>
<div class="tval">{value}</div><div class="tsub">{sub}</div><div class="tden">Mẫu số: {mau_so}</div></div>'''


# ---------------------------------------------------------------- A
wk = pd.read_csv(os.path.join(TAB, "A_theo_tuan.csv"), encoding="utf-8-sig", index_col=0)
W = ["2026-11-09/2026-11-15", "2026-11-16/2026-11-22", "2026-11-23/2026-11-29"]
ns = [int(wk.loc[w, "bai_dat_core_action"]) for w in W]
na = [int(wk.loc[w, "nguoi_hoat_dong"]) for w in W]
N3, N5, ACT, TG, CC, N4 = J["N3"], J["N5"], J["activation"], J["tro_giang"], J["canh_chung"], J["N4"]
tiles = [
    tile("Bài học đạt core action · tuần 23–29/11", f'{ns[2]}', f'Tuần 09–15/11: <b>{ns[0]}</b> · 16–22/11: <b>{ns[1]}</b>. Một lượt = một người × một ngày học có xem hết ≥1 video của bài <i>và</i> ≥1 lượt tự tạo ý (tin tự viết, ý trong sổ) về bài đó',
         "oc", f"số đếm, không phải tỷ lệ; người hoạt động trong tuần: {na[0]} → {na[1]} → {na[2]}"),
    tile("Xem hết video", pct(N3["cap_phu_80"]), f'Cặp người × video có ≥80% độ dài đã phát (đoạn trùng tính 1 lần). Theo <code>video_ended</code>: {pct(N3["cap_video_ended"])} · theo lượt mở: {pct(N3["luot_mo_phu_80"])}',
         "oc", f'{vn(N3["cap_nguoi_video"])} cặp người × video của người học hoạt động 07/10–30/11'),
    tile("Activation · khoá AI20K", pct(ACT["xem_het_1_video_trong_7_ngay"]), f'Xem hết ≥1 video trong 7 ngày kể từ ngày đầu có dấu vết. Có thêm tự tạo ý: {pct(ACT["ca_hai"])}',
         "oc", f'{ACT["mau_so_AI20K"]} người AI20K hoạt động'),
    tile("Quay lại học · tuần 1 · AI20K", pct(N5["W1_theo_ngay_hoc_that"]), f'Có ≥1 ngày học thật (phát video, tự viết tin, viết sổ) trong ngày 7–13 sau ngày đầu. Tuần 2: {pct(N5["W2_theo_ngay_hoc_that"])} (mẫu {N5["mau_so_W2"]})',
         "oc", f'{N5["mau_so_W1"]} người có ngày đầu ≤ 16/11'),
    tile("Dùng trợ giảng AI chủ động", pct(TG["ty_le_tu_viet"]), f'{TG["nguoi_tu_viet"]} người tự viết ≥1 tin. <b>Không</b> tính {vn(TG["tin_bam_nut"])} tin do bấm nút; nếu tính: {pct(TG["ty_le_ke_ca_bam_nut"])}. Vẫn tính tin cộc lốc, ngoài bài (25% tin tự gõ, theo nhãn Chặng 3)',
         "op", f'{J["N2"]["B_hanh_dong_nguoi_hoc_tu_07_10"]} người học hoạt động 07/10–30/11'),
    tile("Canh chừng: AI từ chối câu hỏi", pct(CC["tin_tu_viet_bi_tra_loi_ngoai_pham_vi"]), f'Tin tự viết bị AI từ chối (không tính câu “ngoài bài giảng, mình bổ sung”, vì AI vẫn trả lời). Độ trễ trả lời p90: {vn(CC["do_tre_ms_p90"]/1000,1)} giây',
         "gr", f'{vn(CC["n"])} tin tự viết'),
]
chartA = bars([(f"{w[8:10]}/{w[5:7]}–{w[19:21]}/{w[16:18]}", v) for w, v in zip(W, ns)], w=430, h=190,
              tip=lambda k, v: f"Tuần {k}: {v} lượt người × bài học đạt core action")

# ---------------------------------------------------------------- B1
b1 = pd.read_csv(os.path.join(TAB, "B1_video_bo_do.csv"), encoding="utf-8-sig")
chartB1 = lines([f"{m}%" for m in b1.moc_pct], [list(b1.ty_le_cap_da_phat_toi_moc)], ["Còn đang xem"], [C1], w=560, h=230,
                yfmt=lambda v: pct(v, 0), ymax=1, xlabels=[(i, f"{m}%") for i, m in enumerate(b1.moc_pct) if m % 20 == 0], xlab="mốc trong video (% độ dài)")
bv = pd.read_csv(os.path.join(TAB, "B1_theo_video.csv"), encoding="utf-8-sig")
rows_v = "".join(f'<tr><td><code>{r.video}</code></td><td>{r.ngay_hoc}</td><td class="n">{vn(r.do_dai/60,1)}</td><td class="n">{r.nguoi}</td><td class="n">{pct(r.ty_le_xem_het,0)}</td></tr>'
                 for r in pd.concat([bv.head(3), bv.tail(3)]).itertuples())

# ---------------------------------------------------------------- B2
b2 = pd.read_csv(os.path.join(TAB, "B2_tro_giang_vi_tri.csv"), encoding="utf-8-sig")
pb = b2.pivot_table(index="bin10", columns="loai", values="so_tin", aggfunc="sum").fillna(0).reindex(range(0, 100, 10), fill_value=0)
chartB2 = stacked([(f"{b}–{b+10}%", [int(pb.loc[b].get("tu_viet", 0)), int(pb.loc[b].get("bam_nut", 0))]) for b in pb.index],
                  ["Tự viết", "Bấm nút"], [C1, C2], w=560, h=230, xlab="vị trí trong video khi gửi tin")
hrs = J["B2"]["theo_gio"]
chartB2h = bars([(h, int(hrs.get(str(h), 0))) for h in range(24)], w=560, h=170, label_every=3,
                tip=lambda k, v: f"{k}h: {v} tin tự viết")
top_days = pb_days = b2.groupby("ngay_hoc").so_tin.sum().sort_values(ascending=False)

# ---------------------------------------------------------------- B3
b3 = pd.read_csv(os.path.join(TAB, "B3_so_hieu_bai_theo_ngay.csv"), encoding="utf-8-sig", index_col=0)
b3 = b3[b3.index >= "2026-11-17"]
chartB3 = lines([d[5:] for d in b3.index], [list(b3.nguoi_mo_so), list(b3.nguoi_nho_nhan_xet), list(b3.nguoi_viet_lai_sau_nhan_xet)],
                ["Mở sổ", "Nhờ nhận xét", "Viết lại sau nhận xét"], [C1, C2, C3], w=560, h=230,
                xlabels=[(i, d[8:10] + "/11") for i, d in enumerate(b3.index) if i % 3 == 0], xlab="ngày (người khác nhau trong ngày)")
funnel = [("Hoạt động từ 17/11", N4["mau_so"]["hoat_dong_tu_17_11"]), ("Mở sổ", round(N4["mo"]["tren_hoat_dong_17_11"] * N4["mau_so"]["hoat_dong_tu_17_11"])),
          ("Viết ≥1 ý", N4["viet_it_nhat_1_y"]), ("Viết lại sau nhận xét", N4["nguoi_viet_lai"])]
fmax = funnel[0][1]
funnel_html = "".join(f'<div class="frow"><div class="flab">{escape(k)}</div><div class="fbar"><div style="width:{max(v/fmax*100,0.8):.1f}%;background:{C1}" title="{escape(k)}: {v}"></div></div><div class="fval">{v} · {pct(v/fmax,0)}</div></div>' for k, v in funnel)

# ---------------------------------------------------------------- B4 · nhãn Chặng 3
J3_PATH = os.path.join(ROOT, "analysis", "chang3_so_lieu.json")
J3 = json.load(open(J3_PATH, encoding="utf-8")) if os.path.exists(J3_PATH) else None
secB4 = ""
if J3:
    TEN = {"neu_y_rieng": "Nêu ý riêng", "hoi_sau": "Hỏi sâu thêm", "tu_hoi": "Tự hỏi", "dap_ngan": "Đáp ngắn",
           "bam_nut": "Bấm nút / chép gợi ý", "coc_loc": "Cộc lốc", "ngoai_bai": "Ngoài bài"}
    tot = sum(J3["A"].values())
    mx = max(J3["A"].values())
    svg = '<svg viewBox="0 0 560 270" width="100%" role="img" aria-label="Phân bố nhãn A trên 300 tin">'
    for i, (k, val) in enumerate(J3["A"].items()):
        y = 8 + i * 37
        wb = 300 * val / mx
        col = C1 if k in ("neu_y_rieng", "hoi_sau") else "#b8c0ca"
        svg += (f'<text x="0" y="{y + 18}" class="lab">{escape(TEN[k])}</text>'
                f'<rect x="170" y="{y}" width="{wb:.1f}" height="26" rx="3" fill="{col}"><title>{escape(TEN[k])}: {val} tin</title></rect>'
                f'<text x="{176 + wb:.1f}" y="{y + 18}" class="lab"><tspan font-weight="600">{pct(val / tot)}</tspan> · {val}</text>')
    svg += "</svg>"
    secB4 = f'''<div class="row">
<div class="card"><h3>Trợ giảng AI · tin nhắn chủ động tới đâu?</h3><p class="q">Nhãn A (thang ICAP rút gọn) trên mẫu ngẫu nhiên 300 tin, gắn bằng Claude Opus 5.5, prompt v1 (Chặng 3).</p>{svg}
<p class="note">Chỉ <b>{vn(J3["sau_pct"],1)}%</b> tin là học sâu (hỏi sâu thêm, nêu ý riêng). Bấm nút và chép câu gợi ý chiếm {pct(J3["A"]["bam_nut"]/tot)}; cộc lốc và ngoài bài {vn(J3["khong_hoc_pct"],1)}%.</p></div>
<div class="card"><h3>Trợ giảng AI · người học cần gì?</h3><p class="q">Nhãn B (bộ nhãn nhóm tự dựng) trên cùng 300 tin.</p>
<table><tr><th>Nhu cầu</th><th style="text-align:right">Tin</th><th style="text-align:right">%</th></tr>{"".join(f'<tr><td><code>{k}</code></td><td class="n">{val}</td><td class="n">{pct(val/tot)}</td></tr>' for k, val in J3["B"].items())}</table>
<p class="note">Một nửa số tin là hỏi để hiểu một khái niệm. Trong {J3["oos_n"]} tin bị AI từ chối, {J3["tu_choi_nham"]["n"]} tin là nhu cầu học thật (từ chối nhầm). Ngoài ra {J3["bo_sung_bam_nut"]} câu gợi ý của chính slide bị AI gọi là “ngoài bài giảng”.</p></div>
</div>'''

# ---------------------------------------------------------------- C
if J4:
    secC = J4["html_phan_C"]
else:
    secC = '<p class="note">Điền ở Chặng 4.</p>'

HB = J["gia_thuyet"]
html = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>Preclass · Dashboard lab ngày 20</title>
<style>
.viz-root{{--surface-1:#fff;--text-primary:#191919;--text-secondary:{TXT2};}}
*{{box-sizing:border-box}} body{{margin:0;background:#f4f5f7;font-family:"Segoe UI",Arial,sans-serif;color:#191919}}
.wrap{{width:1400px;margin:0 auto;padding:28px 32px 36px}}
h1{{font-size:24px;margin:0 0 4px}} .lead{{color:{TXT2};font-size:13.5px;margin:0 0 18px;line-height:1.5}}
h2{{font-size:17px;margin:26px 0 10px;padding-top:8px;border-top:2px solid #dadde3}} h2 small{{font-weight:400;color:{TXT2};font-size:13px}}
.tiles{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.tile{{background:#fff;border-radius:10px;padding:14px 16px;border:1px solid #e3e5e9}}
.tlabel{{font-size:13px;color:{TXT2};display:flex;justify-content:space-between;gap:8px}}
.kind{{font-size:12px;border-radius:9px;padding:1px 8px;white-space:nowrap;border:1px solid #cfd3da;color:#333}}
.kind.oc{{background:#e8f1fc}} .kind.gr{{background:#fdeee6}} .kind.op{{background:#f1f1f1}}
.tval{{font-size:34px;font-weight:600;margin:4px 0 2px}} .tsub{{font-size:12.5px;line-height:1.45;color:#333}} .tden{{font-size:12px;color:{TXT2};margin-top:6px}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:12px}} .row3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}}
.card{{background:#fff;border-radius:10px;padding:14px 16px;border:1px solid #e3e5e9}}
.card h3{{font-size:14.5px;margin:0 0 2px}} .q{{font-size:12.5px;color:{TXT2};margin:0 0 8px}}
.ax{{font-size:12px;fill:{TXT2}}} .lab{{font-size:12.5px;fill:#191919}}
.legend{{font-size:12px;color:#333;margin:2px 0 6px}} .sw{{display:inline-block;width:10px;height:10px;border-radius:2px;margin:0 4px 0 10px;vertical-align:-1px}}
table{{border-collapse:collapse;font-size:12.5px;width:100%}} td,th{{padding:4px 6px;border-bottom:1px solid #eee;text-align:left}} th{{color:{TXT2};font-weight:600}} td.n{{text-align:right;font-variant-numeric:tabular-nums}}
.note{{font-size:12.5px;color:#333;line-height:1.5;margin:8px 0 0}}
.frow{{display:grid;grid-template-columns:150px 1fr 90px;align-items:center;gap:8px;font-size:12.5px;margin:6px 0}} .fbar{{background:#eef0f3;border-radius:4px;height:18px}} .fbar div{{height:18px;border-radius:4px}} .fval{{text-align:right;font-variant-numeric:tabular-nums}}
code{{font-size:12px}}
</style></head>
<body class="viz-root"><div class="wrap">
<h1>Preclass · Người học có đang hiểu bài trước buổi lớp không?</h1>
<p class="lead">Nguồn: log Preclass 10/09–30/11/2026 (bản xuất 30/11). Đã lọc nhóm <b>dev</b>, <b>labcoach-k3</b> và <b>(không ghi)</b>: còn {vn(J["N1"]["so_tai_khoan"]["F2_bo_them_khong_ghi"])} tài khoản lớp, trong đó <b>{J["N2"]["B_hanh_dong_nguoi_hoc_tu_07_10"]}</b> người hoạt động trong khung 07/10–30/11 (khoảng thời gian mọi file 02, 04, 05, 06 đều ghi): {J["N2"]["theo_khoa_B"].get("AI20K",0)} người khoá AI20K, {J["N2"]["theo_khoa_B"].get("K4",0)} người khoá K4. Activation và quay lại chỉ tính khoá AI20K, vì đây là khoá bắt đầu sau khi mọi file đã ghi. Tất cả số trên trang là bảng đã tổng hợp.</p>

<h2>A. Tổng quan <small>· 6 thẻ, đọc trong 30 giây</small></h2>
<div class="tiles">{"".join(tiles)}</div>
<div class="row"><div class="card"><h3>North Star theo tuần: lượt người × bài học đạt core action</h3><p class="q">Câu hỏi: số lượt người học thật sự học trước (xem hết + tự tạo ý) có tăng theo tuần không?</p>{chartA}
<p class="note">Giảm từ {ns[0]} xuống {ns[2]}, trong khi số người hoạt động trong tuần giảm từ {na[0]} xuống {na[2]}. Tỷ lệ lượt đạt core action trên mỗi người hoạt động gần như giữ nguyên ({vn(ns[0]/na[0],2)} → {vn(ns[2]/na[2],2)}): sụt chủ yếu vì <b>ít người quay lại</b>, không phải vì người ở lại học kém đi.</p></div>
<div class="card"><h3>Đọc thẻ thế nào</h3><p class="note"><b>outcome</b>: gần với việc người học hiểu bài (học thật, quay lại học). <b>output</b>: mức dùng tính năng. <b>canh chừng</b>: xấu đi nếu cố đẩy North Star (ví dụ ép người học nhắn AI cho đủ số).<br><br>
Tự viết tin trong 7 ngày đầu là <b>chỉ báo sớm</b>: người có tự viết quay lại học ở tuần 1 với tỷ lệ {pct(J["chi_bao_som"]["ty_le_W1_neu_tu_tao_y_7_ngay_dau"],0)} (n={J["chi_bao_som"]["n_co"]}), người không: {pct(J["chi_bao_som"]["ty_le_W1_neu_khong"],0)} (n={J["chi_bao_som"]["n_khong"]}). Đây mới là tương quan, chưa chứng minh nhân quả.<br><br>
Chưa đo được “hiểu bài” trực tiếp: log không ghi đúng/sai câu hỏi giữa video, không có mức đánh giá của Snoop trong sổ, không có nút “nhận xét có giúp bạn hiểu không”.</p></div></div>

<h2>B. Theo tính năng</h2>
<div class="row">
<div class="card"><h3>Video · người học bỏ dở ở đâu?</h3><p class="q">Tỷ lệ cặp người × video (khoá AI20K, {vn(J["B1"]["so_cap"])} cặp đã mở) đã phát tới mốc x% của video.</p>{chartB1}
<p class="note">{pct(J["B1"]["cap_mo_khong_phat_giay_nao"],0)} cặp mở video mà <b>không phát giây nào</b>. Từ mốc 10% đến 100% chỉ mất thêm {vn((J["B1"]["moc_10"]-J["B1"]["moc_100"])*100,0)} điểm: ai đã bắt đầu xem thì phần lớn xem tới cuối. Video càng dài càng ít người xem hết (tương quan {vn(J["B1_tuong_quan_do_dai"],2)}).</p></div>
<div class="card"><h3>Video xem hết thấp nhất và cao nhất <span class="q">(≥30 người mở)</span></h3>
<table><tr><th>Video</th><th>Ngày học</th><th style="text-align:right">Phút</th><th style="text-align:right">Người mở</th><th style="text-align:right">Xem hết</th></tr>{rows_v}</table>
<p class="note">Video đầu tiên của khoá (<code>d01-r1-v01</code>) có nhiều người mở nhất nhưng chỉ {pct(bv.set_index("video").loc["d01-r1-v01","ty_le_xem_het"],0)} xem hết: điểm rơi lớn nhất nằm ngay ở lần chạm đầu tiên.</p></div>
</div>
<div class="row">
<div class="card"><h3>Trợ giảng AI · được hỏi ở đoạn nào của bài?</h3><p class="q">Số tin theo vị trí trong video ({vn(J["B2"]["tin_noi_duoc_video"])}/{vn(J["B2"]["tong_tin"])} tin nối được với độ dài video, theo tên bản lời giảng).</p>
<div class="legend"><span class="sw" style="background:{C1}"></span>Tự viết<span class="sw" style="background:{C2}"></span>Bấm nút (tự điền)</div>{chartB2}
<p class="note">Tin tự viết dồn ở <b>10% đầu</b> ({J["B2"]["theo_10pct_tu_viet"]["0"]} tin) và <b>10% cuối</b> ({J["B2"]["theo_10pct_tu_viet"]["90"]} tin). Tin bấm nút dồn ở cuối video ({J["B2"]["theo_10pct_bam_nut"]["90"]} tin), là chỗ có câu hỏi kiểm tra. Ngày học 1 chiếm nhiều tin nhất ({int(top_days.iloc[0])} tin).</p></div>
<div class="card"><h3>Trợ giảng AI · được hỏi lúc nào trong ngày?</h3><p class="q">Số tin tự viết theo giờ (giờ Việt Nam), người học hoạt động.</p>{chartB2h}
<p class="note">Hai đỉnh: <b>9–10h sáng</b> và <b>22–23h đêm</b>, trùng với giờ mở video (xem Chặng 1). Người học hỏi ngay khi đang xem.</p>
<p class="note">Sau một lần bị AI từ chối, người học hỏi tiếp trong 10 phút với tỷ lệ {pct(HB["H2"]["hoi_tiep_10_phut_sau_tra_loi_ngoai_pham_vi"],0)} (n={HB["H2"]["n_ngoai"]}), so với {pct(HB["H2"]["hoi_tiep_10_phut_sau_tra_loi_binh_thuong"],0)} sau câu trả lời bình thường (n={vn(HB["H2"]["n_thuong"])}).</p></div>
</div>
<div class="row">
<div class="card"><h3>Sổ hiểu bài · từ ngày ra mắt 17/11, ai dùng và dùng tới đâu?</h3><p class="q">Phễu trên người học hoạt động từ 17/11 (người khác nhau).</p>{funnel_html}
<p class="note">Sổ được mở nhiều ({pct(N4["mo"]["tren_hoat_dong_17_11"],0)}) nhưng chỉ {pct(N4["viet"]["tren_hoat_dong_17_11"],0)} người viết. Ai đã viết thì thường làm tiếp: {N4["nguoi_viet_lai"]}/{N4["viet_it_nhat_1_y"]} người viết lại sau nhận xét, {pct(N4["y_viet_lai_sau_nhan_xet"],0)} số ý được nhờ nhận xét ≥2 lần.</p></div>
<div class="card"><h3>Sổ hiểu bài · theo ngày</h3><p class="q">Số người mở sổ, nhờ Snoop nhận xét, viết lại sau nhận xét, mỗi ngày.</p>
<div class="legend"><span class="sw" style="background:{C1}"></span>Mở sổ<span class="sw" style="background:{C2}"></span>Nhờ nhận xét<span class="sw" style="background:{C3}"></span>Viết lại sau nhận xét</div>{chartB3}
<p class="note">Đỉnh ngày 27/11 ({int(b3.loc["2026-11-27","nguoi_mo_so"])} người mở sổ, {int(b3.loc["2026-11-27","nguoi_nho_nhan_xet"])} người nhờ nhận xét) trùng ngày đông nhất của ngày học 14–15: sổ được dùng khi có đợt bài mới, không tự duy trì giữa các đợt.</p></div>
</div>

{secB4}
<h2>C. Phân nhóm người dùng <small>· Chặng 4</small></h2>
{secC}
</div></body></html>"""
with open(os.path.join(ROOT, "dashboard", "dashboard.html"), "w", encoding="utf-8") as fh:
    fh.write(html)
print("ok")
