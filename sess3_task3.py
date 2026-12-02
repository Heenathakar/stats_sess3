'''p>Build a function `spread_report(df, group_col, value_col)` 
that returns a table with mean, standard deviation,
 coefficient of variation (standard deviation divided by mean, in %), 
 the percentage of orders above 45 minutes, and a label that is 'Consistent' when the coefficient of variation is below 15 and 'Unpredictable' otherwise. Apply it to 'tiffin_delivery.csv', save 'branch_consistency.csv', 
then run Restart & Run All and submit.</p>'''


import pandas as pd

# Read dataset
df = pd.read_csv("tiffin_delivery.csv")

print(df.head())

# Create function
def spread_report(df, group_col, value_col):

    result = df.groupby(group_col)[value_col].agg(
        mean='mean',
        standard_deviation='std'
    )

    # Coefficient of Variation in percentage
    result['cv'] = (result['standard_deviation'] / result['mean']) * 100

    # Percentage of orders above 45 minutes
    above_45 = df[df[value_col] > 45].groupby(group_col)[value_col].count()

    total = df.groupby(group_col)[value_col].count()

    result['above_45_percent'] = (above_45 / total * 100).fillna(0)

    # Consistency label
    result['label'] = result['cv'].apply(
        lambda x: 'Consistent' if x < 15 else 'Unpredictable'
    )

    return result.reset_index()


# Apply function
report = spread_report(df, 'branch', 'delivery_minutes')

print(report)

# Save CSV file
report.to_csv('branch_consistency.csv', index=False)
