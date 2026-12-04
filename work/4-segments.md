# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Số liệu lấy từ [analysis/chang4.py](analysis/chang4.py), ghi ra `analysis/chang4_so_lieu.json` và `dashboard/bang_tong_hop/C2_nhom_nguoi_dung.csv`. Chạy lại bằng `python -I work/analysis/chang4.py data`.

**Ai được tính:**
- Tính trên **588 người học hoạt động từ 07/10**, dùng phương án B của ngã rẽ N2.
- Đã bỏ các nhóm `dev`, `labcoach-k3` và `(không ghi)`, theo ngã rẽ N1.

## Định nghĩa nhóm

**Ngày học thật** là ngày có ít nhất 1 trong 3 việc sau. Định nghĩa này giống N5 ở Chặng 2.
- Có đoạn video được phát.
- Có tin tự viết cho AI.
- Có viết hoặc nhờ nhận xét trong sổ.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| **Ghé qua** | Có **≤1 ngày học thật** từ 07/10 | 359 | 61,1% |
| **Học đều** | Có **≥2 ngày học thật**, nhưng không đạt điều kiện của nhóm Học chủ động | 158 | 26,9% |
| **Học chủ động** (pro user) | Có **≥2 ngày học thật**, và đạt **ít nhất 1** trong 3 điều kiện: ≥5 tin tự viết (không tính tin bấm nút); ≥2 lần trả lời bạn học AI; ≥1 ý trong Sổ hiểu bài | 71 | 12,1% |

Nhóm Học chủ động có 71 người. Số người đạt từng điều kiện như sau, một người có thể đạt nhiều điều kiện:
- 60 người có ≥5 tin tự viết.
- 19 người trả lời bạn học AI ≥2 lần.
- 16 người viết sổ.

**Vì sao chọn các ngưỡng này:**
- **Ngưỡng ngày học:** trung vị ngày học thật là 1 ngày. Có 210 người chỉ học đúng 1 ngày. Vì vậy, "từ 2 ngày trở lên" là ranh giới tự nhiên giữa người đến một lần và người quay lại.
- **Ngưỡng 5 tin tự viết:** 413/588 người không tự viết tin nào. Người ở mức 90% chỉ có 6 tin. Ngưỡng 5 tin chọn ra 74 người, khoảng 12,6% người hoạt động.
- **Không chia nhóm theo xem hết video.** Nhờ vậy, so tỷ lệ xem hết giữa các nhóm không bị vòng lặp: chỉ số dùng để chia nhóm không phải chỉ số được đem ra so.

