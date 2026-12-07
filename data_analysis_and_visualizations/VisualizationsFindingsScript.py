import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import geopandas as gpd

df = pd.read_csv('merged_data/4_food_deserts.csv')
# Calculate grocery stores per 10,000 residents
df["Grocery_Rate"] = (df["NUMBER_OF_GROCERY_STORES"] / df["POPULATION"]) * 10000
# Calculate CTA rail stations per square mile
df["CTA_Station_Density"] = (df["CTA_STATION_COUNT"] / df["AREA_SQ_MI"])
# Set visualization style
sns.set_theme(style="whitegrid")
print("Number of community areas:", len(df))


print("Visualization 1: Which specific neighborhoods have the lowest access to grocery stores relative to population?")
print("Finding 1: Edison Park has the lowest grocery store rate, with 0 grocery stores per 10,000 residents based on the dataset's grocery count.")
lowest_grocery_access = df.sort_values(by="Grocery_Rate",ascending=True)
#10 community areas with the lowest grocery access
lowest_grocery_access[["NAME", "POPULATION", "NUMBER_OF_GROCERY_STORES", "Grocery_Rate"]].head(10)
#10 community areas with the lowest grocery access
lowest_10 = lowest_grocery_access.head(10)
sns.set_theme(style="white", font_scale=1.05)
plt.figure(figsize=(12, 6))
sns.barplot(data=lowest_10,x="NAME",y="Grocery_Rate")
plt.title("10 Chicago Community Areas with the Lowest Grocery Store Access",fontsize=14, weight="bold", pad=14)
plt.xlabel("Community Area")
plt.ylabel("Grocery Stores per 10,000 Residents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


print("Visualization 2: Are food desert neighborhoods correlated with neighborhoods that have poorer health?")
print("Finding 2: Low food access and life expectancy have a negative correlation of approximately -0.412.")
health_correlations = df[
    [
        "LOW_FOOD_ACCESS_RATE",
        "OVERALL_HEALTH_STATUS_GOOD_RATE",
        "LIFE_EXPECTANCY",
        "ROUTINE_CHECKUP_RATE",
        "WORRIED_ABOUT_FOOD_RATE"
    ]].corr()
#correlations with low food access
health_correlations["LOW_FOOD_ACCESS_RATE"].sort_values()
# Select the health-related columns
health_data = df[
    [
        "LOW_FOOD_ACCESS_RATE",
        "OVERALL_HEALTH_STATUS_GOOD_RATE",
        "LIFE_EXPECTANCY",
        "ROUTINE_CHECKUP_RATE",
        "WORRIED_ABOUT_FOOD_RATE"
    ]]
#correlation heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(
    health_data.corr(),
    annot=True,
    cmap="RdBu_r",
    center=0
)
plt.title("Correlation Between Low Food Access and Health Indicators",
          fontsize=12, weight="bold", pad=14, loc="left")
plt.tight_layout()
plt.show()


print("Visualization 3: What demographic factors are similar across all food desert neighborhoods?")
print("Finding 3: The highest low-food-access group has an average poverty rate of 23.97%, compared with 17.14% in other areas.")
#cutoff for the highest 25% of low food access rates
cutoff = df["LOW_FOOD_ACCESS_RATE"].quantile(0.75)
#groups
df["Food_Access_Group"] = np.where(
    df["LOW_FOOD_ACCESS_RATE"] >= cutoff,
    "Highest Low Food Access",
    "Other Areas"
)
#Compare demographic and economic averages
group_comparison = df.groupby("Food_Access_Group")[
    [
        "POC_RATE",
        "POVERTY_RATE",
        "PER_CAPITA_INCOME",
        "LIFE_EXPECTANCY"
    ]
].mean()
group_comparison.round(2)
#Select demographic and economic variables
columns = [
    "POC_RATE",
    "POVERTY_RATE",
    "PER_CAPITA_INCOME",
    "LIFE_EXPECTANCY"
]
sns.set_theme(style="white", font_scale=1.05)
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
for column, ax in zip(columns, axes.flatten()):
    sns.barplot(
        data=df,
        x="Food_Access_Group",
        y=column,
        ax=ax
    )
    ax.set_title(column.replace("_", " ").title())
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=15)
plt.suptitle("Demographic and Economic Differences by Food Access Group",
             fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()


print("Visualization 4: How does wealth affect grocery store density, and are certain grocery stores only present in wealthier or less wealthy neighborhoods?")
print("Finding 4: Per capita income and grocery store density have a negative correlation of approximately -0.310.")
# Calculate the correlation between income and grocery store density
income_correlation = df[
    "PER_CAPITA_INCOME"
].corr(df["Grocery_Rate"])
print(f"Correlation between income and grocery store density: {round(income_correlation, 3)}")

#compare average grocery store density in lower- and higher-income areas
median_income = df["PER_CAPITA_INCOME"].median()
df["Income_Group"] = np.where(
    df["PER_CAPITA_INCOME"] >= median_income,
    "Higher Income",
    "Lower Income"
)
income_comparison = df.groupby("Income_Group")[
    ["PER_CAPITA_INCOME", "Grocery_Rate"]
].mean()
# Create a scatterplot showing income and grocery store density
plt.figure(figsize=(10, 6))
sns.regplot(
    data=df,
    x="PER_CAPITA_INCOME",
    y="Grocery_Rate"
)
plt.title("Relationship Between Income and Grocery Store Density",
          fontsize=14, weight="bold", pad=14)
plt.xlabel("Per Capita Income ($)")
plt.ylabel("Grocery Stores per 10,000 Residents")
plt.tight_layout()
plt.show()


print("Visualization 5: What is the correlation between access to public transportation and grocery store access?")
print("Finding 5: CTA station density and grocery store density have a weak negative correlation of approximately -0.176.")
# Calculate the correlation between CTA station density and grocery access
cta_grocery_correlation = df["CTA_Station_Density"].corr(df["Grocery_Rate"])
# Calculate the correlation between CTA station density and low food access
cta_food_correlation = df["CTA_Station_Density"].corr(df["LOW_FOOD_ACCESS_RATE"])
print(f"CTA station density vs. grocery store density: {round(cta_grocery_correlation, 3)}")
print(f"CTA station density vs. low food access: {round(cta_food_correlation, 3)}")
# Create a scatterplot comparing CTA station density and grocery access
plt.figure(figsize=(10, 6))
sns.set_theme(style="white", font_scale=1.05)
sns.regplot(
    data=df,
    x="CTA_Station_Density",
    y="Grocery_Rate"
)
plt.title("Relationship Between CTA Rail Access and Grocery Store Access",
          fontsize=14, weight="bold", pad=14)
plt.xlabel("CTA Rail Stations per Square Mile")
plt.ylabel("Grocery Stores per 10,000 Residents")
plt.tight_layout()
plt.show()
