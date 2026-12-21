# TODO LIST
> **Nguyên tắc làm việc:**
> - Viết TODO, Define, Design trước
> - Thử nghiệm nhanh trên Notebook, sau đó viết source vào trong `src/`
  > - Dùng google để tra cứu tài liệu, scholar để tìm những paper liên quan, cách sử dụng hàm, và có ghi nhận minh bạch công cụ hỗ trợ tại `AI_USAGE.md`

---

- [x] Tạo repo
- [x] Cài môi trường
- [x] Viết `docs/DEFINE.md`
- [x] Viết `docs/DESIGN.md`
- [x] Tạo `AI_USAGE.md`
- [x] Tạo base folder structure 
- [x] Tích hợp Mlflow để tracking
- [x] dataset, split train, test_ID, val, test_OOD
- [x] xử lí missing values delete null labels, body and subject fill `unknown`
- [x] kiểm tra dùng `np.log1p()` + `RobustScaler()`
- [x] viết hàm `run_experiment` tích hợp `3-Fold Stratified CV`, `Log Loss`, vẽ `Confusion Matrix` + `PR Curve` trích xuất mẫu lỗi (`Error Analysis`)
- [x] Hoàn thiện Stage 1 (`BaselineFeatureTransformer` — 8,007 features) trên `final_EDA_and_Experiments.ipynb`
- [x] khử trùng nội bộ & trùng chéo với `CEAS-08`
- [x] Chia tập Stratified `80% Train_ID / 20% Test_ID` + giữ nguyên `Test_OOD (CEAS-08)` 
- [x] Xây dựng hàm thực nghiệm `run_experiment` tích hợp `3-Fold Stratified CV`, `Confusion Matrix`, `PR Curve` & `Error Analysis`
- [x] Hoàn thiện Stage 1 (`BaselineFeatureTransformer` — 8,007 features) & phân tích ca lỗi trên `Test-OOD`
- [x] Áp dụng *Fightin' Words* (Monroe et al., 2008), vẽ `Validation Curves`, chạy 4 mô hình lẻ ở Stage 2
- [x] Xuất bảng tổng kết `final_comparison_summary.csv`, Dashboard 4 biểu đồ và đóng gói `predict_email`
- [ ] Cập nhật `README.md` và biên dịch báo cáo PDF trên Overleaf (`report/main.tex`)
- [ ] *(Kế hoạch mở rộng)* Tách mã nguồn từ Notebook sang các module độc lập trong `src/` kèm `pytest` và các `Ensemble Methods`, tf-idf kèm stop_word từ Fightin'Words khoong gip hieu duoc body, subject dang noi ve cai gi, 
- [ ] **[WIP - Update ToDo]:**
