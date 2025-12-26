import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("employee_attendance.csv")
df[['Date','Login_Time','Logout_Time']] = df[['Date','Login_Time','Logout_Time']].apply(pd.to_datetime)

df['Working_Hours'] = (df.Logout_Time - df.Login_Time).dt.seconds / 3600

df['Productivity'] = np.where(df.Working_Hours>=8,'High',
                     np.where(df.Working_Hours>=6,'Medium','Low'))

print(df.Working_Hours.describe())

df.groupby('Date').Working_Hours.mean().plot(marker='o')
plt.title("Daily Average Working Hours")
plt.xlabel("Date"); plt.ylabel("Hours")
plt.grid(); plt.show()

sns.countplot(x='Productivity', data=df)
plt.title("Productivity Distribution")
plt.show()

sns.barplot(x='Name', y='Working_Hours', data=df)
plt.xticks(rotation=90)
plt.title("Employee Working Hours Comparison")
plt.show()