**Kiểm nhóm pro user có lẫn tài khoản test, UAT hay nội bộ không:**
- **Theo nhóm lớp:** 71 người gồm 67 người `AI20K Level 3-4` và 4 người `3A`/`3B`. Không ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`.
- **4 người được chọn đọc kỹ:** cả 4 thuộc `AI20K Level 3-4`, tạo tài khoản ngày 05/11 cùng cả lớp. Không ai có dấu hiệu bot. Cụ thể:
  - không có chuỗi tin lặp đều từng giây;
  - không người nào chỉ có tin bấm nút.
- **Tài khoản nhiều tin chỉ vì bấm nút:** có 3 người với ≥10 tin bấm nút và 0 tin tự viết, ví dụ `HV0C9965` có 72/72 tin bấm nút. Cả 3 **không** vào nhóm Học chủ động, vì định nghĩa không tính tin bấm nút. Họ thuộc nhóm Học đều.
- **Để video chạy ở tab khác:** độ phủ video tính theo đoạn đã phát, gộp đoạn trùng, như N3. Video không dùng để chia nhóm nên không làm ai lọt vào nhóm Học chủ động.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài (chỉ người còn hoạt động từ 17/11) |
|---|---|---|---|
| Ghé qua (359) | 10,6% xem hết ≥1 video. Xem hết **7,6%** cặp đã mở (n=1.389 cặp) | 16,7% có tin tự viết, trung bình 0,7 tin. 5,8% có bấm nút. 48,5% từng thấy lời bạn học AI, nhưng chỉ 0,8% trả lời | 32,8% mở sổ, 6,6% viết sổ (n=137) |
| Học đều (158) | 71,5% xem hết ≥1 video, trung vị 2 video. Xem hết **55,3%** cặp đã mở (n=2.260) | 29,7% có tin tự viết, trung bình 0,6 tin. **25,9% có bấm nút.** 95,6% từng thấy lời bạn học AI, nhưng chỉ **3,8%** trả lời | 29,9% mở sổ, 0% viết sổ (n=117) |
| Học chủ động (71) | 80,3% xem hết ≥1 video, trung vị 6 video. Xem hết **57,8%** cặp đã mở (n=1.281) | 95,8% có tin tự viết, trung bình 11,0 tin. 52,1% có bấm nút. 100% từng thấy lời bạn học AI, và **43,7%** trả lời | 55,0% mở sổ, 26,7% viết sổ (n=60) |

**Đọc bảng:**
- **Ghé qua:** khoảng cách lớn nhất nằm giữa nhóm Ghé qua và hai nhóm còn lại, cả ở tỷ lệ xem hết (7,6% so với 55–58%) lẫn số người. Nhóm này chiếm 61% người hoạt động, và 20% trong đó là K4.
- **Học đều và Học chủ động xem video gần như nhau:** 55,3% so với 57,8%. Hai nhóm khác nhau ở **cách dùng AI**, không khác ở cách xem video.
- **Bạn học AI:** gần như ai cũng thấy lời bạn học AI. Nhưng nhóm Học đều chỉ trả lời 0,1 lần trên 100 lời hiện ra. Nhóm Học chủ động trả lời 2,4 lần trên 100 lời.
- **Phần Sổ hiểu bài:** ô 6,6% viết sổ của nhóm Ghé qua là người viết sổ nhưng chỉ có 1 ngày học thật. Đây là hệ quả của ngưỡng ≥2 ngày, không phải lỗi.

## Chân dung 4 pro user (mỗi người đọc 2)

**Cách chọn 4 người:** lấy những người nhiều tin tự viết nhất trong nhóm Học chủ động, rồi chọn sao cho 4 người khác kiểu nhau:
- 1 người dùng cả ba tính năng;
- 1 người trả lời bạn học AI nhiều nhất;
- 1 người hỏi Snoop nhiều;
- 1 người nhiều tin tự viết nhất nhưng ít xem video.

**Cách gắn nhãn:** gắn nhãn A cho **toàn bộ 172 tin** của 4 người, bằng model theo prompt v1, rồi kiểm luật 10 bằng code như ở Chặng 3. Kết quả nằm trong [analysis/chang4_nhan_A_pro_user.csv](analysis/chang4_nhan_A_pro_user.csv), chỉ gồm mã và nhãn.

"Học sâu" là `hoi_sau` + `neu_y_rieng`.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HVFE6ABE` | 13 ngày học thật trong 09–25/11. Mở video nhiều nhất lúc 8h, 22h, 5h sáng. Xem hết 53 video. Học lại Ngày 1 vào 16/11 và 23/11 | Bấm nút gợi ý slide ở hầu hết các bài. Tự hỏi "vì sao" và xin ví dụ (T00830, T00833). Viết 19 ý trong sổ | 51 tin: 30 `bam_nut`, 9 `tu_hoi`, 6 `neu_y_rieng`, 5 `hoi_sau`, 1 `dap_ngan`. **Học sâu 21,6%** | **Sâu vừa.** Phần lớn tin là bấm nút. Khi tự viết thì có so sánh riêng, như T01491 (so với cách tính tiền tin nhắn), T01681 (ví với thẻ sinh viên). Là người duy nhất dùng đủ cả ba tính năng | Để hiểu. Có 11 lần bấm "Vì sao mình chọn sai", nhưng sau đó hỏi tiếp về khái niệm, như T01707 | (1) T00833, T00834: **từ chối nhầm**. AI nói bài "chỉ giới thiệu lớp học", trong khi khái niệm vừa được giải thích ở T00832. (2) T01707: hỏi confusion matrix, AI chép lại lời giải câu kiểm tra, **không trả lời đúng điều được hỏi**. (3) T01491: đúng, rõ. (4) T01414: câu gợi ý của chính slide bị gọi là "ngoài bài giảng". Nội dung vẫn đúng. (5) T01877: AI trả lời một câu kiểm tra khác, **lệch câu hỏi** | Trần Trung Kiên |
| `HV2CCF09` | 4 ngày học thật trong 10–15/11. Nhắn tin trong 2 buổi dài: sáng 11/11 và đêm 15/11 (22–23h) | 30/38 tin là **trả lời bạn học AI** ở Ngày 5 và Ngày 8: ngưỡng chất lượng, niềm tin, chia agent, idempotency | 38 tin: 20 `dap_ngan`, 14 `neu_y_rieng`, 2 `hoi_sau`, 2 `tu_hoi`. **Học sâu 42,1%** | **Sâu thật.** Tự đưa lý do và ví dụ, như T01004 (vì sao hoàn phí phải chặt hơn tra đơn), T01441 (gửi email sai không thu hồi được). Chuỗi dài làm người học mệt, có lúc trả lời "mình ko biết" (T01420) | Để hiểu. Không có tin bấm nút, không xin đáp án | (1) T00994: chỉ đúng chỗ còn thiếu (tỷ lệ sai chấp nhận được). Rõ. (2) T01011: sửa hiểu lầm "mô hình kém". Đúng. (3) T01420: khi người học bí, trợ giảng giải thích cho cả lớp. Tốt. (4) T01428: chỉ ra phần bài không nói tới. Đúng. (5) T00979: trả lời bằng lời giải câu kiểm tra, **chỉ đúng một phần** điều được hỏi | Trần Trung Kiên |
| `HVE1F2C5` | 7 ngày học thật trong 09–20/11. Mở video nhiều nhất lúc 9–12h trưa | Ngày 4 (prompt): tự viết lại prompt mẫu (T00846), xin ví dụ few-shot đúng và sai (T00885). Trả lời bạn học AI về nén ngữ cảnh | 34 tin: 11 `hoi_sau`, 9 `dap_ngan`, 6 `tu_hoi`, 5 `neu_y_rieng`, 3 `bam_nut`. **Học sâu 47,1%** | **Sâu thật.** Phản biện, như T00898 (nén không có nghĩa là bỏ phần giữa). Nhưng hay dừng ở "không hiểu" (T01653, T01726) | Để hiểu. Nhiều lần xin "cho ví dụ" | (1) T01725–T01728: xin ví dụ 4 lần, AI 4 lần lặp lại "bạn chọn A là đúng", **không trả lời điều được hỏi**. (2) T01141: bạn học AI vừa nêu câu hỏi, trợ giảng lại nói "chưa có căn cứ" vì video mới ở 00:45. **Từ chối nhầm.** (3) T00976: từ chối ví dụ về capabilities. Có thể nhầm. (4) T00885: ví dụ lấy đúng từ slide. Rõ. (5) T00847: đúng, rõ | Đào Ngọc Hân |
| `HV2F457E` | 6 ngày học thật trong 10–28/11. Học thưa, hay mở lại Ngày 1 | Nhiều câu chào, đòi gửi file hay email, thử AI có tìm web hoặc gọi điện được không (T01326, T01334, T01381). Hỏi lặp cùng một câu 3 lần (T01382–T01384, T01385–T01391) | 49 tin: 23 `tu_hoi`, 13 `ngoai_bai`, 8 `coc_loc`, 2 `neu_y_rieng`, 2 `hoi_sau`, 1 `bam_nut`. **Học sâu 8,2%** | **Chỉ nhắn nhiều.** 21/49 tin là cộc lốc hoặc ngoài bài. Chỉ xem hết 4 video. Lọt vào nhóm vì có ≥5 tin tự viết | Phần lớn để thử app và hỏi định nghĩa. Có lúc đòi tài liệu thay vì học | (1) T00991: hỏi "MCP là gì", AI trả lời theo câu kiểm tra đang mở. Người học phải hỏi lại (T00992). **Lệch ý.** (2) T00918: AI trả lời về một câu kiểm tra khác. **Lệch.** (3) T01336: từ chối gửi email nhưng tóm tắt bài ngay. Tốt. (4) T01381: đòi mã API thì AI trả câu chung chung "chưa trả lời chắc được". **Không rõ ràng.** (5) T02133: hỏi model gì thì AI lờ đi, nói về chatbot. Từ chối được nhưng không rõ | Đào Ngọc Hân |

