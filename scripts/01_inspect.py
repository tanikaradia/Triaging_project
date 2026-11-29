import pandas as pd

df = pd.read_excel("data/raw/appointments.xlsx")

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nSample complaints:")
print(df["Chief_Complaints"].head(20))