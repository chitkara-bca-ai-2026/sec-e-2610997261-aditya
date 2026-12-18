import pandas as pd

# Read the sales CSV from the Python folder regardless of the working directory.
df = pd.read_csv("./Lab_29/sales_data.csv")

# Display the basic information and first few records.
print("Shape:", df.shape)
print(df.head())

# Ask the user for the minimum transaction amount.
min=float(input("Enter minimum amount: "))

# Filter the DataFrame to keep records above the entered amount.
filtered_df = df[df['Amount'] > min]

# Display a message when no matching records are found.
if filtered_df.empty:
    print("No records found")
else:
    print("Filtered Data:")
    print(filtered_df)

# Ask the user for a city and apply both city and amount filters.
city = input("Enter city name: ")

# Keep records that match the city and have an amount above the minimum.
city_df = df[(df['City'].str.lower() == city.strip().lower()) & (df['Amount'] > min)]
print("Data for", city.strip().lower() + ":")

# Display the city-specific result or a no-records message.
if city_df.empty:
    print("No records found")
else:
    print(city_df)
