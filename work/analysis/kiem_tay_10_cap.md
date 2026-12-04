# Kiểm tay 10 cặp người × video (Chặng 2, Bước 4)

Chọn ngẫu nhiên 10 cặp người × video trong khoá AI20K (hạt giống 20, `numpy.random.default_rng(20)`).
**Cách làm:** đọc các dòng dấu vết của từng cặp, tự kết luận **xem hết hay không** (điền cột `Kết luận tay`), rồi mới mở phần **Kết quả của luật** ở cuối file để so.

## Cặp 1: `HV365409` × `d13-r1-v04` (độ dài 189 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-25 08:09:31 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-25 08:11:56 | video_segments_flushed |  | 0-134.2 | pause | 2 | 0 | 1 |  |  |
| 2026-11-25 08:13:31 | video_segments_flushed |  |  | pause | 1 | 0 | 1 |  |  |
| 2026-11-25 08:17:39 | video_segments_flushed |  | 134.2-145.2 | pause | 1 | 0 | 1 |  |  |
| 2026-11-25 08:18:30 | video_segments_flushed |  | 145.2-189.4 | ended | 0 | 0 | 1 |  |  |
| 2026-11-25 08:18:30 | video_ended |  |  |  |  |  |  |  |  |

**Kết luận tay:** **xem hết**, vì mở từ 0s và phát liên tục tới cuối (`0–134,2`, `134,2–145,2`, `145,2–189,4` trên độ dài 189s), chỉ dừng nhẹ vài lần, không tua và không chuyển tab, kết thúc bằng `video_ended`.

## Cặp 2: `HV3FB9E8` × `d03-r2-v01` (độ dài 229 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-11 12:30:50 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-11 12:31:06 | video_segments_flushed |  | 0-3.3 | pause | 1 | 0 | 1 |  |  |
| 2026-11-11 12:31:20 | video_segments_flushed |  |  | pause | 1 | 0 | 1 |  |  |
| 2026-11-11 12:31:31 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-11 12:38:43 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-11 12:38:49 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-11 12:38:58 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-15 16:01:57 | video_opened | 0 |  |  |  |  |  |  |  |

**Kết luận tay:** **không xem hết**, vì chỉ phát đúng 3,3 giây đầu (`0–3,3` trên 229s, khoảng 1%) rồi dừng và chuyển tab (`hidden`) liên tục; 4 ngày sau mở lại nhưng không phát thêm giây nào.

## Cặp 3: `HV375E8A` × `d03-r2-v01` (độ dài 229 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-10 14:57:00 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-10 14:57:25 | video_segments_flushed |  | 0-19.3 | pause | 1 | 0 | 1 |  |  |
| 2026-11-10 14:57:31 | video_seeked |  |  |  |  |  |  | 19.3 → 28.4 | 0 |
| 2026-11-10 14:57:33 | video_segments_flushed |  |  | pause | 2 | 0 | 1 |  |  |
| 2026-11-10 14:57:35 | video_seeked |  |  |  |  |  |  | 28.4 → 34.8 | 0 |
| 2026-11-10 14:57:36 | video_seeked |  |  |  |  |  |  | 34.8 → 37.8 | 0 |
| 2026-11-10 14:57:36 | video_seeked |  |  |  |  |  |  | 37.8 → 41.6 | 0 |
| 2026-11-10 14:57:42 | video_seeked |  |  |  |  |  |  | 41.6 → 37.8 | 0 |
| 2026-11-10 14:57:44 | video_seeked |  |  |  |  |  |  | 37.8 → 41.6 | 0 |
| 2026-11-10 14:57:47 | video_seeked |  |  |  |  |  |  | 41.6 → 45.3 | 0 |
| 2026-11-10 14:57:49 | video_seeked |  |  |  |  |  |  | 45.3 → 55.1 | 0 |
| 2026-11-10 14:58:35 | video_seeked |  |  |  |  |  |  | 125.4 → 111.5 | 0 |
| 2026-11-10 14:58:40 | video_seeked |  |  |  |  |  |  | 152.3 → 136.4 | 0 |
| 2026-11-10 14:58:43 | video_seeked |  |  |  |  |  |  | 166.1 → 152.3 | 0 |
| 2026-11-10 14:58:51 | video_seeked |  |  |  |  |  |  | 188.6 → 179.9 | 0 |
| 2026-11-10 14:58:54 | video_seeked |  |  |  |  |  |  | 188.6 → 179.9 | 0 |
| 2026-11-10 14:58:55 | video_seeked |  |  |  |  |  |  | 188.6 → 179.9 | 0 |
| 2026-11-10 14:58:56 | video_seeked |  |  |  |  |  |  | 188.6 → 179.9 | 0 |
| 2026-11-10 14:58:58 | video_seeked |  |  |  |  |  |  | 196.9 → 188.6 | 0 |
| 2026-11-10 14:59:03 | video_segments_flushed |  | 55.1-125.4;111.5-152.3;136.4-166.1;152.3-188.6;179.9-188.6;179.9-188.6;179.9-188.6;179.9-196.9 | pause | 1 | 0 | 1 |  |  |
| 2026-11-10 14:59:39 | video_segments_flushed |  | 188.6-222.3 | pause | 1 | 0 | 1 |  |  |
| 2026-11-10 15:01:08 | video_segments_flushed |  | 222.3-229.2 | ended | 0 | 0 | 1 |  |  |
| 2026-11-10 15:01:08 | video_ended |  |  |  |  |  |  |  |  |

