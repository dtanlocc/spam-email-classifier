# DEFINE.md
## 1. Project name
CLASSIFYING SPAM EMAILS
## 2. Problem
- Given a dataset of emails, detemrmine whether each mail is "spam" or "not spam"
## 3. Target users
- Normal email users: People who need a simple spam filter for their email system
## 4. Input/ Output
### - Input:
- An email record consisiting of unstructured text fields (Subject and Body)
### - Output:
- Predicted label: binary classification ( `1` for Spam, `0` for note spam)
- Score: Probability value P(spam)

## 5. Data Source
## 6. Core features
- Clean raw text
- using TF-IDF
- train and compare base models: Baive Bayes, Logistic Regression, SVM and ensemble methods
- Test the model on a different dataset after training to check real-world accuracy, and check dataset shift
- ...
## 7. Technology constraints
- Language: Python 3.11 ( `uv` )
- Libraries: pandas, numpy, scikit-learn
- 
## 8. Evaluation criteria
  * Precison
  * Confusion matrix
  *
