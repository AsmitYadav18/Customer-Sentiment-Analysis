# 🧠 Customer Sentiment Analysis using NLP

## 📌 Project Overview

This project analyzes customer reviews using **Natural Language Processing (NLP)** to classify sentiment and extract meaningful business insights.

It goes beyond basic sentiment classification by identifying **key complaint areas**, understanding what customers like, and enabling **product-level analysis** through interactive dashboards.

---

## 🎯 Objectives

- Classify customer reviews as **Positive** or **Negative**
- Handle complex cases like **negation**, such as `"not bad"`
- Extract frequent complaint keywords from negative reviews
- Identify positive feedback trends
- Provide an interactive Streamlit application
- Build Power BI dashboards for business insights
- Enable product-level performance analysis

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Streamlit
- Power BI

---

## 🔍 Key Features

### 1. Sentiment Prediction

The project uses **TF-IDF Vectorization** and a machine learning model to classify customer reviews as:

- Positive
- Negative

---

### 2. Negation Handling

Basic sentiment models can misclassify sentences like:

- `"not bad"`
- `"not disappointed"`
- `"not worth the price"`

To improve real-world prediction quality, rule-based logic was added along with the machine learning model.

---

### 3. Single Review Prediction

The Streamlit app allows users to enter one review and instantly receive:

- Predicted sentiment
- Simple business interpretation

---

### 4. Bulk Review Analyzer

Users can upload a CSV file containing customer reviews. The app automatically:

- Cleans review text
- Predicts sentiment
- Calculates positive and negative review counts
- Extracts complaint keywords
- Generates files for Power BI dashboarding

---

### 5. Complaint Keyword Extraction

Frequent words from negative reviews are extracted to identify common customer pain points such as:

- Screen issues
- Pricing concerns
- Slow performance
- Charging-related problems
- App/store-related issues

---

### 6. Positive Keyword Extraction

Positive review keywords are also extracted to understand what customers appreciate about the product.

---

## 📊 Power BI Dashboard

### Page 1: Overview Dashboard

The overview page provides a high-level summary of customer sentiment.

It includes:

- Total reviews
- Positive reviews
- Negative reviews
- Average rating
- Sentiment distribution
- Rating distribution
- Top customer complaints

---

### Page 2: Product-Level Dashboard

The product-level page allows deeper analysis for individual products.

It includes:

- Product-wise sentiment
- Product rating distribution
- Product-level complaints
- Positive keywords
- Negative review samples
- Product comparison

---

## 📂 Project Structure

```text
Customer-Sentiment-Analysis/
│
├── app.py
├── binary_sentiment_model.pkl
├── binary_tfidf_vectorizer.pkl
│
├── powerbi_sentiment_data.csv
├── complaint_words.csv
├── positive_words.csv
│
├── Customer_Sentiment_Analysis_Dashboard.pbix
│
├── images/
│   ├── SingleReview.png
│   ├── BulkReview1.png
│   ├── BulkReview2.png
│   ├── Overview.png
│   └── ProductDeepDive.png
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/AsmitYadav18/Customer-Sentiment-Analysis.git
cd Customer-Sentiment-Analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit app

```bash
python -m streamlit run app.py
```

---

## 🚀 How to Use

### Single Review Prediction

1. Open the Streamlit app.
2. Select **Single Review Prediction**.
3. Enter a customer review.
4. Click **Predict Sentiment**.
5. View the predicted sentiment and business interpretation.

---

### Bulk Review Analyzer

1. Open the Streamlit app.
2. Select **Bulk Review Analyzer**.
3. Upload a CSV file containing customer reviews.
4. Select the review text column.
5. Click **Analyze Reviews**.
6. View sentiment summary, complaint insights, and sample negative reviews.

---

## 📁 Generated Files

After running bulk analysis, the app generates the following files:

```text
powerbi_sentiment_data.csv
complaint_words.csv
positive_words.csv
```

These files are used to build and refresh the Power BI dashboard.

---

## 📊 Dataset Note

The original dataset is not included in this repository due to:

- Large file size
- Messy raw structure
- Inconsistent formatting affecting Power BI

However, the application supports **any CSV file containing customer reviews**.

### Recommended Columns

- Review text
- Product name
- Rating
- Brand
- Category

---

## 📸 Screenshots

### Single Review Prediction

![Single Review Prediction](images/SingleReview.png)

---

### Bulk Review Analyzer

![Bulk Review Analyzer 1](images/BulkReview1.png)

![Bulk Review Analyzer 2](images/BulkReview2.png)

---

### Power BI Overview Dashboard

![Overview Dashboard](images/Overview.png)

---

### Product-Level Dashboard

![Product-Level Dashboard](images/PDD.png)

---

## 💡 Business Value

This project helps businesses:

- Understand customer satisfaction
- Identify negative customer experiences
- Discover product-level issues
- Track frequent complaint areas
- Improve product quality and customer experience
- Support data-driven decision making

---

## 🧠 Key Learnings

Through this project, I learned:

- How to preprocess customer review text
- How to handle stopwords and negation in NLP
- How to convert text into numerical features using TF-IDF
- How to train and evaluate sentiment classification models
- How to combine rule-based logic with machine learning
- How to build a Streamlit app for real-world usage
- How to prepare ML output for Power BI dashboards
- How to create business-focused product-level insights

---

## 🚀 Future Improvements

- Add neutral sentiment classification
- Use advanced NLP models like BERT
- Add aspect-based sentiment analysis
- Deploy the Streamlit app online
- Automate Power BI refresh
- Add real-time review analysis

---

## 👤 Author

**Asmit Yadav**

---

## ⭐ Project Status

Completed as an end-to-end NLP project with:

- Machine Learning model
- Streamlit app
- Bulk review analyzer
- Complaint keyword extraction
- Power BI dashboard
- Product-level insights
