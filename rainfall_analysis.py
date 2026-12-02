import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Year": [1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004],
    "Rainfall": [120, 145, None, 180, 310, None, 275, 190, 350, 220]

}

df = pd.DataFrame(data)

average = df["Rainfall"].mean()

print("Average Rainfall:", average)

df["Rainfall_Filled"] = df["Rainfall"].fillna(average)

print("\nUpdated Dataset:")
print(df)

plt.plot(df["Year"], df["Rainfall"], marker='o')
plt.title("Annual Rainfall Analysis")
plt.xlabel("Year")
plt.ylabel("Rainfall")
plt.grid()

plt.show()