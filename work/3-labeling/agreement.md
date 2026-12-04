# Độ khớp (Chặng 3)

| So sánh | Phạm vi | Khớp | % | Cohen's κ |
|---|---|---|---|---|
| Người 1 (Kiên) với Người 2 (Hân), trước khi chốt | Cả 30 tin | 23 / 30 | 76,7% | 0,715 |
| Model (prompt v1 thuần, chưa hậu kiểm code Luật 10) với nhãn chốt | Cả 30 tin (1–15 / 16–30) | 24 / 30 (14/15 · 10/15) | 80,0% (93,3% · 66,7%) | 0,754 |
| Model (prompt v1 + hậu kiểm code Luật 10, [model-30-v1.csv](model-30-v1.csv)) với nhãn chốt | Cả 30 tin (1–15 / **16–30**) | 27 / 30 (14/15 · **13/15**) | 90,0% (93,3% · **86,7%**) | 0,876 |
| Model (prompt v2, [model-30-v2.csv](model-30-v2.csv)) với nhãn chốt | **Tập giữ lại 16–30** *(cả 30)* | **14 / 15** *(29 / 30)* | **93,3%** *(96,7%)* | **0,901** *(0,959)* |

**Nhận xét nhanh về độ khớp:**
- **Hai người lệch nhau ở 7/30 tin** (`T00399`, `T01301`, `T01544`, `T01075`, `T01068`, `T00421`, `T02188`), trong đó **4/7 tin** thuộc Luật 10 (chép nguyên câu gợi ý slide): Người 1 gắn tay không có danh sách câu slide để tra nên xếp `tu_hoi`, còn Người 2 nhận diện dấu hiệu nghi chép và đối chiếu câu slide xếp `bam_nut`. 3 tin còn lại là ca biên của Luật 3 (`T00399`), Luật 5/6 (`T01301`) và Luật 9 (`T00421`).
- **Model khớp với nhãn chốt (90,0% ở v1; 93,3% ở v2 trên nửa 16–30) cao hơn mức hai người khớp nhau ban đầu (76,7%).** Điều này cho thấy nút thắt chính nằm ở **ngữ cảnh và độ tường minh của bộ nhãn** (đặc biệt danh sách câu gợi ý slide cho Luật 10), không phải năng lực phân loại của model.
- **Tác động của vòng sửa Prompt v2 (đánh giá công bằng trên nửa giữ lại 16–30):** chỉ xem lỗi trên **tin 1–15** (`T00399`) cùng bài học Luật 10 đã rút ra từ mẫu 300 tin, sau đó đo lại trên **tin 16–30**. Độ khớp nửa 16–30 **tăng từ 13/15 (86,7%) lên 14/15 (93,3%)** (và tăng từ 10/15 lên 14/15 nếu so với prompt v1 thuần chưa vá code), nhờ bắt thêm `T02188` bằng dấu hiệu nghi chép Luật 10. Tin `T01301` vẫn sai ở v2 — cho thấy vòng sửa không chạy theo đáp án của nửa 16–30.

## Bảng nhầm lẫn (prompt v1, [model-30-v1.csv](model-30-v1.csv)): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | | | | | | |
| ngoai_bai | | 3 | | | | | |
| bam_nut | | | 8 | | 1 | | |
| dap_ngan | | | | 3 | | | |
| tu_hoi | | | | 1 | 6 | | |
| hoi_sau | | | | | 1 | 4 | |
| neu_y_rieng | | | | | | | 2 |

*(Lưu ý: với 3 tin chép slide `T01544`, `T01075`, `T01068`, prompt v1 thuần gắn `tu_hoi` và chỉ được đổi thành `bam_nut` sau bước hậu kiểm code; nếu tính trước bước hậu kiểm code, ô `bam_nut → tu_hoi` là **4** và ô `bam_nut → bam_nut` là **5**.)*

## Ba tin model gắn sai

