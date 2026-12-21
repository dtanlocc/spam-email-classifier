# DESGIN.md

## 1. System architecture

```text
[5 Bộ Dữ Liệu CSV Gốc (2005–2008)]
  ├──► 4 Bộ Nền Tảng (Assassin, TREC-05, TREC-06, TREC-07)
  │      └──► Xóa dòng mất label, điền "unknown", khử trùng nội bộ & trùng chéo với CEAS-08
  │             └──► Chia Stratified 80 / 20 (theo source + label):
  │                    ├──► Train_ID (80%): EDA, Fit Pipeline, 3-Fold CV & Tìm ngưỡng OOF
  │                    └──► Test_ID  (20%): Đánh giá chuẩn cùng phân phối (Khóa cứng)
  │
  └──► 1 Bộ Ngoài Miền (CEAS-08) ──► Làm sạch & khử trùng ──► Test_OOD (Khóa cứng)
         │
         ▼
[Stage 1: Baseline (8,007 features)]         [Stage 2: Improved Pipeline (5,010 features)]
  ├──► 7 đặc trưng số học cơ bản               ├──► Fightin' Words (Monroe et al., 2008, α₀=500):
  ├──► 8,000 đặc trưng văn bản (BoW+TFIDF)     │      • Tự động trích xuất Top 25 từ khóa Spam
  └──► Linear SVM (C=1.0, Threshold=0.50)      │      • Tự động lọc từ trung tính (|ζ| < 1.96)
                                               ├──► 10 đặc trưng số học độc lập (thêm mật độ URL, TTR)
                                               ├──► 5,000 đặc trưng văn bản (Word + Char_wb + Chi2)
                                               └──► Validation Curves -> LR, SVM, RF, AdaBoost & Stacking
```

## 2. Modules

## 3. Folder structure
```text
spam-email-classifier/
├── configs/config.yaml                         # Cấu hình đường dẫn & tham số
├── docs/{DEFINE.md, DESIGN.md}                 # Tài liệu định nghĩa & thiết kế
├── data/{raw/, processed/}                     # Dữ liệu CSV gốc & file sạch .parquet
├── notebooks/final_EDA_and_Experiments.ipynb   # Notebook chính chạy toàn bộ quy trình
├── models/spam_models_bundle.joblib            # Gói 6 mô hình đã huấn luyện + hàm predict_email
├── experiments/
│   ├── final_comparison_summary.csv            # Bảng tổng kết toàn bộ chỉ số Stage 1 & Stage 2
│   └── figures/                                # Toàn bộ biểu đồ EDA, Validation & Dashboard (300 DPI)
├── report/                                     #  báo cáo PDF
├── AI_USAGE.md                                 # Nhật ký minh bạch sử dụng AI
├── TODO.md                                     # Lộ trình công việc
└── README.md                                   # Báo cáo tổng kết & hướng dẫn chạy
```
## 4. Data flow
- EDA
- clean & split
- feature engineering, transform data
- training & tuning
- Track, Evaluate & Predict
## 5. Interfaces/ APIs
## 6. Milestones
- Setup
- EDA & Data:
- Transform & Tests
- Model & Tune
- Evaluation & Deployment
## 7. Technical risk

## 8. Design Changelog
- [Init] setup
- [update 1]: Added hybrid tracking using local MLflow ( `mlruns/` ) for experiment tuning and static (bỏ)
- [update 2]: Final choose dataset, use `CEAS-08` test OOD
- [Update 3]: Chuyển sang chia `80% Train_ID / 20% Test_ID` kết hợp `3-Fold Stratified CV` khép kín trong `Pipeline` để chống rò rỉ dữ liệu; loại bỏ `non_ascii_ratio` để đảm bảo công bằng ngôn ngữ.
- [Update 4]: Nâng cấp Stage 2 bằng *Bayesian Shrinkage Fightin' Words* (Monroe et al., 2008), vẽ `Validation Curves` tối ưu tham số, so sánh 4 mô hình lẻ và đóng gói hàm `predict_email`.