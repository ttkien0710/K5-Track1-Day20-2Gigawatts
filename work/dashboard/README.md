# dashboard/

- `dashboard.png` (hoặc `dashboard.pdf`): ảnh chụp toàn bộ dashboard, **bắt buộc**.
- Nguồn, chọn một: link Google Sheets hoặc Looker Studio (để quyền xem) ghi trong `2-metrics-dashboard.md`; hoặc file `.xlsx`; hoặc file `.html`.
- File nguồn **chỉ chứa bảng đã tổng hợp**, không dán data gốc hay chữ người học vào.

## Bài của nhóm

- Nguồn: `dashboard.html`. Các bảng đã tổng hợp nằm trong `bang_tong_hop/`.
- Dựng lại, chạy từ gốc repo:
  ```
  python -I work/analysis/chang2.py data        # tính số, ghi bang_tong_hop/ và analysis/chang2_so_lieu.json
  python -I work/analysis/chang3.py data        # phân bố nhãn Chặng 3, ghi analysis/chang3_so_lieu.json
  python -I work/analysis/chang4.py data        # phân nhóm Chặng 4, ghi analysis/chang4_so_lieu.json (phần C)
  python -I work/analysis/dashboard.py          # ghi dashboard.html
  bash work/analysis/chup_dashboard.sh          # chụp dashboard.png bằng Edge headless
  ```
