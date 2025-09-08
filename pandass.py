import pandas as pd
import matplotlib as plt
import seaborn as sns

#load data
df  = pd.read_csv("owid-covid-data.csv")
check_columns = df.columns
preview_rows = df.head()
identify_missing_values = df.isnull().sum()
countries = ["kenya", "USA", "India"]
#filterinig countries of intrest
df = df[df["location"].isin(countries)]
#Droping rows with missing values
df = df.dropna(subset=["date", "new_cases"])
#converting date column to datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")
#handle missing numeric values
df["new_cases"] = df["new_cases"].interpolate() 

#exploratory data analysis
#ploting total cases over time 
plt.figure(figsize=(10,6))
for country in countries:
    country_data = df[df["location"] == country]
    plt.plot(country_data["date"], country_data["total_cases"], label=country)

plt.title("Total COVID-19 Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Total Cases")
plt.legend()
plt.show()

#ploting total deaths over Time
plt.figure(figsize=(10,6))
for country in countries:
    country_data = df[df["location"] == country]
    plt.plot(country_data["date"], country_data["total_deaths"], label=country)

plt.title("Total COVID-19 Deaths Over Time")
plt.xlabel("Date")
plt.ylabel("Total Deaths")
plt.legend()
plt.show()
#comparing daily new cases between countries
plt.figure(figsize=(10,6))
for country in countries:
    country_data = df[df["location"] == country]
    plt.plot(country_data["date"], country_data["new_cases"], label=country)

plt.title("Daily New COVID-19 Cases")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.legend()
plt.show()

#calculating the death rate
df["death_rate"] = df["total_deaths"] / df["total_cases"]

plt.figure(figsize=(10,6))
for country in countries:
    country_data = df[df["location"] == country]
    plt.plot(country_data["date"], country_data["death_rate"], label=country)

plt.title("COVID-19 Death Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Death Rate")
plt.legend()
plt.show()

# 5. Bar chart - Top 10 countries by total cases
# =====================
df_latest = df.sort_values("date").groupby("location").tail(1)  # latest row per country
top_cases = df_latest.nlargest(10, "total_cases")

plt.figure(figsize=(10,6))
sns.barplot(x="total_cases", y="location", data=top_cases, palette="viridis")
plt.title("Top 10 Countries by Total Cases")
plt.xlabel("Total Cases"); plt.ylabel("Country"); plt.tight_layout(); plt.show()

# =====================
# 6. Bar chart - Top 10 countries by total deaths
# =====================
top_deaths = df_latest.nlargest(10, "total_deaths")

plt.figure(figsize=(10,6))
sns.barplot(x="total_deaths", y="location", data=top_deaths, palette="magma")
plt.title("Top 10 Countries by Total Deaths")
plt.xlabel("Total Deaths"); plt.ylabel("Country"); plt.tight_layout(); plt.show()


#pieCharts
# 1. Line chart - Cumulative vaccinations over time

plt.figure(figsize=(10,6))
for c in countries:
    d = df[df["location"] == c]
    plt.plot(d["date"], d["total_vaccinations"], label=c)
plt.title("Cumulative COVID-19 Vaccinations Over Time")
plt.xlabel("Date"); plt.ylabel("Total Vaccinations"); plt.legend(); plt.tight_layout(); plt.show()

# 2. Bar chart - % of population fully vaccinated (latest data)

df_latest = df.sort_values("date").groupby("location").tail(1)  # latest row per country

plt.figure(figsize=(8,6))
sns.barplot(x="people_fully_vaccinated_per_hundred", y="location",
            data=df_latest, palette="crest")
plt.title("Fully Vaccinated Population (%)")
plt.xlabel("Percentage (%)"); plt.ylabel("Country"); plt.tight_layout(); plt.show()


# 3. Optional: Pie chart - Vaccinated vs Unvaccinated (choose one country, e.g. Kenya)

country = "Kenya"
kenya_latest = df_latest[df_latest["location"] == country].iloc[0]

vaccinated_pct = kenya_latest["people_fully_vaccinated_per_hundred"]
unvaccinated_pct = 100 - vaccinated_pct

plt.figure(figsize=(6,6))
plt.pie([vaccinated_pct, unvaccinated_pct],
        labels=["Vaccinated", "Unvaccinated"],
        autopct="%1.1f%%", colors=["#2ca02c", "#d62728"])
plt.title(f"Vaccination Status in {country}")
plt.show()