import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
df = pd.read_csv("Amazon Sale Report.csv",low_memory=False)

#initial data exploration
# print(df.head(5))
# df.info()
# print(df.describe())
# print(df.columns)
# print(df["Courier Status"].value_counts())
# print(df.isnull().sum())
# print("Duplicates:", df.duplicated().sum())
# print(df["Status"].value_counts())
# print(df["Category"].value_counts())
# print(df["ship-state"].value_counts().head(10))
# print(df["ship-state"].value_counts().tail(10))

#data cleaning 

# print(df["ship-state"].nunique())
# print(df["ship-state"].value_counts())
state_counts = df["ship-state"].value_counts()

# print(state_counts[state_counts <= 5])
df["ship-state"] = df["ship-state"].replace({
    "Rajsthan": "Rajasthan",
    "rajsthan": "Rajasthan",
    "Rajshthan": "Rajasthan",
    "Rj": "Rajasthan",

    "Orissa": "Odisha",

    "New Delhi": "Delhi",

    "Pb": "Punjab",

    "Punjab/Mohali/Zirakpur": "Punjab",

    "Nl": "Nagaland",

    "Pondicherry": "Puducherry",

    "Ar": "Arunachal Pradesh"
})

print(df["Unnamed: 22"].value_counts(dropna=False))
df.drop(columns=["Unnamed: 22","index"], inplace=True)
print(df.shape)
# print(df["ship-state"].nunique())
# print(df["ship-state"].value_counts().tail(10))

print(df["Fulfilment"].value_counts())

# sns.histplot(df["Amount"], bins=30, kde=True)
# plt.title("Distribution of Amount")
# plt.show()


#Missing Values Analysis
print(df.isnull().sum())
missing = df.isnull().sum()

missing_percent = (missing / len(df)) * 100

print(pd.DataFrame({
    "Missing Values": missing,
    "Percentage": missing_percent.round(2)
}).sort_values("Percentage", ascending=False))


#Duplicate Analysis
duplicates = df.duplicated().sum()

print("Total Duplicates:", duplicates)

# print(df["fulfilled-by"].value_counts())
# print(df["promotion-ids"].value_counts())
# print(df["Unnamed: 22"].value_counts())
# print(df["currency"].value_counts())
# print(df["Amount"].value_counts())
# print(df["Courier Status"].value_counts())
# print(df["ship-country"].value_counts())
# print(df["ship-city"].value_counts())
# print(df["ship-state"].value_counts())
# print(df["ship-postal-code"].value_counts())
df["Date"] = pd.to_datetime(df["Date"])

#Order Status Analysis
print(df["Status"].value_counts())
status_percent = (
    df["Status"]
    .value_counts(normalize=True)
    * 100
)

print(status_percent.round(2))

print(
    df["Category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)
# Product Category Analysis
print(df["Category"].value_counts())
print(
    df["Category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

#State-wise Orders
print(
    df["ship-state"]
    .value_counts()
    .head(15)
)

#Revenue Analysis
print(df["Amount"].describe())


#Quantity Analysis

print(df["Qty"].value_counts(normalize=True).mul(100).round(2))

#Status Distribution
plt.figure(figsize=(10,5))
sns.countplot(
    y=df["Status"],
    order=df["Status"].value_counts().index
)

plt.title("Order Status Distribution")
plt.show()


#Category Distribution
plt.figure(figsize=(10,5))

sns.countplot(
    y=df["Category"],
    order=df["Category"].value_counts().index
)

plt.title("Product Category Distribution")
plt.show()
#Revenue Distribution
plt.figure(figsize=(10,5))

sns.histplot(df["Amount"], bins=30)

plt.title("Order Amount Distribution")

plt.show()


numeric_df = df.select_dtypes(include=["number"])

plt.figure(figsize=(8,6))
sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.show()

plt.figure(figsize=(10,5))

sns.boxplot(x=df["Amount"])

plt.title("Amount Outlier Detection")
plt.show()


top_states = (
    df.groupby("ship-state")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_states)


plt.figure(figsize=(10,5))

top_states.plot(kind="bar")

plt.title("Top 10 States by Revenue")

plt.ylabel("Revenue")

plt.show()


category_sales = (
    df.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)


print("\n=== KEY INSIGHTS ===")

print(
    f"Total Revenue: ₹{df['Amount'].sum():,.2f}"
)

print(
    f"Average Order Value: ₹{df['Amount'].mean():.2f}"
)

print(
    f"Most Ordered Category: {df['Category'].mode()[0]}"
)

print(
    f"Most Active State: {df['ship-state'].mode()[0]}"
)