import pandas as pd

# Ex1
print("--- EXERCISE 1 ---")
df = pd.read_csv('data/messy_sales.csv')
print("Initial Info:")
df.info()
print("\nInitial Missing Values:\n", df.isnull().sum())

# Ex2
print("\n--- EXERCISE 2 ---")
df.columns = df.columns.str.lower().str.replace(' ', '_')
print("Standard Columns:", df.columns.tolist())

#Ex3
print("\n--- EXERCISE 3 ---")
print("Shape before missing values:", df.shape)
# drop rows with missing values cant be tracked or contructed again reliably
df = df.dropna(subset=['order_id', 'order_date'])
for col in ['quantity_sold', 'customer_id']:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mode()[0])
# fill columns with data using the mean for missing values to not skew the rest of the data
print("Shape after:", df.shape)
print("Missing Values After Cleaning:\n", df.isnull().sum())

#Ex4
print("\n--- EXERCISE 4 ---")
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print("number of dates that became NaT:", df['order_date'].isnull().sum())
df = df.dropna(subset=['order_date'])
df['unit_price'] = (
    df['unit_price']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

df['unit_price'] = df['unit_price'].fillna(df['unit_price'].mean())
df['quantity_sold'] = df['quantity_sold'].round().astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print("Updated Data Types:\n", df.dtypes)


#ex5
print("\n--- EXERCISE 5 ---")
dup_count = df.duplicated().sum()
print("Duplicate rows found:", dup_count)
if dup_count > 0:
    df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)


#ex6
print("\n--- EXERCISE 6 ---")
print("SUmmary Statistics:\n", df.describe())

# Suspicious:
# 1. SUper high max quantity_sold (9999) - likely a data entry error or a test
# 2. Negative unit_price (-5.99) -  a data entry error or a refund

df = df[df['quantity_sold'] < 9999]
print("Shape after removing suspicious quantity_sold:", df.shape)



#ex7
print("\n--- EXERCISE 7 ---")
df.to_csv('data/cleaned_sales.csv', index=False)
df_check_text = pd.read_csv('data/cleaned_sales.csv')
print("\nReloaded CSV info (without parse_dates):")
df_check_text.info()

df_clean = pd.read_csv('data/cleaned_sales.csv', parse_dates=['order_date'])
print("\nReloaded CSV info (with parse_dates=['order_date']):")
df_clean.info()
