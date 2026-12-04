# Chặng 2 · Đo và dựng dashboard

Mọi con số trong file này tính bằng [analysis/chang2.py](analysis/chang2.py) (thư viện chung: [analysis/preclass.py](analysis/preclass.py)) và được lưu đầy đủ trong [analysis/chang2_so_lieu.json](analysis/chang2_so_lieu.json). Chạy lại bằng lệnh `python -I work/analysis/chang2.py data` từ gốc repo.

**Quy ước chung cho mọi số bên dưới** (trừ khi ghi khác):
- **Người học thật** là tài khoản lớp sau khi lọc theo N1: 2.036 tài khoản.
- **Người học hoạt động** là người có ≥1 dấu vết do chính người học làm trong khung 07/10–30/11, theo N2: **588 người**, gồm 504 người khoá AI20K và 84 người khoá K4.
- **Xem hết** là phần video đã phát, đoạn trùng chỉ tính một lần, đạt ≥80% độ dài video, theo N3.
- **Tin tự viết** là tin trong `05` mà không phải câu do app tự điền khi bấm nút ("giải thích giúp mình đoạn này trong bài giảng…", "Vì sao mình chọn sai câu này?").

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **North Star:** lượt người × bài học đạt core action, theo tuần | Số cặp (người học, ngày học N) có **xem hết ≥1 video của bài N** **và** **≥1 lượt tự tạo ý về bài N** (tin tự viết cho AI, hoặc một ý trong Sổ hiểu bài). Một cặp được tính vào tuần mà cả hai điều kiện đã xảy ra | `04`: `cac_doan_da_xem`, `video`; `03`: `do_dai_giay`, `ngay_hoc`; `05`: `cau_hoc_vien_viet` (để tách tin bấm nút), `ngay_hoc`; `07`: `ngay_hoc` | Outcome (đo gián tiếp) | Đúng với core action ở Chặng 1: người học vừa nạp nội dung vừa tự làm ra một điều gì đó. Đếm theo **bài học**, khớp nhịp theo ngày học của khoá, không đếm theo ngày như DAU |
| 2 | **Activation** (khoá AI20K) | Tỷ lệ người học xem hết ≥1 video trong 7 ngày kể từ **ngày đầu tiên có dấu vết** | `02`, `04`, `05`, `08`: `thoi_diem_vn` (để lấy ngày đầu); `04` và `03` (để xác định xem hết) | Outcome (đo gián tiếp) | Lần đầu nhận được nội dung bài thật sự. Không dùng `ngay_tao_tai_khoan`, vì tài khoản được tạo hàng loạt |
| 3 | **Retention**: quay lại học ở tuần 1 (đủ 6 thành phần bên dưới) | Tỷ lệ người có ≥1 **ngày học thật** trong ngày 7–13 sau ngày đầu | `04` (`cac_doan_da_xem` không trống), `05` (tin tự viết), `07`, `08` (`so_hieu_bai_reviewed`) | Outcome (đo gián tiếp) | Người học quay lại để **học**, không chỉ để đăng nhập |
| 4 | **Video:** tỷ lệ xem hết | Số cặp người × video xem hết / số cặp người × video đã mở | `04`: `video_opened`, `cac_doan_da_xem`; `03`: `do_dai_giay` | Outcome (đo gián tiếp) | Đo độ sâu của việc xem video. Không dùng `video_ended`, vì sự kiện này có thể sinh ra mà người học không xem hết (xem N3) |
| 5 | **Trợ giảng AI:** tỷ lệ người dùng chủ động | Số người học hoạt động có ≥1 tin tự viết / số người học hoạt động | `05`: `ma_hv`, `cau_hoc_vien_viet`, `thoi_diem_vn` | Output | Đo mức chạm tới tính năng AI. Tách tin bấm nút ra, vì đó là câu app tự điền |
| 6 | **Sổ hiểu bài:** tỷ lệ người viết, và tỷ lệ người viết lại sau nhận xét | Số người viết ≥1 ý / số người hoạt động từ 17/11. Thêm: số người có ý được nhờ nhận xét ≥2 lần / số người đã viết | `07`: `ma_hv`, `so_lan_nho_nhan_xet`; `08`: `so_hieu_bai_opened`; mọi file (để lấy người hoạt động từ 17/11) | Outcome (với chỉ số viết lại) | Viết lại bằng lời mình, rồi sửa theo nhận xét, là dấu vết gần nhất với "tự giải thích được" mà data có |
| 7 | **Chỉ báo sớm:** tự tạo ý trong 7 ngày đầu | Tỷ lệ người học mới có ≥1 tin tự viết hoặc ≥1 ý trong sổ trong 7 ngày kể từ ngày đầu | `05`, `07` | Output | Đo được ngay ở tuần đầu, và đi kèm tỷ lệ quay lại tuần 1 gấp đôi (41% so với 20%) |
| 8 | **Canh chừng:** tỷ lệ câu hỏi bị AI từ chối, và độ trễ | Số tin tự viết mà câu AI trả lời là **từ chối** / số tin tự viết. Từ chối = câu trả lời có "ngoài bài", "ngoài phạm vi", "không trả lời được", "chỉ trả lời trong phạm vi"…, **trừ** câu mở đầu "Phần này ngoài bài giảng, mình bổ sung", vì ở đó AI vẫn trả lời. Thêm: p90 của `do_tre_ms` | `05`: `cau_ai_tra_loi`, `do_tre_ms` | Canh chừng | Nếu đẩy North Star bằng cách ép người học nhắn AI nhiều hơn, AI sẽ gặp nhiều câu ngoài kịch bản hơn và trả lời chậm hơn. Chặng 1 đã thấy Snoop từ chối nhầm một câu hỏi về chính tính năng của app |