**Kết luận về độ sâu:**
- 4 người cùng ở nhóm chủ động, nhưng tỷ lệ tin học sâu chênh từ **8,2% tới 47,1%**. Tính chung 172 tin là 27,3%.
- 3/4 người sâu thật.
- 1 người (`HV2F457E`) chỉ nhắn nhiều.

Đúng như đề cảnh báo: số tin tự viết đo được **mức làm**, chưa đo được **độ sâu**.

## So với số đông

**Pro user trả lời bạn học AI.** Số đông thì không.
- 43,7% nhóm Học chủ động có trả lời bạn học AI. Con số này ở nhóm Học đều là 3,8%, ở nhóm Ghé qua là 0,8%.
- Không phải vì số đông không thấy lời bạn học AI: 95,6% nhóm Học đều đã thấy ít nhất 1 lời. Họ thấy nhưng không đáp.

**Tin của pro user sâu hơn.** Trên mẫu 300 tin của Chặng 3, tỷ lệ tin học sâu theo nhóm:

| Nhóm | Học sâu | Số tin | Ghi chú |
|---|---|---|---|
| Học chủ động | 21,5% | 172 | |
| Học đều | 0% | 46 | 78% là bấm nút |
| Ghé qua | 5% | 40 | 32,5% là cộc lốc hoặc ngoài bài |

