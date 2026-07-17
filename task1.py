import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

plt.figure(figsize=(8,5))

plt.hist(df["Age"].dropna(), bins=20)

plt.title("Age Distribution of Titanic Passengers")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")

plt.grid(True)

plt.savefig("age_distribution.png")

plt.show()
