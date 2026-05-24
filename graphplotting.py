import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv("covid_19_india.csv")
df['Date']=pd.to_datetime(df['Date'])

'''national=df.groupby('Date')['Confirmed'].sum().reset_index()
plt.figure(figsize=(10,5))
plt.title("Confirmed Cases in India")
plt.plot(national['Date'], national['Confirmed'], color='magenta',label="Confirmed Cases")
plt.xticks(rotation=45)
# log scale for Y-axis
plt.xlabel("Dates")
plt.ylabel('Cases')
plt.grid(True, linestyle="-", alpha=0.7)  
plt.legend()
plt.show()'''

states=['Maharashtra','Delhi','Rajasthan']
subplot=df[df['State/UnionTerritory'].isin(states)]
plt.figure(figsize=(12,6))
sns.lineplot(data=subplot, x=df["Date"], y=df["Confirmed"], hue="State/UnionTerritory")

plt.title("COVID-19 Cases in Selected States")
plt.xlabel("Date")
plt.ylabel("Confirmed Cases")
plt.legend(title="State")
plt.xticks(rotation=45)
plt.show()