Ba góc engagement: **tần suất** là số ngày học thật mỗi tuần (dùng trong N5); **độ sâu** là tỷ lệ xem hết (#4) và North Star (#1); **độ rộng** là số tính năng người học dùng (dùng ở Chặng 4).

**Activation:**
- **Sự kiện bắt đầu:** ngày đầu tiên có dấu vết do người học làm (`02`, `04`, `05`, `08`).
- **Sự kiện activation:** xem hết ≥1 video.
- **Khung thời gian:** 7 ngày.
- **Kết quả:** 32,9% trên 504 người AI20K. Nếu bắt buộc có thêm một lượt tự tạo ý thì còn 16,5%.

Activation chỉ tính khoá AI20K. Khoá K4 bắt đầu từ tháng 9, khi file `04` chưa ghi, nên với cùng luật này K4 chỉ đạt khoảng 11%: con số đó phản ánh việc thiếu log chứ không phải hành vi.

**Retention (6 thành phần):**
1. **Ai:** người học thật thuộc khoá AI20K, có ngày đầu tiên ≤ 16/11, để đủ 14 ngày quan sát. Chỉ tính AI20K vì khoá này bắt đầu sau khi mọi file đã ghi.
2. **Mốc bắt đầu:** ngày đầu tiên có dấu vết do người học làm. Không dùng ngày tạo tài khoản: hơn 1.000 tài khoản được tạo cùng ngày 05/11.
3. **Hành vi tính là quay lại:** có ≥1 **ngày học thật**, tức là trong ngày có một trong các việc sau: phát ≥1 đoạn video (`cac_doan_da_xem` không trống), tự viết tin cho AI, viết một ý hoặc nhờ nhận xét trong sổ. Chỉ đăng nhập hay mở màn hình thì không tính.
4. **Nhịp:** tuần (7 ngày tính từ mốc). Chặng 1 kết luận người học vào app theo đợt bài, 1–2 ngày mỗi tuần, nên tuần là khung nhỏ nhất chắc chắn chứa một đợt bài. Data không có lịch lớp, nên không thể đo chính xác theo từng ngày học.
5. **Kỳ đo:** tuần 1 là ngày 7–13; tuần 2 là ngày 14–20 (chỉ tính người có mốc ≤ 10/11).
6. **Mẫu số:** 431 người cho tuần 1; 320 người cho tuần 2.

Kết quả: **tuần 1 là 25,1%**, tuần 2 là 19,1%.

**North Star:** lượt người × bài học đạt core action mỗi tuần. Kết quả: 70 → 51 → 38 qua ba tuần 09–15/11, 16–22/11, 23–29/11.
**Chỉ báo sớm:** tỷ lệ người học mới tự tạo ý trong 7 ngày đầu. Kết quả: 25,2%.
**Chỉ số canh chừng:** tỷ lệ tin tự viết bị AI từ chối là 9,9%; độ trễ p90 là 4,6 giây.

## Ba giả thuyết
1. **H1.** Người học tự viết tin hỏi AI thì xem hết video nhiều hơn và quay lại học nhiều hơn, vì tự hỏi là dấu hiệu đang chủ động học.
2. **H2.** Người học bị Snoop từ chối ("ngoài phạm vi") thì ít hỏi tiếp hơn, vì thắc mắc không được giải quyết.
3. **H3.** Người học xem bài N quanh đúng ngày học N (±1 ngày so với ngày đông nhất) thì xem hết nhiều hơn người học bù muộn, vì học bù thường xem lướt.

## Lọc tài khoản (Bước 2)

**Các nhóm bỏ đi:**

| Nhóm (`nhom_lop` trong `01`) | Số tài khoản | Có dấu vết | Dựa vào đâu để bỏ |
|---|---|---|---|
| `dev` | 5 | 3 | Tên nhóm là đội phát triển. Hành vi cũng khác hẳn người học: mỗi tài khoản trung bình 76 dòng phiên và 426 dòng video, gấp khoảng 8 lần mức của AI20K Level 3-4 (9,3 và 89,6). Hai tài khoản dev đứng **thứ 1 và thứ 4** trong danh sách người nhắn nhiều nhất (81 và 53 tin). Họ dùng từ 16/09, đúng ngày file `05` bắt đầu ghi, và hỏi kiểu thử hệ thống (chào lặp lại, hỏi ngoài lề, gõ chữ Trung Quốc) |
| `labcoach-k3` | 21 | 0 | Tài khoản của coach, không phải người học. Không có dấu vết nào, nên bỏ đi không làm đổi số |
| `(không ghi)` | 53 | 9 | Không thuộc lớp nào, cột `khoa` trống. 47/53 tài khoản được tạo cùng ngày **15/09**, không trùng đợt nhập lớp nào (10/09 và 05/11). Hành vi giống thử hệ thống: chỉ trong vài phút đã nhảy qua lại giữa ngày học 4 và 26, chào "hi" lặp lại nhiều lần, hỏi slide do ai làm. Đây là quyết định của nhóm vì không chắc chắn: xem ngã rẽ N1 |

**Đã kiểm thêm hành vi lạ trong các nhóm lớp:**
- Người có nhiều dòng video nhất sau khi lọc là `HV0C9965` (AI20K Level 3-4): 2.221 dòng, gấp 3,6 lần mức p99. Tài khoản này thuộc lớp thật, học vào giờ bình thường, xem 26 video. Nhóm **giữ lại**, nhưng ghi chú rằng **cả 72/72 tin của tài khoản này đều do bấm nút**. Ở Chặng 4, tài khoản này không được tính là "chủ động với AI".
- Có tin dò hệ thống hay prompt injection của người học thật (ví dụ T00195). Nhóm **giữ người**, vì họ vẫn là người học; ở Chặng 3, những tin này được gắn nhãn `ngoai_bai`.

**Tài khoản chưa từng dùng:** 1.362/2.036 tài khoản lớp (66,9%) không có dấu vết nào ở bất kỳ file nào. Theo từng nhóm: AI20K Level 3-4 có 487/721 tài khoản từng dùng; AI20K Level 2 chỉ 17/362; 3A 108/329; 3B 61/328; **2A 0/148; 2B 1/148**. Vì vậy mọi tỷ lệ chia cho **người hoạt động**, không chia cho tổng tài khoản.

**Các số chính đổi bao nhiêu:**

| Phương án | Người hoạt động | Xem hết (cặp) | Tự viết tin cho AI | Tổng tin / tin tự viết | Dev trong 10 người nhắn nhiều nhất |
|---|---|---|---|---|---|
| F0: không lọc | 598 | 41,9% | 180 người (30,1%) | 1.729 / 1.190 | 2 |
| F1: bỏ `dev`, `labcoach-k3` | 595 | 42,3% | 178 người (29,9%) | 1.656 / 1.130 | 0 |
| **F2: bỏ thêm `(không ghi)`** (chọn) | **588** | **42,5%** | **175 người (29,8%)** | **1.636 / 1.110** | 0 |

Các tỷ lệ trung bình chỉ đổi dưới 1 điểm, nhưng số tin đổi 5,4% (1.729 → 1.636), và **danh sách người dùng nhiều nhất đổi hẳn**. Không lọc thì 2 trong 10 "pro user" theo số tin là tài khoản dev.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | F2: bỏ `dev`, `labcoach-k3` và `(không ghi)` | 2.036 tài khoản; 588 người hoạt động; xem hết 42,5%; tự viết 29,8% | F1: chỉ bỏ theo tên nhóm (`dev`, `labcoach-k3`) | 2.089 tài khoản; 595 người hoạt động; xem hết 42,3%; tự viết 29,9% | `(không ghi)` không có lớp, được tạo hàng loạt vào một ngày lạ, và có hành vi thử hệ thống. Bỏ 7 người hoạt động chỉ làm số trung bình đổi chưa tới 0,3 điểm, nhưng tránh để tài khoản thử lẫn vào nhóm pro user ở Chặng 4. Nếu coach cho rằng đây là học viên tự đăng ký, số theo F1 đã có sẵn trong bảng |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ≥1 dấu vết **do người học làm** (`02`, `04`, `05`, `08`) trong khung **07/10–30/11**, khi mọi file 02, 04, 05, 06 đều ghi | 588 người (28,9% tài khoản lớp) | Có dấu vết ở **bất kỳ file nào**, kể cả `06` và `07`, trong **toàn kỳ 10/09–30/11** | 674 người (33,1%) | 86 người chỉ hoạt động trước 07/10 (85 người thuộc K4). Thời kỳ đó file `04` và `06` chưa ghi, nên nếu đưa họ vào thì họ thành mẫu số của tỷ lệ xem hết mà không bao giờ có thể vào tử số. File `06` là lời AI hiện ra, không phải hành động của người học. Người **chỉ có chat mà không có dòng `02` nào** (73/291 người có chat, vì `05` ghi từ 16/09 còn `02` từ 25/09) vẫn được tính là hoạt động, vì chat là hành động thật |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị là **cặp người × video**. Xem hết khi phần đã phát, **đoạn trùng chỉ tính một lần**, đạt **≥80%** `do_dai_giay` | 42,5% của 4.930 cặp | (a) Đơn vị là **lượt mở**, cùng luật 80%. (b) Có `video_ended`. (c) Cộng thẳng các đoạn, có tính trùng | (a) 23,3% của 9.626 lượt mở. (b) 40,1%. (c) 43,4%, và có **946 cặp vượt 100%** | Người học hay xem một video qua nhiều lần mở, nên tính theo lượt mở làm số giảm gần một nửa mà không nói gì thêm về việc học. `video_ended` **có thể sinh ra mà không xem hết**: 87 cặp có `video_ended` nhưng phủ dưới 80% (61 cặp dưới 50%), do mở lại từ giữa (321 lượt mở có `mo_tu_giay` > 0) hoặc tua tới gần cuối rồi để chạy hết. Ngược lại, 205 cặp phủ ≥80% nhưng không có `video_ended`. Ngưỡng ít ảnh hưởng: ngưỡng 50%, 90%, 95% cho 45,8%, 41,2%, 39,7%, vì phân bố có hai đỉnh (bỏ sớm hoặc xem tới cuối). 31 cặp thuộc 6 video không có độ dài được loại khỏi tỷ lệ |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | **Viết ≥1 ý** (có dòng trong `07`); mẫu số là **người hoạt động từ 17/11** | 25/314 = **8,0%** | (a) **Mở tab sổ** là dùng. (b) Mẫu số là tài khoản lớp. (c) Mẫu số là người hoạt động từ 07/10 | (a) 113/314 = 36,0%. (b) Viết 1,2%, mở 5,6%. (c) Viết 4,3%, mở 19,2% | Core action của sổ là viết lại bằng lời mình. Mở tab chưa phải là dùng: 485 lần mở nhưng chỉ có 101 ý được viết (sau khi lọc). Sổ ra mắt 17/11, nên chỉ người hoạt động từ ngày đó mới có cơ hội thấy tính năng. Chia cho tổng tài khoản thì tính năng mới bị đánh giá thấp gần 7 lần |
| N5 | Thế nào là quay lại | Đếm **ngày học thật** (phát video, tự viết tin, viết sổ) | Tuần 1: **25,1%** (431 người); tuần 2: 19,1% | (a) Đếm **phiên** (`session_started`). (b) Đếm **mọi dấu vết**, kể cả đăng nhập và mở màn | (a) Tuần 1: 22,7%; tuần 2: 19,1%. (b) Tuần 1: 36,7% | Phiên đếm thiếu: **30,9%** ngày học thật không có `session_started` trong ngày, do phiên mở từ hôm trước và tab để qua đêm. 210/504 người AI20K có số ngày hoạt động nhiều hơn số phiên (trung bình 3,76 ngày so với 3,51 phiên). Ngược lại, đếm mọi dấu vết làm số phình lên 11,6 điểm vì tính cả người chỉ đăng nhập rồi rời đi |

## Kiểm tay 10 cặp người × video (Bước 4)

10 cặp được chọn ngẫu nhiên (hạt giống 20). Mỗi cặp có đầy đủ các dòng dấu vết và phần kết luận tay trong [analysis/kiem_tay_10_cap.md](analysis/kiem_tay_10_cap.md).

**Khớp 10 / 10** (6 cặp xem hết: Cặp 1, 3, 7, 8, 9, 10; 4 cặp không xem hết: Cặp 2, 4, 5, 6). Không có trường hợp lệch giữa kết luận đọc log tay và luật độ phủ không trùng ≥80%.

Các ca đáng chú ý khi kiểm tay:
- **Cặp 3 (`HV375E8A` × `d03-r2-v01`):** bỏ khoảng 36 giây đầu (`19,3–55,1`), nhưng xem trọn phần sau và tua lùi nghe kỹ nhiều lần. Cộng thẳng có trùng vống lên **122%**, trong khi gộp đoạn trùng là **84%** — minh họa rõ vì sao phải loại đoạn trùng.
- **Cặp 7 (`HV739156` × `d02-r2-v03`):** xem qua 2 ngày và tua lại nhiều lần đoạn `0–63,8` trước khi xem hết tới cuối; cộng thẳng ra **229%**, gộp đoạn trùng là **100%**.
- **Cặp 2 (`HV3FB9E8`) và Cặp 6 (`HV59EAB4`):** chỉ phát 3,3 giây rồi chuyển tab liên tục (1%) hoặc chỉ mở video mà không phát giây nào (0%).
- **Cặp 5 (`HVDEC27B` × `d11-r1-v01`):** mở 2 lần nhưng tua nhảy cóc qua nhiều đoạn dài, tổng phủ chỉ 25% nên không xem hết dù có nhiều dòng sự kiện.

## Đối chiếu với AI (Bước 4)

Nhóm đưa hai câu hỏi trên cùng bộ data cho một công cụ AI khác là **Codex** (chế độ không lấy dữ liệu để huấn luyện), rồi đối chiếu với số của nhóm.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên từ Codex):
  > Với toàn bộ bản xuất, 214 trong 594 tài khoản từng mở video có ít nhất một sự kiện `video_ended`, tương đương 36,0%. Tôi dùng `video_ended` để nhận diện việc video chạy tới cuối và chưa lọc nhóm tài khoản.
