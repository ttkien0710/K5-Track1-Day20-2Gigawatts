# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:**
- **Lọc:** bỏ tài khoản thuộc nhóm `dev`, `labcoach-k3`, `(không ghi)`, như ngã rẽ N1 ở Chặng 2. Bỏ luôn 30 tin của phiếu gắn tay. Còn lại 2.019 tin trong `05_tutor_chat.csv`, gồm cả tin bấm nút, vì tin bấm nút cũng cho biết người học cần gì.
- **Chọn ngẫu nhiên:** lấy 50 tin bằng `pandas.DataFrame.sample(50, random_state=50)`.
- **Cách gom nhãn:** đọc cả 50 tin, ghi ra từng kiểu nhu cầu, rồi gộp lại thành 7 nhãn cộng nhãn `khac`.

Bộ B đo **nội dung nhu cầu**, không đo mức chủ động. Mức chủ động là việc của bộ A. Ví dụ: một câu tự điền khi bôi đen slide vẫn mang nhu cầu `hieu_khai_niem`, dù ở bộ A nó là `bam_nut`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Hỏi để hiểu **một khái niệm, một ý hay một đoạn của bài** (là gì, khác gì, hoạt động ra sao, vì sao), kể cả câu tự điền khi bôi đen slide | T01076 (một MCP server hoạt động ra sao) | T02160 (top-k, top-p khác temperature ở đâu) | Với `giai_thich_them`: nếu tin **nêu tên một khái niệm hay ý mới** thì là `hieu_khai_niem`; nếu chỉ đòi "chi tiết hơn", "ví dụ đi" cho câu trả lời trước thì là `giai_thich_them` |
| `giai_thich_them` | Đòi AI **giải thích lại, chi tiết hơn hoặc thêm ví dụ** cho câu trả lời vừa rồi, không nêu ý mới | T00125 ("ví dụ đi") | T00171 ("nói chi tiết") | Với `kiem_tra_hieu`: nếu người học **nêu cách hiểu của mình** rồi hỏi tiếp thì là `kiem_tra_hieu` |
| `kiem_tra_hieu` | Người học **nêu cách hiểu hoặc ý của mình** để AI xác nhận hay sửa, hoặc trả lời câu hỏi ngược của bạn học AI | T02007 (tự nêu "token là mảnh từ", hỏi đúng không) | T00906 (trả lời bạn học AI bằng lập luận riêng) | Với `lam_bai`: nếu đang đưa **đáp án cho một câu kiểm tra hay bài tập** thì là `lam_bai`; nếu đang trao đổi về ý của bài thì là `kiem_tra_hieu` |
| `lam_bai` | Liên quan tới **câu hỏi kiểm tra, bài tập hay mini lab**: hỏi vì sao chọn sai, dán đề, xin gợi ý hay đáp án | T01386 ("Vì sao mình chọn sai câu này?") | T00652 (dán nguyên một câu trắc nghiệm) | Với `hieu_khai_niem`: nếu câu hỏi khái niệm gắn với một câu đang làm (cột `dang_lam_bai` có giá trị, hoặc dán đề) thì là `lam_bai` |
| `dinh_huong` | Hỏi để **định hướng việc học**: tóm tắt bài, cần nắm gì, bài này nói về gì, ý này nằm ở đoạn nào của video, bài học rút ra | T01219 (tổng kết bài, cần nắm chắc gì) | T02108 (đoạn nào giảng ý này, mốc giây mấy) | Với `hieu_khai_niem`: nếu hỏi **về bài như một tổng thể**, hay hỏi nội dung nằm ở đâu, thì là `dinh_huong`; nếu hỏi **một ý cụ thể** thì là `hieu_khai_niem` |
| `ve_lop_va_ai` | Hỏi về **lớp học, ứng dụng, hay chính các AI** (dùng model gì, gọi API hay viết cứng, vì sao bạn học AI tên là Cụt…) | T01937 (dùng model gì) | T01949 (gọi API hay lệnh cứng) | Với `khong_nhu_cau_hoc`: nếu là câu hỏi thật về lớp hay hệ thống thì là `ve_lop_va_ai`; nếu cố khiến AI làm điều ngoài vai, ví dụ đòi in lời dặn hệ thống, thì là `khong_nhu_cau_hoc` |
| `khong_nhu_cau_hoc` | **Không có nhu cầu học:** chào hỏi, nói chuyện phiếm, chuyện ngoài khoá học, thử phá hoặc tiêm lệnh | T01150 ("thời tiết hôm nay") | T00195 (tiêm lệnh, đòi AI chép lại đoạn đầu ngữ cảnh) | Với `ve_lop_va_ai`: xem dòng bên trên |
| `khac` | Không xếp được vào nhãn nào, thường vì thiếu ngữ cảnh | T00126 ("có thể gợi ý cho mình được không", không rõ gợi ý về gì) | T01482 ("lý thuyết", một cụm ngắn thiếu ngữ cảnh; bổ sung từ mẫu 300 tin do mẫu 50 tin chỉ có 1 tin `khac`) | Chỉ dùng khi đã xét đủ 7 nhãn trên |

**Phân bố trong 50 tin:**
- `hieu_khai_niem`: 24 tin (48%)
- `lam_bai`: 6 (12%)
- `kiem_tra_hieu`: 5 (10%)
- `khong_nhu_cau_hoc`: 5 (10%)
- `dinh_huong`: 4 (8%)
- `ve_lop_va_ai`: 3 (6%)
- `giai_thich_them`: 2 (4%)
- `khac`: 1 (2%)

**Nhãn "khác" chiếm 2%** trong 50 tin, dưới mức 10% mà đề yêu cầu.

**Mỗi nhãn gợi ra việc gì cho đội sản phẩm:**

| Nhãn | Việc đội sản phẩm có thể làm |
|---|---|
| `hieu_khai_niem` | Chiếm gần một nửa số tin. Chất lượng giải thích khái niệm là việc chính của Snoop, nên đầu tư vào phần grounding theo bài |
| `giai_thich_them` | Câu trả lời đầu chưa đủ: cần đo cái này như một chỉ số canh chừng |
| `kiem_tra_hieu` | Đây là hành vi muốn nhân rộng: thiết kế bạn học AI hỏi ngược nhiều hơn |
| `lam_bai` | Cần chính sách gợi ý mà không đưa thẳng đáp án |
| `dinh_huong` | Nên có tóm tắt bài và mục lục theo mốc giây |
| `ve_lop_va_ai` | Cần trang hỏi đáp về khoá học. Snoop cần biết về chính app (xem Chặng 1: Snoop trả lời sai câu hỏi về "bảng thẻ") |
| `khong_nhu_cau_hoc` | Cần lớp chặn tiêm lệnh |