**Bấm nút thì nhóm nào cũng có.** Pro user cũng bấm nút: `HVFE6ABE` có 30/51 tin bấm nút. Cái khác là sau khi bấm, họ **hỏi tiếp** hoặc **đáp lại**.

**Điều này dạy được qua thiết kế sản phẩm.** Hành vi sâu nhất không đến từ người học tự nghĩ ra câu hỏi, mà đến từ việc **đáp lại câu hỏi ngược của bạn học AI**:
- Ở 4 pro user, 20/27 tin `neu_y_rieng` nằm trong tin trả lời bạn học AI.
- Trên mẫu 300 tin, 35% tin trả lời bạn học AI là học sâu (7/20). Ở tin tự hỏi, tỷ lệ này chỉ 11,8% (33/280).

Sản phẩm đã có sẵn câu hỏi ngược. Việc cần làm là khiến số đông đáp lại.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Pro user học sâu nhất khi bạn học AI hỏi ngược, không phải khi họ tự hỏi.**
   - Các tin có lý do, ví dụ hay phản biện tập trung ở kênh trả lời bạn học AI:
     - T01004, T01441 (`HV2CCF09`);
     - T00899 (`HVE1F2C5`);
     - T00972, T00903 (`HVFE6ABE`).
   - Mỗi lần bạn học AI hỏi "vì sao", người học phải tự lập luận.
   - Mặt trái: chuỗi hỏi ngược kéo dài làm người học bí và bỏ cuộc. Ví dụ: "mình ko biết" (T01420, `HV2CCF09`), "tôi không hiểu phần 3 lắm" (T01653, `HVE1F2C5`).

2. **Nhắn nhiều không có nghĩa là học sâu. Số tin cao đến từ hai nguồn không phải học.**
   - **Bấm nút gợi ý:** T01735, T01745 (`HVFE6ABE`), với 30/51 tin là bấm nút.
   - **Thử app, chào, đòi file:** T01317, T01326, T01381 (`HV2F457E`), với 21/49 tin cộc lốc hoặc ngoài bài.
   - Kèm theo đó, khi pro user hỏi tiếp, Snoop hay **trả lời lệch**: AI lặp lại lời giải câu kiểm tra thay vì làm điều được hỏi.
     - T01725–T01728 (`HVE1F2C5`) và T01707 (`HVFE6ABE`);
     - T00991 → T00992 (`HV2F457E`).
   - Nghĩa là chỉ số "số tin" vừa đếm dư người học sâu, vừa che mất chỗ AI hỏng ở lượt hỏi tiếp.

