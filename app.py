import streamlit as st
import pickle 
import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from collections import Counter

model = pickle.load(open("binary_sentiment_model.pkl","rb"))
vectorizer = pickle.load(open("binary_tfidf_vectorizer.pkl", "rb"))

st.set_page_config(page_title = "Customer Sentiment Analysis", layout = "wide")

st.title("Customer Sentiment Analysis using NLP")
st.write("Analyze Customer reviews and identify Positive or Negative Sentiment.")

option = st.sidebar.selectbox("Choose Feature: ", ["Single Review Prediction","Bulk Review Analyzer"])

stop_words = set(stopwords.words('english'))
custom_stopwords = {"amazon", "tablet", "kindle", "fire","one", "get", "like", "would", "also"}
stop_words = stop_words.union(custom_stopwords)

complaint_stopwords = {"not", "good", "great", "nice", "use", "used","bought", "buy", "dont", "would", "one","time", "really", "product", "item","device", "work", "play", "google", "back", "doesnt","best", "didnt", "first", "app","got", "purchased", "works","not", "good", "great", "nice", "use", "used","bought", "buy", "dont", "would", "one","time", "really", "product", "item","device", "work", "play", "google", "back", "doesnt","best", "didnt", "first", "app","got", "purchased", "works", "echo", "alexa", "much", "loves", "love","read", "well"}

negation_words = { 'no', 'nor', 'not', 'never',"don't", "doesn't", "didn't","won't", "can't", "couldn't","shouldn't", "wouldn't"}

stop_words = stop_words - negation_words

def cleaned_text(text):
    if pd.isna(text):
        return ""
    text = str(text)
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    text = " ".join(words)
    return text
negative_phrases = ["not worth","not good","not satisfied","not happy","waste","poor quality","bad quality"]

positive_negation_phrases = ["not bad","not disappointed","not poor","not terrible","not worst","not bad","not disappointed","was not disappointed","were not disappointed","not poor","not terrible","would not buy anything else","wouldn't buy anything else"]

def predict_sentiment(review):
    review_lower = str(review).lower()

    if any(phrase in review_lower for phrase in negative_phrases):
        return "Negative"

    elif any(phrase in review_lower for phrase in positive_negation_phrases):
        return "Positive"

    else:
        cleaned = cleaned_text(review)
        vectorized = vectorizer.transform([cleaned])
        return model.predict(vectorized)[0]
    
if option == "Single Review Prediction":
    st.header("Single Review Prediction")

    user_review = st.text_area("Enter the customer review: ")
    if st.button("Predict Sentiment"):
        if user_review.strip() == "":
            st.warning("Please Enter a Review")
        else:
            prediction = predict_sentiment(user_review)
            st.subheader("Prediction Result")
            if prediction == "Positive":
                st.success("Positive Review")
                st.write("The customer seems satisfied with the product.")
            else:
                st.error("Negative Review")
                st.write("The Customer may be dissatisfied. This review should be checked for possible product or service issues.")

elif option == "Bulk Review Analyzer":
    st.header("Bulk Review Analyzer")
    st.write("Upload a CSV file containing Customer Reviews.")

    uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data Preview")
        st.dataframe(data.head())

        text_columns = data.select_dtypes(include=['object', 'string']).columns

        review_column = st.selectbox("Select the review column", text_columns)

        if st.button("Analyze Reviews"):
            if not pd.api.types.is_string_dtype(data[review_column]):
                st.error("Please select a text column containing customer reviews.")
            else:
                data["cleaned_review"] = data[review_column].apply(cleaned_text)
                data["Predicted_Sentiment"] = None

                review_lower = data[review_column].fillna("").astype(str).str.lower()
                negative_mask = review_lower.apply(lambda x: any(phrase in str(x) for phrase in negative_phrases))
                positive_mask = review_lower.apply(lambda x: any(phrase in str(x) for phrase in positive_negation_phrases))

                data.loc[negative_mask, "Predicted_Sentiment"] = "Negative"

                data.loc[~negative_mask & positive_mask,"Predicted_Sentiment"] = "Positive"

                remaining_mask = data["Predicted_Sentiment"].isna()

                data.loc[remaining_mask, "Predicted_Sentiment"] = model.predict(vectorizer.transform(data.loc[remaining_mask, "cleaned_review"]))

                negative_reviews = data[data["Predicted_Sentiment"] == "Negative"]
                positive_reviews = data[data["Predicted_Sentiment"] == "Positive"]
                total_reviews = len(data)
                negative_count = len(negative_reviews)
                negative_percentage = (negative_count / total_reviews) * 100

                st.success("✅ Analysis Complete!")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Total Reviews", total_reviews)
                with col2:
                    st.metric("Positive Reviews", len(positive_reviews))
                with col3:
                    st.metric("Negative Reviews", negative_count)
                with col4:
                    st.metric("Negative %", f"{round(negative_percentage, 2)}%")

                st.subheader("Sentiment Distribution")
                st.bar_chart(data["Predicted_Sentiment"].value_counts())

                st.subheader("Sample Negative Reviews")
                st.dataframe(negative_reviews[[review_column, "Predicted_Sentiment"]].head(5))

                if len(negative_reviews) > 0:
                    all_complaint_rows = []
                    for product in data['name'].unique():
                        product_neg = negative_reviews[negative_reviews['name'] == product]
                        if len(product_neg) > 0:
                            words = [word for word in " ".join(product_neg["cleaned_review"]).split()
                                    if word not in stop_words and word not in complaint_stopwords and len(word) > 2]
                            common = Counter(words).most_common(10)
                            for word, count in common:
                                all_complaint_rows.append({"Product": product, "Word": word, "Count": count})
                    complaint_words_df = pd.DataFrame(all_complaint_rows)
                    complaint_words_df.to_csv("complaint_words.csv", index=False, encoding="utf-8-sig", sep='\t')

                if len(positive_reviews) > 0:
                    all_positive_rows = []
                    for product in data['name'].unique():
                        product_pos = positive_reviews[positive_reviews['name'] == product]
                        if len(product_pos) > 0:
                            words = [word for word in " ".join(product_pos["cleaned_review"]).split()
                                    if word not in stop_words and word not in complaint_stopwords and len(word) > 2]
                            common = Counter(words).most_common(10)
                            for word, count in common:
                                all_positive_rows.append({"Product": product, "Word": word, "Count": count})
                    positive_words_df = pd.DataFrame(all_positive_rows)
                    positive_words_df.to_csv("positive_words.csv", index=False, encoding="utf-8-sig", sep='\t')

                powerbi_columns = [review_column, "cleaned_review", "Predicted_Sentiment",
                                   "reviews.rating", "name", "brand", "categories"]
                available_columns = [col for col in powerbi_columns if col in data.columns]
                powerbi_data = data[available_columns].copy()
                powerbi_data.to_csv("powerbi_sentiment_data.csv", index=False, encoding="utf-8-sig")

                