- Số của chúng tôi: **42,5%** số cặp người × video đã mở được xem hết (4.930 cặp, người học hoạt động 07/10–30/11, đã lọc test). Tính theo người: **35,7%** người có mở video đã xem hết ít nhất 1 video (583 người).
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:
  1. **Đơn vị đo:** Codex tính theo **người** (ít nhất 1 video có `video_ended`, mẫu số 594 người), còn KPI chính của nhóm tính theo **cặp người × video** (42,5% trên 4.930 cặp) để đo độ sâu xem từng bài. Khi đưa về cùng đơn vị người, số của nhóm là **35,7%** (583 người), gần mức 36,0% nhưng chênh do các nguyên nhân bên dưới.
  2. **Luật "xem hết":** Codex dùng `video_ended`, bỏ qua trường hợp tua tới cuối hoặc mở từ giữa (toàn data có 87 cặp có `video_ended` nhưng phủ <80%, ngược lại 205 cặp phủ ≥80% nhưng thiếu `video_ended`). Luật độ phủ không trùng ≥80% của nhóm phản ánh đúng hơn việc video có thật sự được phát hay không và tránh lỗi cộng trùng vượt 100% (946 cặp).
  3. **Lọc tài khoản:** Codex chưa lọc `dev` và `(không ghi)` nên mẫu số là 594 thay vì 583.
  4. **Đánh giá:** số của nhóm đúng hơn cho quyết định sản phẩm vì đã làm sạch tài khoản thử, tách rõ đơn vị đo (cặp vs người) và đo phần video thực phát thay vì tin vào cờ `video_ended`.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI (dán nguyên từ Codex):
  > Có 299 trong 2.115 tài khoản gửi ít nhất một tin cho AI trong toàn bộ bản xuất, tương đương 14,1%. Mẫu số gồm cả tài khoản chưa có hoạt động. Số này tính cả tin tạo qua nút.
