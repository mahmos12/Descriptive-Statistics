import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

data=pd.read_csv('data.csv')
# print(data)

#i will check first if i have empety records or nan values!
check_nan_values=pd.isna(data).sum()
print('count of nan value is :',check_nan_values)

#i see the "December income" has a nan value i will fyll it with mean!
data['December income'] = data['December income'].fillna(
    data['December income'].mean()
)

check_nan_values=pd.isna(data).sum()
print('count of nan value is ofter filled nan :',check_nan_values)

#i need to fix csv file becouse here->(Sara,22,168,65Female)
#  65Female must be separate becous i have fewe data i will fixes mauell

#---------------------------------------------------------------------------

# Question 1 
#age mean
x_values = np.arange(len(data))
plt.figure(figsize=(11,5))
age_mean = np.mean(data['Age'])
plt.plot(x_values, data['Age'], marker='o', linestyle='-', color='red', label='Age')
plt.axhline(age_mean, color='red', linestyle='--', linewidth=1, label='Age mean')
plt.text(x_values[-1]+0.17, age_mean ,f'age Mean: {age_mean:.1f}', color='red', verticalalignment='center')

plt.xlabel('Index')
plt.ylabel('Age')
plt.legend()
plt.show()

#i will show separate becouse som columns have same result like age mean and age median 
#age median
x_values = np.arange(len(data))
plt.figure(figsize=(11,5))
age_median = np.median(data['Age'])
plt.plot(x_values, data['Age'], marker='o', linestyle='-', color='blue', label='Age')
plt.axhline(age_median, color='blue', linestyle='--', linewidth=1, label='Age median')
plt.text(x_values[-1]+0.17, age_median ,f'age Median: {age_median:.1f}', color='blue', verticalalignment='center')


plt.xlabel('Index')
plt.ylabel('Age')
plt.legend()
plt.show()


#weigt_mean and median
weigt_mean = np.median(data['Weight'])
x_values = np.arange(len(data))
plt.figure(figsize=(11,5))
plt.plot(x_values, data['Weight'], marker='o', linestyle='-', color='blue', label='Weight')
plt.axhline(weigt_mean, color='blue', linestyle='--', linewidth=1, label='Weight median')
plt.text(x_values[-1]+0.1, weigt_mean ,f'Weight Median: {weigt_mean:.1f}', color='blue', verticalalignment='center')

weigt_mean = np.mean(data['Weight'])
plt.axhline(weigt_mean, color='red', linestyle='--', linewidth=1, label='Weight mean')
plt.text(x_values[-1]+0.1, weigt_mean ,f'Weight Mean: {weigt_mean:.1f}', color='red', verticalalignment='center')

plt.xlabel('Index')
plt.ylabel('Weight')
plt.legend()
plt.show()

#---------------------------------------------------------------------------
# Question 2 mode for columns Height,Gender Education

mode_Height = stats.mode(data['Height'], keepdims=True).mode[0]
print("mode Height: \t\t",mode_Height)

# Mode Gender
mode_Gender = data['Gender'].mode()[0]
print("Mode Gender: \t", mode_Gender)

# Mode Education
mode_Education = data['Education'].mode()[0]
print("Mode Education: \t", mode_Education)

#---------------------------------------------------------------------------

# Question 3 range for columns Age Height and Weight
Age_range=np.ptp(data['Age'])
print('Age range is: ',Age_range)

Height_range=np.ptp(data['Height'])
print('Height range is: ',Height_range)

Weight_range=np.ptp(data['Weight'])
print('Weight range is: ',Weight_range)

#---------------------------------------------------------------------------

# Question 4 variance and standard devartion for columns Age Height and Weight

Age_variance=np.var(data['Age'])
print('Age variance is: ',Age_variance)

Age_std=np.std(data['Age'])
print(f'Age std is: {Age_std:.2f}')

Height_variance=np.var(data['Height'])
print('Height variance is: ',Height_variance)

Height_std=np.std(data['Height'])
print(f'Height std is: {Height_std:.2f}')

Weight_variance=np.var(data['Weight'])
print('Weight variance is: ',Weight_variance)
Weight_std=np.std(data['Weight'])
print(f'Weight std is: {Weight_std:.2f}')


#---------------------------------------------------------------------------

# Question 5 1,2,3 for coulumns Age Height and Weight
Age_percentiles=np.percentile(data['Age'],[25,50,75])
print('Age Percentiles is: ',Age_percentiles)

Height_percentiles=np.percentile(data['Height'],[25,50,75])
print('Height Percentiles is: ',Height_percentiles)

Weight_percentiles=np.percentile(data['Weight'],[25,50,75])
print('Weight Percentiles is: ',Weight_percentiles)


#  Question 6 IQR for columns Age Height and Weight
Age_q1=np.percentile(data['Age'],25)
Age_q3=np.percentile(data['Age'],75)
Age_IQR=Age_q3-Age_q1
print(f'Age IQR is : {Age_IQR:.2f}')

Height_q1=np.percentile(data['Height'],25)
Height_q3=np.percentile(data['Height'],75)
Height_IQR=Height_q3-Height_q1
print(f'Height IQR is : {Height_IQR:.2f}')

Weight_q1=np.percentile(data['Weight'],25)
Weight_q3=np.percentile(data['Weight'],75)
Weight_IQR=Weight_q3-Weight_q1
print(f'Weight IQR is : {Weight_IQR:.2f}')