**Kết luận tay:** **xem hết**, vì phát đoạn `0–19,3` rồi tua qua khoảng `19,3–55,1` (bỏ ~35,8 giây ở đầu, tương đương 15,6%), sau đó xem trọn từ `55,1` tới `229,2` (`video_ended`) và còn tua lùi nhiều lần trong khoảng `111,5–196,9`. Tổng phủ không trùng đạt ~84% (≥80%); nếu cộng thẳng có trùng sẽ bị vống lên 122%.

## Cặp 4: `HV218F0E` × `d01-r1-v01` (độ dài 344 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-09 09:10:45 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-09 09:12:04 | video_segments_flushed |  | 0-65.5 | unmount | 0 | 0 | 1 |  |  |

**Kết luận tay:** **không xem hết**, vì chỉ xem 65,5 giây đầu (`0–65,5` trên 344s, khoảng 19%) rồi đóng (`unmount`).

## Cặp 5: `HVDEC27B` × `d11-r1-v01` (độ dài 245 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 16:25:37 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-27 16:25:45 | video_seeked |  |  |  |  |  |  | 0 → 168.4 | 0 |
| 2026-11-27 16:25:47 | video_seeked |  |  |  |  |  |  | 168.4 → 117.2 | 0 |
| 2026-11-27 16:25:48 | video_seeked |  |  |  |  |  |  | 117.2 → 72.4 | 0 |
| 2026-11-27 16:26:03 | video_segments_flushed |  | 72.4-86.4 | unmount | 0 | 0 | 1 |  |  |
| 2026-11-27 16:49:48 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-27 16:50:08 | video_seeked |  |  |  |  |  |  | 0 → 66.4 | 0 |
| 2026-11-27 16:50:19 | video_segments_flushed |  | 66.4-76.8 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-27 16:50:32 | video_segments_flushed |  | 76.8-81.6 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-27 17:13:21 | video_seeked |  |  |  |  |  |  | 94.6 → 127.4 | 0 |
| 2026-11-27 17:13:28 | video_seeked |  |  |  |  |  |  | 127.4 → 188.6 | 0 |
| 2026-11-27 17:13:33 | video_segments_flushed |  | 81.6-94.6 | pause | 2 | 0 | 1 |  |  |
| 2026-11-27 17:14:01 | video_segments_flushed |  | 188.6-207.4 | pause | 1 | 0 | 1 |  |  |
| 2026-11-27 17:14:52 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-27 17:18:48 | video_segments_flushed |  | 207.4-221.3 | hidden | 0 | 0 | 1 |  |  |
| 2026-11-27 17:18:48 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |

**Kết luận tay:** **không xem hết**, vì mở 2 lần nhưng tua nhảy cóc qua nhiều khúc lớn (bỏ trống `0–66,4`, `94,6–188,6` và `221,3–245`), các đoạn thực sự phát ghép lại chỉ khoảng 61 giây trên 245s (~25%), không có `video_ended`.

## Cặp 6: `HV59EAB4` × `d04-r3-v03` (độ dài 163 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 09:25:36 | video_opened | 0 |  |  |  |  |  |  |  |

**Kết luận tay:** **không xem hết**, vì chỉ có 1 dòng `video_opened`, không có dòng phát đoạn video nào (0%).

## Cặp 7: `HV739156` × `d02-r2-v03` (độ dài 174 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 22:48:10 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-16 22:48:30 | video_segments_flushed |  | 0-8.5 | hidden | 1 | 1 | 1 |  |  |
| 2026-11-16 22:48:51 | video_segments_flushed |  | 8.5-19 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-16 22:49:00 | video_segments_flushed |  | 19-27.2 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-16 22:49:12 | video_segments_flushed |  | 27.2-37.1 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-16 22:49:19 | video_segments_flushed |  | 37.1-41.4 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-16 22:49:27 | video_segments_flushed |  | 41.4-52.4 | hidden | 1 | 1 | 1 |  |  |
| 2026-11-16 22:51:00 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:19:30 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-17 15:20:27 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:20:39 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:23:42 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:25:47 | video_segments_flushed |  | 0-41.4 | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:25:50 | video_seeked |  |  |  |  |  |  | 41.4 → 0 | 0 |
| 2026-11-17 15:27:06 | video_segments_flushed |  | 0-63.8 | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:33:11 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:37:08 | video_seeked |  |  |  |  |  |  | 63.8 → 27.2 | 0 |
| 2026-11-17 15:37:15 | video_segments_flushed |  | 27.2-32.3 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:37:22 | video_segments_flushed |  | 32.3-37.1 | hidden | 1 | 1 | 1 |  |  |
| 2026-11-17 15:37:40 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:37:42 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:37:46 | video_seeked |  |  |  |  |  |  | 41.4 → 0 | 0 |
| 2026-11-17 15:37:47 | video_segments_flushed |  | 37.1-41.4 | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:38:22 | video_segments_flushed |  | 0-19 | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:38:47 | video_segments_flushed |  | 19-37.1 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:39:29 | video_segments_flushed |  | 37.1-41.4 | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:41:09 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:43:19 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:45:18 | video_seeked |  |  |  |  |  |  | 52.4 → 8.5 | 0 |
| 2026-11-17 15:46:00 | video_segments_flushed |  | 41.4-52.4;8.5-63.8 | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:47:31 | video_segments_flushed |  | 63.8-131.6 | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:48:20 | video_segments_flushed |  | 131.6-174.2 | ended | 0 | 0 | 1 |  |  |
| 2026-11-17 15:48:20 | video_ended |  |  |  |  |  |  |  |  |
| 2026-11-17 15:48:36 | video_opened | 166 |  |  |  |  |  |  |  |
| 2026-11-17 15:48:40 | video_segments_flushed |  |  | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 15:50:01 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:52:26 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:52:42 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:53:03 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:53:33 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:54:44 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:54:48 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 15:58:15 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:00:01 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:02:29 | video_segments_flushed |  |  | pause | 1 | 0 | 1 |  |  |
| 2026-11-17 16:03:02 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:05:25 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:06:38 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:12:47 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:15:37 | video_segments_flushed |  |  | hidden | 0 | 1 | 1 |  |  |
| 2026-11-17 16:16:02 | video_segments_flushed |  | 166-174.2 | ended | 0 | 0 | 1 |  |  |
| 2026-11-17 16:16:02 | video_ended |  |  |  |  |  |  |  |  |

