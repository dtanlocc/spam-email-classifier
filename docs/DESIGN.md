# DESGIN.md

## 1. System architecture

```text
[7 Bộ Dữ Liệu CSV Gốc]
  ├──► 6 Bộ Nền Tảng (Assassin, Enron, Ling, TREC-05/06/07)
  │      └──► Lọc lỗi NaN, xóa trùng nội bộ & xóa giao với CEAS-08
  │             └──► Chia Stratified 70 / 10 / 20:
  │                    ├──► Train_ID (70%): Huấn luyện & Fit bộ biến đổi đặc trưng
  │                    ├──► Val_ID   (10%): Thử tổ hợp Feature, Tuning & Chốt ngưỡng
  │                    └──► Test_ID  (20%): Đánh giá chuẩn cùng phân phối (Khóa cứng)
  │
  └──► 1 Bộ Kiểm Thử Chéo (CEAS-08) ──► Lọc trùng nội bộ ──► Test_OOD (Khóa cứng)
         │
         ▼
[SpamFeatureTransformer] (Fit duy nhất trên Train_ID -> Transform sang Val, Test_ID, Test_OOD)
  ├──► Luồng 1 (12 đặc trưng số học): Thống kê hình thức thô + 3 đặc trưng từ các Paper nghiên cứu
  └──► Luồng 2 (8,000 đặc trưng văn bản): Word Freq (1,500) + Subject TF-IDF (1,500) + Body TF-IDF (5,000)
         │
         ▼
[Giai đoạn 1: Baseline Chuẩn] ──► [Giai đoạn 2: Nâng cấp (Additional Considerations)]
  - Mô hình cơ sở (NB, LR, SVM)     1. Feature Engineering (Thử nghiệm 3 tổ hợp feature)
  - Chấm điểm trên Test_ID & CEAS-08 2. Hyperparameter Tuning (RandomizedSearchCV trên Val_ID)
                                     3. Ensemble Methods (Random Forest, LightGBM, Soft Voting & Stacking)
```

## 2. Modules

|Module | File	Main Role	Input | Output |
| --- | --- | --- |
| configs/config.yaml |	Stores file paths, random_state=42, and model settings. |	YAML config file |
| notebooks/01_eda.ipynb| Data mining & EDA: checks class balance, word/char patterns, vocabulary shift, and plots charts |	Raw CSVs → Insights & EDA plots |
|src/data_loader.py |	Cleans nulls/duplicates, extracts (subject, body, sender, recipient, label), and splits 80/20 |	Raw CSVs → Train/Test DataFrames |
| src/features.py | Transform data: cleans HTML/stopwords, normalizes <URL>/<NUM>, and extracts TF-IDF + char/text stats (fit on Train only) |	Text DataFrames → Sparse Matrix (csr) |
| src/models.py | Trains & tunes Baselines (NB, LR), SVM, Random Forest, LightGBM, and Voting Ensemble| (X_train, y_train) → best_model |
| src/evaluate.py | Computes Accuracy, Precision, Recall, F1, PR-AUC; runs Dataset Shift test, Error Analysis, and plots Confusion Matrix / PR curves |	Models + Test data → results_log.csv & Figures| 
| src/predict.py | CLI tool to classify new, unseen emails |	Raw email text → Label & Spam score |
	
## 3. Folder structure
```
spam-email-classifier/
├── configs/config.yaml          # parameters & paths
├── docs/{DEFINE.md, DESIGN.md}  # docs
├── Data/{raw/, processed/}      # Raw datasets & split train/test sets (gitignored)
├── notebooks/                   # EDA & sandbox experiments
├── src/                         # source code (data_loader, features, models, evaluate, predict)
├── tests/                       # Automated pytest unit & leakage tests
├── models/                      # 
├── mlruns/                      # Local MLflow tracking logs & artifacts
├── experiments/results_log.csv  # Experiment metrics tracking log
├── AI_USAGE.md                  # Transparency log for AI assistance
├── TODO.md                      # Task roadmap
└── README.md                    # Setup guide & summary report
```
## 4. Data flow
- EDA
- clean & split
- feature engineering, transform data
- training & tuning
- Track, Evaluate & Deploy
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
- [update 1]: Added hybrid tracking using local MLflow ( `mlruns/` ) for experiment tuning and static
- [update 2]: Final choose dataset, use `CEAS-08` test final