import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

df= pd.read_csv("data/us_weather_data.csv")

import matplotlib.pyplot as plt
import seaborn as sns

# Average temperature and humidity per city
avg_temp = df.groupby('city')['temp'].mean().sort_values()
avg_humidity = df.groupby('city')['humidity'].mean()  


plt.figure(figsize=(30,12))
sns.barplot(x=avg_temp.values, y=avg_temp.index, palette="coolwarm")
plt.title("Average Temperature by City (°C)")
plt.xlabel("Temperature (°C)")
plt.ylabel("City")
plt.show()


# Define the order based on temperature (or any other metric)
city_order = avg_temp.sort_values().index

# Create side-by-side plots
fig, axes = plt.subplots(1, 2, figsize=(16, 14))  # increased height

# --- Left: Temperature ---
sns.barplot(x=avg_temp.loc[city_order].values, y=city_order, ax=axes[0], palette="coolwarm")
axes[0].set_title("Average Temperature by City")
axes[0].set_xlabel("Temperature (°C)")
axes[0].set_ylabel("City")
axes[0].tick_params(axis='y', labelsize=8)  # smaller labels

# --- Right: Humidity ---
sns.barplot(x=avg_humidity.loc[city_order].values, y=city_order, ax=axes[1], palette="Blues")
axes[1].set_title("Average Humidity by City")
axes[1].set_xlabel("Humidity (%)")
axes[1].set_ylabel("")
axes[1].tick_params(axis='y', labelsize=8)  # smaller labels

plt.tight_layout()
plt.show()