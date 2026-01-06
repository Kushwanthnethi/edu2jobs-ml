import pandas as pd

# Load dataset
df = pd.read_csv("education_job_dataset.csv")

print("✅ Dataset Loaded")
print("Total Rows:", len(df))
print("\nColumns:", df.columns.tolist())

# Check missing values
print("\n🔍 Missing Values:")
print(df.isnull().sum())

# Check job role distribution
print("\n📊 Job Role Distribution:")
print(df["job_role"].value_counts())

# Check CGPA range
print("\n📈 CGPA Stats:")
print(df["cgpa"].describe())