- Số của chúng tôi: **29,8%** (175/588 người học hoạt động có ≥1 tin tự viết). Nếu tính cả tin bấm nút thì 34,9% (205/588). Nếu chia cho tổng tài khoản lớp thì chỉ 8,6% (175/2.036).
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:
  1. **Mẫu số và khung thời gian:** Codex chia cho **toàn bộ 2.115 tài khoản** (gồm 1.362 tài khoản lớp chưa từng mở app và các tài khoản `dev`, `labcoach-k3`, `(không ghi)`), đồng thời gộp cả giai đoạn trước 07/10 (299 người). Điều này kéo tỷ lệ tụt xuống **14,1%**, thấp hơn hơn một nửa so với thực tế trên nhóm người thật sự có vào app (588 người hoạt động từ 07/10).
  2. **Tin bấm nút:** Codex gộp cả câu tự điền do bấm nút (`bam_nut`), trong khi nhóm tách riêng tin tự viết (29,8%) khỏi tổng có bấm nút (34,9%) để không nhầm thao tác bấm gợi ý với việc tự đặt câu hỏi.
  3. **File `06`:** Codex không đếm nhầm file `06` (lời AI hiện ra) là hành động người học — điểm này đúng.
  4. **Đánh giá:** số của nhóm (29,8% tự viết trên người hoạt động, kèm mức 34,9% nếu gồm bấm nút) đúng và công bằng hơn để đánh giá mức chấp nhận tính năng AI, đồng thời minh bạch mọi ngã rẽ về mẫu số và định nghĩa.

