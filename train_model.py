import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# Load dataset
df = pd.read_csv("education_job_dataset.csv")

# Combine text features
df["text"] = (
    df["degree"] + " " +
    df["specialization"] + " " +
    df["skills"].fillna("")
)

X_text = df["text"]
y = df["job_role"]

# Encode labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Vectorizer (FIT HERE ONLY)
vectorizer = TfidfVectorizer(
    max_features=1000,
    ngram_range=(1, 2)
)
X = vectorizer.fit_transform(X_text)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print("🎯 Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))

# 🔥 SAVE EVERYTHING TOGETHER
joblib.dump(model, "model/job_model.pkl")
joblib.dump(vectorizer, "model/vectorizer.pkl")
joblib.dump(label_encoder, "model/label_encoder.pkl")

print("✅ Model, vectorizer, encoder saved together")