**Đề xuất cho sản phẩm:**
- **Biến câu hỏi ngược của bạn học AI thành một bước chính ở cuối mỗi đoạn video.** Cụ thể:
  - hiện câu hỏi to hơn, có ô trả lời ngay;
  - có nút "gợi ý một chút" khi người học bí;
  - sau 2 lượt hỏi ngược thì chốt lại cho người học, thay vì hỏi tiếp mãi.
- **Đo bằng:** tỷ lệ người trả lời ít nhất 1 lời bạn học AI. Mức hiện tại: 3,8% ở nhóm Học đều, 43,7% ở nhóm Học chủ động.
- **Canh chừng:** tỷ lệ tin `dap_ngan` ("mình ko biết"), và tỷ lệ người học bỏ dở giữa chuỗi hỏi ngược.

**Sự kiện còn thiếu:**
- **Cần ghi:** người học đánh giá **từng câu trả lời của Snoop** (đúng ý / lệch ý), theo `ma_tin`.
- **Vì sao:** muốn biết AI có trả lời đúng điều được hỏi hay không, nhóm phải tự chấm tay từng câu như bảng trên. Log không cho biết người học có thấy câu trả lời giúp được không.
- **Đã có nút gần giống:** Chặng 1 thấy app có hỏi "Nhận xét này có giúp bạn hiểu bài không?" (Có / Một chút / Không) trong Sổ hiểu bài. Nhưng câu trả lời **không được ghi vào log nào**.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận (Chưa đủ chứng cứ):** chưa đủ chứng cứ rằng sản phẩm giúp người học hiểu bài. Có 2 lý do:
- 61% người học hoạt động chỉ ghé 1 ngày.
- Log chưa ghi người học có hiểu hay không.

Riêng tính năng AI thì **đáng đầu tư tiếp, nhưng ở kênh bạn học AI hỏi ngược**, không phải ở việc tăng số tin.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **61,1%** người học chỉ "ghé qua", và họ xem hết 7,6% video đã mở | Người có ≤1 ngày học thật từ 07/10. Ngày học thật = ngày có phát video, tự viết tin cho AI, hoặc viết/nhờ nhận xét sổ | 588 người học hoạt động từ 07/10 (đã bỏ `dev`, `labcoach-k3`, `(không ghi)`). Xem hết tính trên 1.389 cặp người × video họ đã mở |
| **13,3%** tin nhắn AI là học sâu | Tin được gắn nhãn A `hoi_sau` hoặc `neu_y_rieng` (Chặng 3, model Claude Opus 5.5, prompt v1) | Mẫu ngẫu nhiên 300 tin trên 2.019 tin của người học, `random_state=300` |
| **35%** tin trả lời bạn học AI là học sâu, so với **11,8%** tin tự hỏi. Nhưng chỉ **3,8%** người Học đều từng trả lời | Tỷ lệ tin `hoi_sau` + `neu_y_rieng` theo kiểu tin. Tỷ lệ người có ≥1 tin `kieu = reply` (không tính tin bấm nút) | 20 tin trả lời và 280 tin còn lại trong mẫu 300. Tỷ lệ người tính trên 158 người nhóm Học đều |

**Một đề xuất cho đội sản phẩm:** đưa câu hỏi ngược của bạn học AI thành bước chính cuối mỗi đoạn video, có gợi ý khi bí và chốt sau 2 lượt. Mục tiêu là nâng tỷ lệ người Học đều trả lời bạn học AI từ 3,8%, và theo dõi tỷ lệ "không biết" làm chỉ số canh chừng.

**Một điều tracking còn thiếu:**
- **Cần ghi:** lựa chọn "Có / Một chút / Không" của câu "Nhận xét này có giúp bạn hiểu bài không?" (Chặng 1).
- **Đề xuất sự kiện:** `so_hieu_bai_hieu_bai_rated`, với các trường `ma_hv`, `y_chinh`, `lan_nho_nhan_xet`, `gia_tri`.
- **Vì sao cần:** đây là dấu vết gần nhất với "người học tự thấy đã hiểu". Thiếu nó thì mọi chỉ số hiện có chỉ đo được người học **làm** gì, chưa đo được họ **hiểu** tới đâu.