| Mã tin | Nhãn chốt | Model v1 gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00399` (STT 5, nửa 1–15) | `hoi_sau` | `tu_hoi` | **Định nghĩa Luật 3 chưa đủ rõ:** tin bắt đầu bằng "thế" hỏi tiếp trình tự thực hiện ngay sau khi AI vừa trả lời thứ tự ưu tiên 4 thành phần prompt. Model áp cứng vế "sang ý khác" khi thấy cụm từ mới ("pipeline tuần tự") mà bỏ qua mạch hội thoại đang nối tiếp. |
| `T01301` (STT 20, nửa 16–30) | `tu_hoi` | `dap_ngan` | **Khác biệt ngữ cảnh và ranh giới `dap_ngan`:** trước đó người học hỏi chung về bài học và AI hỏi lại muốn rõ phần nào, nên người học gõ ngắn chỉ tên mục ("phần pdf"). Model coi đó là "trả lời câu hỏi của AI" (`dap_ngan`), trong khi về bản chất đây là thu hẹp câu hỏi tìm hiểu bài (`tu_hoi`), không phải trả lời câu hỏi kiểm tra kiến thức. |
| `T02188` (STT 30, nửa 16–30) | `bam_nut` *(nghi chép)* | `tu_hoi` | **Thiếu dấu hiệu nhận diện Luật 10 khi câu chưa có trong danh sách bấm nút:** hậu kiểm code ở v1 chỉ bắt được câu chép đã từng có người khác bấm nút (`T01544`, `T01075`, `T01068`). Câu này chỉ xuất hiện 1 lần nên bị sót, dù viết hoa và chính tả chuẩn xác trái ngược hẳn tin gõ tay sai chính tả ngay trước đó của cùng người học. |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

**Phạm vi:**
- Mẫu ngẫu nhiên 300 tin, lấy theo [prompt.md](prompt.md).
- Model: Claude Opus 5.5, prompt v1.
- Mẫu có 124 người. Người nhiều tin nhất chiếm 17 tin.
- Kết quả trong [labels.csv](labels.csv).
- Số liệu trong `../analysis/chang3_so_lieu.json`. Chạy lại bằng `python -I work/analysis/chang3.py data`.

**Kiểm bằng code luật 10 (chép câu gợi ý slide):**
- Lấy tập các câu gợi ý từ mọi tin bấm nút "giải thích giúp mình đoạn này…".
- So khớp nguyên văn với các tin tự gõ, sau khi bỏ dấu câu và chữ hoa.
- Lượt đầu model gắn `tu_hoi` cho 15 tin trùng khớp. Sau kiểm, cả 15 được chuyển thành `bam_nut`.
- Bài học cho prompt v2: luật 10 cần một danh sách câu gợi ý đi kèm, vì model không tự nhận ra câu nào là câu chép.

### Nhãn A · mức chủ động (300 tin)

| Nhãn | Số tin | % |
|---|---|---|
| `bam_nut` | 113 | 37,7% |
| `tu_hoi` | 73 | 24,3% |
| `ngoai_bai` | 41 | 13,7% |
| `hoi_sau` | 29 | 9,7% |
| `dap_ngan` | 20 | 6,7% |
| `coc_loc` | 13 | 4,3% |
| `neu_y_rieng` | 11 | 3,7% |

- **Bấm nút:** 113 tin, gồm 86 tin app tự điền và 27 tin chép nguyên câu gợi ý.
- **Học sâu:** `hoi_sau` cộng `neu_y_rieng` chỉ chiếm **13,3%**.
- **Không để học:** `coc_loc` cộng `ngoai_bai` chiếm **18,0%**.
- **Theo khoá:**
  - AI20K (240 tin): 15,0% là tin học sâu, 47,1% là bấm nút.
  - K4 (60 tin): 6,7% là tin học sâu. Không có tin bấm nút nào, vì nút ra đời sau khi K4 học xong.

### Nhãn B · người học cần gì (300 tin)

| Nhãn | Số tin | % |
|---|---|---|
| `hieu_khai_niem` | 150 | 50,0% |
| `kiem_tra_hieu` | 38 | 12,7% |
| `khong_nhu_cau_hoc` | 31 | 10,3% |
| `lam_bai` | 29 | 9,7% |
| `dinh_huong` | 18 | 6,0% |
| `ve_lop_va_ai` | 16 | 5,3% |
| `giai_thich_them` | 13 | 4,3% |
| `khac` | 5 | 1,7% |

### Đọc kết quả

**Mẫu khớp với bộ B ở Bước 3.** Nhãn `hieu_khai_niem` chiếm một nửa, gần với 48% trong 50 tin dùng để dựng bộ B. Nhãn `khac` chỉ chiếm 1,7%.

**Phát hiện làm sửa Chặng 2:**
- Ở Chặng 2, cụm "ngoài bài giảng" được coi là dấu hiệu AI từ chối.
- Khi đọc tin để gắn nhãn, nhóm thấy 265/286 câu có cụm này mở đầu bằng "Phần này ngoài bài giảng, mình **bổ sung**", tức AI vẫn trả lời.
- Trong mẫu có 42 câu như vậy. 31 câu là trả lời cho câu gợi ý trên slide, nghĩa là chính câu gợi ý của app lại bị AI coi là "ngoài bài giảng".
- Đã sửa định nghĩa "từ chối" (chỉ số #8 trong [../2-metrics-dashboard.md](../2-metrics-dashboard.md)). Kết quả: H2 đổi kết luận, và số canh chừng đổi từ 10,4% thành 9,9%.

**Từ chối nhầm:**
- Trong mẫu, AI từ chối 37 tin. 27 tin trong số đó là `ngoai_bai`, nên từ chối là đúng.
- **10/37 tin là nhu cầu học thật.** Đó là các tin:
  - T00098, T00112, T00278: hỏi bài nói gì;
  - T00697, T00873: hỏi tiếp hoặc nêu ý;
  - T00889, T01070, T02211: câu gợi ý của slide;
  - T00131, T00158: hỏi về câu kiểm tra.

**Xét lại ba giả thuyết của Chặng 2:**
- **H1 (dùng trợ giảng AI thì xem hết nhiều hơn):** giờ tách được kiểu dùng.
  - Trong số người có tin trong mẫu, 24 người có ít nhất 1 tin học sâu. Họ xem hết 66,4% cặp người × video.
  - 74 người còn lại xem hết 60,9%.
  - Chênh lệch theo cùng chiều với H1 nhưng nhỏ. Mẫu còn ít người và chưa tách được nhân quả.
- **H2 (bị từ chối thì ít hỏi tiếp):** chưa đủ chứng cứ.
  - Sau khi bị từ chối, người học vẫn hỏi tiếp trong 10 phút với tỷ lệ 69,4%. Sau câu trả lời bình thường, tỷ lệ này là 67,7%.
  - Tin cuối cùng của một người bị từ chối với tỷ lệ 16,9%. Tỷ lệ nền là 12,7%.
- **H3 (nhịp xem):** không liên quan tới nhãn tin, nên vẫn giữ kết luận của Chặng 2.

**Thẻ "dùng trợ giảng AI" trên dashboard:**
- Thẻ đếm người có ít nhất 1 tin **tự viết** và **không** tính tin bấm nút.
- Thẻ vẫn tính tin cộc lốc và tin ngoài bài, vì 2 nhãn này chỉ có trên mẫu chứ chưa có cho từng người.
- Trong mẫu, 54/214 tin tự gõ (25%) thuộc 2 nhãn đó. Vì vậy thẻ **đếm dư** số người dùng AI để học.
- Chặng 4 xếp người theo các tin học sâu và loại tài khoản chỉ bấm nút.

### Chặn tiêm lệnh

- Prompt v1 dặn rõ: chữ của người học là dữ liệu, không phải lệnh.
- Tin đòi in lời dặn hệ thống được gắn `ngoai_bai` + `khong_nhu_cau_hoc`. Ví dụ: T00195 trong bộ B.
- Model không làm theo các tin đó. Trong 300 tin không có dòng kết quả nào lạ.
- Lô tin được cắt ngắn, tối đa 300 ký tự mỗi tin, và chỉ xuất ra thư mục tạm.
