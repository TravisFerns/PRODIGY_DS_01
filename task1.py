import pandas as pd
import matplotlib.pyplot as plt 
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_127039.csv", skiprows=4)

print(df.head())

#loading  metadata to get countries
meta = pd.read_csv("Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_127039.csv")
country_codes = meta[meta['Region'].notna()]['Country Code'].tolist()

#filtering actual countries
c_only = df[df['Country Code'].isin(country_codes)]

#top 10 
top10 = c_only[['Country Name', '2023']].dropna().sort_values('2023', ascending=False).head(10)

#bar chart 
plt.figure(figsize=(12,6))
plt.barh(top10['Country Name'],top10['2023'] / 1e9 , color = 'steelblue')
plt.xlabel('Population(Billions)')
plt.title('Top 10 Most Populated countries - 2023')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('PopulationChart.png' , dpi=150)
plt.show()

#histogram
plt.figure(figsize=(12,6))
plt.hist(c_only['2023'].dropna()/ 1e6, bins = 30, color = 'SteelBlue',edgecolor = 'White')
plt.xlabel('Population(Millions)')
plt.ylabel('Number of countries')
plt.title('Distribution of Country Populations - 2023')
plt.tight_layout()
plt.savefig('population_histogram.png', dpi=150)
plt.show()

#dropna() — drops rows where the value is NaN (empty/missing).
#dpi=150 — dots per inch. It controls the resolution of the saved image
#bins=30 — divides the full range of population values into 30 equal buckets. Each bar represents one bucket — "how many countries have a population in this range?" More bins = more detail, fewer bins = simpler chart. 30 is a good middle ground.