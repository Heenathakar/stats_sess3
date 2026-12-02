'''.
<p>Plot the delivery_minutes of both branches as overlaid `sns.histplot` charts with `kde=True`, 
add dashed vertical lines at mean minus 1 standard deviation and mean plus 1 standard deviation
for each branch, and save the figure as 'branch_spread.png' 
with a title and legend that make the low and high deviation obvious.</p>'''



import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Dataset
df1 = pd.DataFrame({
    "delivery_minutes": [20, 25, 30, 35, 40, 45, 50, 55]
})

df2 = pd.DataFrame({
    "delivery_minutes": [15, 20, 25, 30, 35, 40, 45, 50]
})

# Mean and Standard Deviation
mean1 = df1['delivery_minutes'].mean()
std1 = df1['delivery_minutes'].std()

mean2 = df2['delivery_minutes'].mean()
std2 = df2['delivery_minutes'].std()

print("Ahmedabad Mean:", mean1)
print("Ahmedabad Standard Deviation:", std1)

print("Surat Mean:", mean2)
print("Surat Standard Deviation:", std2)

# Histogram
sns.histplot(
    x='delivery_minutes',
    data=df1,
    kde=True,
    label='Ahmedabad',
    color='green',
    alpha=0.3
)

sns.histplot(
    x='delivery_minutes',
    data=df2,
    kde=True,
    label='Surat',
    color='pink',
    alpha=0.3
)

# Ahmedabad Mean - 1 STD and Mean + 1 STD
plt.axvline(mean1-std1, color='green', linestyle='--',
              label='Ahmedabad Low Deviation')

plt.axvline(mean1+std1, color='green', linestyle=':',
            label='Ahmedabad High Deviation')

# Surat Mean - 1 STD and Mean + 1 STD
plt.axvline(mean2-std2, color='red', linestyle='--',
            label='Surat Low Deviation')

plt.axvline(mean2+std2, color='red', linestyle=':',
            label='Surat High Deviation')

plt.title("Delivery Time Distribution - Both Branches")
plt.xlabel("Delivery Minutes")
plt.ylabel("Frequency")
plt.legend()

plt.savefig('branch_spread.png')
plt.show()
