# Question 1 show incomst mean for each indevid on a bar chart
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('data.csv')

months = ['January income', 'February income', 'March income', 'April income', 'May income', 'June income',
          'July income', 'August income', 'September income', 'October income', 'November income', 'December income']
for month in months:
    data[month] = data[month].fillna(data[month].mean())

names = data['Name'].tolist()
annual_mean = data[months].mean(axis=1).tolist()

plt.figure(figsize=(8,4))
plt.bar(names, annual_mean, color='skyblue')
plt.xlabel('Individuals', color='red')
plt.ylabel('Mean Annual Income ($)', color='red')
plt.title('Mean Annual Income for Each Individual')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()




# Question 2 plot each persons monthly incomse chages over 12 months on a line chart


x_labels = [m.split()[0] for m in months]
x_values = range(len(months))

plt.figure(figsize=(8,4))

for i, row in data.iterrows():
    plt.plot(x_values, row[months], marker='o', linestyle='-', label=row['Name'])

plt.xticks(x_values, x_labels, rotation=45)
plt.xlabel('Month', color='red')
plt.ylabel('Income ($)', color='red')
plt.title('Monthly Income Changes for Each Person')
plt.legend()
plt.tight_layout()
plt.show()

