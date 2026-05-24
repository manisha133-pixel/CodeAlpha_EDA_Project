import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Karan", "Simran", "Rahul"],
    "Marks": [85, 90, 78, 92, 88],
    "Hours_Studied": [5, 6, 4, 7, 5]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

print("\nAverage Marks:")
print(df["Marks"].mean())

print("\nHighest Marks:")
print(df["Marks"].max())print("\nProject Completed Successfully!")