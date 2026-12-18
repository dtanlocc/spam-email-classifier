<!--# DEFINE.md-->

## 1. Project name
CLASSIFYING SPAM EMAILS

## 2. Problem
- Build a binary classifier to detect whether an email is **"spam"** (unsolicited bulk or phishing emails) or **"not spam"** (legitimate emails).
- Evaluate how well a model trained on historical data (2005–2008) generalizes to modern emails (2015–2026) under **Dataset Shift**.

## 3. Target users
- **Everyday email users:** Need an automated filter to keep spam out of their inbox.
- **System administrators:** Need a baseline model to block unwanted and malicious emails.

## 4. Input / Output
### - Input:
- Email text (`subject`, `body`) and metadata (`sender`, `receiver`, `urls`, character frequencies).
### - Output:
- **Predicted label:** `1` (Spam) or `0` (Not Spam).
- **Score:** Spam probability P(spam) in [0, 1].

## 5. Data Source
- **Core Dataset (2005–2008):** [Seven Phishing Email Datasets (Figshare)](https://figshare.com) — using the 5 complete 7-column subsets (`TREC-05/06/07`, `CEAS-08`, `SpamAssassin`, ~171,000 emails).
- **Modern Test Dataset (2015–2026):** [Nazario Phishing Corpus](https://monkey.org) (`phishing-2015` to `phishing-2025` raw `.mbox` files) paired with legitimate hold-out emails.

## 6. Core features
- **Preprocessing:** Deduplicate emails, extract raw character/URL counts, then remove HTML tags, punctuation, and stop words.
- **Vectorization:** Convert text and sender/receiver domains into numerical features using **TF-IDF**.
- **Modeling & Ensemble:** Train, tune, and compare **Naive Bayes**, **Logistic Regression**, **Linear SVM**, and **Ensemble methods** (Random Forest / Boosting / Soft Voting).
- **Shift Evaluation:** Test the trained model on the 2015–2026 dataset to measure real-world accuracy and dataset shift.

## 7. Technology constraints
- **Language & Environment:** Python 3.11 (`uv`)
- **Libraries:** `pandas`, `numpy`, `scikit-learn`, `scipy`, `beautifulsoup4`
- **No Data Leakage:** Split train/test sets before fitting TF-IDF vectorizers or scalers.

## 8. Evaluation criteria
- **F1-Score** (primary metric balancing Precision and Recall)
- **Precision** (avoid blocking important legitimate emails)
- **Recall** (catch as much spam as possible)
- **ROC-AUC & Confusion Matrix**
