import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


restaurant_management = {
    "CHICKEN": [
        "Chicken Curry", "Kadhai Chicken", "Butter Chicken", "Chilli Chicken",
        "Chicken Roast -4 pc", "Chicken Handi -5 pc",
        "Chicken Roasted Masala -6 pc", "Chicken Tikka Masala -6 pc",
        "Chicken Tikka Roasted -7 pc", "Chicken Noodles",
        "Chicken Masala", "Chicken Tikka Butter Masala",
        "Shahi Chicken", "Special Chicken Masala", "Chicken Angara"
    ],
    "PRICES": [
        180, 200, 280, 270, 300, 300, 320, 350, 400,
        150, 280, 340, 280, 300, 250
    ],
    "ORDERS": [
        5, 7, 9, 4, 6, 5, 5, 3, 0, 8, 5, 8, 10, 15, 6
    ]
}


menu_df = pd.DataFrame(restaurant_management)


menu_df["REVENUE"] = menu_df["PRICES"] * menu_df["ORDERS"]


menu_df = menu_df.sort_values(by="ORDERS", ascending=False)


print("\n--- Restaurant Menu Data ---")
print(menu_df)


print("\nTotal Orders:", menu_df["ORDERS"].sum())
print("Total Revenue (₹):", menu_df["REVENUE"].sum())
print("Most Ordered Item:", menu_df.iloc[0]["CHICKEN"])


menu_df.to_csv("Restaurant_Final_Report.csv", index=False)

plt.figure(figsize=(10, 5))
plt.bar(menu_df["CHICKEN"], menu_df["ORDERS"])
plt.xlabel("Chicken Items")
plt.ylabel("Number of Orders")
plt.title("Most Ordered Chicken Items")
plt.xticks(rotation=75)
plt.tight_layout()
plt.show()