## Dashboard (Bước 5)

**Ảnh dashboard:** [dashboard/dashboard.png](dashboard/dashboard.png) · **Nguồn:** [dashboard/dashboard.html](dashboard/dashboard.html). Cả hai chỉ dùng các bảng đã tổng hợp trong [dashboard/bang_tong_hop/](dashboard/bang_tong_hop/), dựng bằng [analysis/dashboard.py](analysis/dashboard.py).

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Bài học đạt core action, tuần 23–29/11 (North Star) | **38** (tuần 09–15/11: 70; tuần 16–22/11: 51) | Số cặp người × ngày học có xem hết ≥1 video của bài **và** ≥1 lượt tự tạo ý về bài đó | Số đếm, không phải tỷ lệ. Người hoạt động trong tuần đi kèm: 402 → 203 → 245 | Outcome (đo gián tiếp) |
| Xem hết video | **42,5%** | Cặp người × video có ≥80% độ dài đã phát, đoạn trùng tính một lần | 4.930 cặp người × video đã mở, người học hoạt động 07/10–30/11 | Outcome (đo gián tiếp) |
| Activation, khoá AI20K | **32,9%** | Xem hết ≥1 video trong 7 ngày kể từ ngày đầu có dấu vết | 504 người AI20K hoạt động | Outcome (đo gián tiếp) |
| Quay lại học tuần 1, khoá AI20K | **25,1%** (tuần 2: 19,1%) | Có ≥1 ngày học thật trong ngày 7–13 sau ngày đầu | 431 người có ngày đầu ≤ 16/11 (tuần 2: 320 người) | Outcome (đo gián tiếp) |
| Dùng trợ giảng AI chủ động | **29,8%** | Có ≥1 tin tự viết. **Không tính** 526 tin bấm nút; nếu tính thì 34,9% | 588 người học hoạt động | Output |
| Canh chừng: AI từ chối câu hỏi | **9,9%** (độ trễ p90: 4,6 giây) | Tin tự viết bị AI từ chối (xem định nghĩa ở chỉ số #8) | 1.110 tin tự viết | Canh chừng |

### B. Theo tính năng
- **Video:**
  - 39% cặp người × video (khoá AI20K, 4.594 cặp đã mở) **không phát giây nào**.
  - Người đã phát tới mốc 10% thì phần lớn xem tới cuối: tỷ lệ còn đang xem đi từ 53,6% ở mốc 10% xuống 41,6% ở giây cuối.
  - Video càng dài thì càng ít người xem hết: hệ số tương quan giữa độ dài và tỷ lệ xem hết là −0,56, trên các video có ≥30 người mở.
  - Video đầu tiên của khoá (`d01-r1-v01`, 5,7 phút) có nhiều người mở nhất (476 người) nhưng chỉ **16%** xem hết.
- **Trợ giảng AI:**
  - Tin tự viết dồn ở **10% đầu video** (230 tin) và **10% cuối video** (201 tin).
  - Tin bấm nút dồn ở 10% cuối video (306 tin), là chỗ có câu hỏi kiểm tra.
  - Theo giờ, có hai đỉnh: **9–10h sáng** và **22–23h đêm**. Ngày học 1 có nhiều tin nhất (408 tin).
  - Có 75,5% số tin nối được với độ dài video, bằng cách bỏ phần `DayNN/` và đuôi `.txt` khỏi tên bản lời giảng. Từ điển data nói cột này không trùng với mã video, nhưng phần lớn thật ra nối được.
- **Sổ hiểu bài:**
  - Phễu từ 17/11: 314 người hoạt động → 113 người mở sổ (36%) → 25 người viết ≥1 ý (8%) → 16 người viết lại sau nhận xét (5%).
  - Ai đã viết thì phần lớn viết lại (16/25 người).
  - Lượng dùng nhảy vọt ngày 27/11 (45 người mở sổ), trùng ngày đông nhất của ngày học 14–15.
  - 96% nhận xét của Snoop đều có phần "cần sửa", nên **không tách được ý nào "đạt"** từ data.

### C. Phân nhóm người dùng (Chặng 4)

Chi tiết ở [4-segments.md](4-segments.md); phần C của dashboard vẽ từ `bang_tong_hop/C2_nhom_nguoi_dung.csv`.

- 588 người học hoạt động, chia theo số đếm hành vi (không dùng tỷ lệ xem hết để chia, tránh vòng lặp):
  - **Ghé qua** (≤1 ngày học thật): 359 người, 61,1%. Xem hết 7,6%.
  - **Học đều** (≥2 ngày, không đủ điều kiện chủ động): 158 người, 26,9%. Xem hết 55,3%.
  - **Học chủ động** (≥2 ngày và ≥5 tin tự viết, hoặc ≥2 lần trả lời bạn học AI, hoặc ≥1 ý trong sổ): 71 người, 12,1%. Xem hết 57,8%.
- Học đều và học chủ động xem hết gần bằng nhau; khác nhau ở chỗ có hỏi, có trả lời bạn học AI hay không.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Điểm rơi lớn nhất của video là trước khi bắt đầu xem.** 39% cặp người × video mở mà không phát giây nào. Trong số người đã xem qua mốc 10%, 78% xem tới giây cuối (41,6/53,6). Video mở đầu khoá `d01-r1-v01` có 476 người mở nhưng chỉ 16% xem hết | Người học mở video để xem thử hoặc lướt danh sách bài. Video đầu khoá dài 5,7 phút, mà video càng dài càng ít người xem hết (tương quan −0,56) | Chia nhỏ video mở đầu khoá; hiện độ dài và mục tiêu của bài trước khi phát. Kiểm tiếp: trong 39% kia, bao nhiêu cặp quay lại xem trong 24 giờ, để tách "mở nhầm hoặc xem thử" khỏi "bỏ hẳn" |
| 2 | **Người tự viết tin cho AI học sâu hơn và quay lại nhiều hơn (kiểm H1).** Khoá AI20K: tỷ lệ xem hết 56,2% so với 32,5%; quay lại học tuần 1 là 43,5% so với 16,4%. Chỉ báo sớm: người tự tạo ý trong 7 ngày đầu quay lại 41% (n=103), người không: 20% (n=328). Nhưng chỉ **29,8%** người hoạt động tự viết tin | Có thể là **tự chọn**: người chăm thì vừa hỏi vừa xem. Data mới cho thấy tương quan, chưa phải nhân quả | Thử A/B: trong 7 ngày đầu, bạn học AI hỏi ngược sớm hơn (ở 10% đầu video, nơi người học đang hỏi nhiều) cho một nửa người học mới, rồi so tỷ lệ quay lại tuần 1. Ở Chặng 3, xem các tin tự viết này **sâu** đến đâu |
| 3 | **North Star giảm từ 70 xuống 38 lượt/tuần vì ít người quay lại, không phải vì học kém đi.** Số người hoạt động trong tuần giảm 402 → 245, trong khi số lượt đạt core action trên mỗi người hoạt động gần như giữ nguyên (0,17 → 0,16). Quay lại tuần 1 là 25,1%, tuần 2 là 19,1% | Người học dùng app theo đợt bài (Chặng 1); giữa các đợt không có gì kéo họ quay lại. Sổ hiểu bài cũng chỉ bùng lên đúng ngày có đợt bài (27/11) | Nhắc **theo lịch ngày học** (trước ngày học N), không nhắc hằng ngày. Kiểm tiếp: tỷ lệ quay lại tuần 1 của những người nhận nhắc so với những người không nhận. Đây cũng là sự kiện còn thiếu: log không có lịch lớp và không ghi việc gửi nhắc |

**Giả thuyết ở Bước 1 được kiểm:**
- **H1: đúng về tương quan** (xem insight 2). Chưa đủ để nói là nhân quả, vì người học tự chọn hỏi hay không.
- **H2: chưa đủ chứng cứ.** Sau một lần bị từ chối, người học hỏi tiếp trong 10 phút với tỷ lệ 69,4% (n=134), gần bằng 67,7% sau câu trả lời bình thường (n=1.083). Tin tự viết **cuối cùng** của mỗi người bị từ chối 16,9%, cao hơn tỷ lệ nền 12,7% (261 người, cả kỳ), nên có thể bị từ chối làm một số người dừng hỏi, nhưng chênh nhỏ.
  - *Sửa sau Chặng 3:* bản đầu dùng cụm "ngoài bài giảng", ra 59,5% so với 68,8% và kết luận "nghiêng về đúng". Khi gắn nhãn, nhóm thấy 265/286 câu có cụm này là "Phần này ngoài bài giảng, mình **bổ sung**", tức AI vẫn trả lời. Định nghĩa từ chối đã sửa như chỉ số #8, và kết luận đổi theo.
  - Từ chối nhầm: trong mẫu 300 tin, 10/37 tin bị từ chối là nhu cầu học thật (xem `3-labeling/agreement.md`).
- **H3: sai ở dạng đơn giản.** Tỷ lệ xem hết theo thời điểm mở bài, khoá AI20K:
  - quanh ngày học (±1 ngày): 47,5% (n=2.627);
  - muộn 2–6 ngày: 38,0% (n=938);
  - muộn ≥7 ngày: 46,7% (n=885);
  - sớm ≥2 ngày: 32,6% (n=144).

  Không có xu hướng tăng hay giảm đều theo độ muộn. Người học bù rất muộn vẫn xem hết gần bằng người học đúng ngày, nên giả thuyết "học bù thì xem lướt" không đứng được.