**Kết luận tay:** **xem hết**, vì học qua 2 ngày (16/11 và 17/11), tua lùi xem lại nhiều lần đoạn `0–63,8` rồi phát liền mạch từ `63,8` tới `174,2` (`video_ended`), sau đó mở lại ở giây 166 xem nốt cuối. Phủ trọn 100% video (cộng thẳng có trùng vống lên 229%).

## Cặp 8: `HV365409` × `d07-r2-v05` (độ dài 224 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-14 07:07:37 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-14 07:10:28 | video_segments_flushed |  | 0-142.9 | pause | 2 | 0 | 1 |  |  |
| 2026-11-14 07:11:03 | video_segments_flushed |  | 142.9-160.5 | pause | 1 | 0 | 1 |  |  |
| 2026-11-14 07:12:41 | video_segments_flushed |  | 160.5-223.9 | ended | 0 | 0 | 1 |  |  |
| 2026-11-14 07:12:41 | video_ended |  |  |  |  |  |  |  |  |

**Kết luận tay:** **xem hết**, vì mở từ 0s và phát trọn ba đoạn nối tiếp (`0–142,9`, `142,9–160,5`, `160,5–223,9` trên 224s), không tua và không chuyển tab, kết thúc bằng `video_ended` (100%).

## Cặp 9: `HVDE6A26` × `d08-r1-v04` (độ dài 170 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 07:00:53 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-16 07:03:11 | video_segments_flushed |  | 0-111.4 | pause | 2 | 0 | 1 |  |  |
| 2026-11-16 07:04:10 | video_segments_flushed |  | 111.4-170.5 | ended | 0 | 0 | 1 |  |  |
| 2026-11-16 07:04:10 | video_ended |  |  |  |  |  |  |  |  |

**Kết luận tay:** **xem hết**, vì mở từ 0s và phát trọn hai đoạn nối tiếp (`0–111,4`, `111,4–170,5` trên 170s), không tua và không chuyển tab, kết thúc bằng `video_ended` (100%).

## Cặp 10: `HV66CBDC` × `d06-r1-v02` (độ dài 230 giây)

| Thời điểm | Sự kiện | Mở từ giây | Các đoạn đã xem | Lý do ghi | Dừng | Chuyển tab | Tốc độ | Tua từ → đến | Tua qua câu hỏi |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-20 22:55:17 | video_opened | 0 |  |  |  |  |  |  |  |
| 2026-11-20 22:56:50 | video_seeked |  |  |  |  |  |  | 106.8 → 99.7 | 0 |
| 2026-11-20 22:58:00 | video_segments_flushed |  | 0-106.8;99.7-181.8 | pause | 1 | 0 | 1 |  |  |
| 2026-11-20 22:58:57 | video_segments_flushed |  | 181.8-230.2 | ended | 0 | 0 | 1 |  |  |
| 2026-11-20 22:58:57 | video_ended |  |  |  |  |  |  |  |  |

**Kết luận tay:** **xem hết**, vì phát `0–106,8`, tua lùi nhẹ 7 giây về `99,7` rồi phát liền mạch tới `230,2` (`video_ended`). Phủ 100% không trùng (cộng thẳng có trùng là 103%).

---

## Kết quả của luật (chỉ mở sau khi đã kết luận tay)

Luật: cộng các đoạn trong `cac_doan_da_xem`, đoạn trùng chỉ tính một lần, chia cho `do_dai_giay`; ≥ 80% là xem hết.

| Cặp | Phần video đã phát (không trùng) | Cộng thẳng (có trùng) | Có `video_ended` | Luật kết luận |
|---|---|---|---|---|
| 1 | 100% | 100% | có | xem hết |
| 2 | 1% | 1% | không | không |
| 3 | 84% | 122% | có | xem hết |
| 4 | 19% | 19% | không | không |
| 5 | 25% | 31% | không | không |
| 6 | 0% | 0% | không | không |
| 7 | 100% | 229% | có | xem hết |
| 8 | 100% | 100% | có | xem hết |
| 9 | 100% | 100% | có | xem hết |
| 10 | 100% | 103% | có | xem hết |
