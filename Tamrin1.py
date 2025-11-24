
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# read data
data = pd.read_csv('data.csv')

if 'December income' in data.columns:
    data['December income'] = data['December income'].fillna(data['December income'].mean())

columns = ['Age', 'Height', 'Weight']

for col in columns:
    x_values = np.arange(len(data))
    plt.figure(figsize=(12,6))
    
    # Plot
    plt.plot(x_values, data[col], marker='o', linestyle='-', color='gray', label=f'{col} values')
    
    # Mean
    mean_val = data[col].mean()
    plt.axhline(mean_val, color='red', linestyle='--', linewidth=1, label=f'Mean: {mean_val:.2f}')
    plt.text(int(len(data)*0.8), mean_val+0.5, f'Mean: {mean_val:.2f}', color='red')
    
    # Median
    median_val = data[col].median()
    plt.axhline(median_val, color='blue', linestyle='--', linewidth=1, label=f'Median: {median_val:.2f}')
    plt.text(int(len(data)*0.8), median_val+0.5, f'Median: {median_val:.2f}', color='blue')
    
    # Mode
    mode_val = data[col].mode()[0]
    plt.axhline(mode_val, color='purple', linestyle='--', linewidth=1, label=f'Mode: {mode_val}')
    plt.text(int(len(data)*0.8), mode_val+0.5, f'Mode: {mode_val}', color='purple')
    
    # Variance
    var_val = np.var(data[col])
    plt.axhline(var_val, color='black', linestyle='--', linewidth=1, label=f'Variance: {var_val:.2f}')
    plt.text(int(len(data)*0.8), var_val+0.5, f'Var: {var_val:.2f}', color='black')
    
    # Standard deviation
    std_val = np.std(data[col])
    plt.axhline(std_val, color='orange', linestyle='--', linewidth=1, label=f'Std: {std_val:.2f}')
    plt.text(int(len(data)*0.8), std_val+0.5, f'Std: {std_val:.2f}', color='orange')
    
    # Range
    range_val = np.ptp(data[col])
    plt.axhline(range_val, color='brown', linestyle='--', linewidth=1, label=f'Range: {range_val:.2f}')
    plt.text(int(len(data)*0.8), range_val+0.5, f'Range: {range_val:.2f}', color='brown')
    
    # Percentiles (25, 50, 75)
    percentiles = np.percentile(data[col], [25,50,75])
    colors = ['magenta','cyan','green']
    for i, p in enumerate(percentiles):
        plt.axhline(p, color=colors[i], linestyle='--', linewidth=1, label=f'{[25,50,75][i]}th pct: {p:.2f}')
        plt.text(int(len(data)*0.1), p+0.5, f'{[25,50,75][i]}th pct: {p:.2f}', color=colors[i])
    
    # IQR
    iqr_val = percentiles[2] - percentiles[0]
    plt.axhline(iqr_val, color='red', linestyle=':', linewidth=2, label=f'IQR: {iqr_val:.2f}')
    plt.text(int(len(data)*0.6), iqr_val+0.5, f'IQR: {iqr_val:.2f}', color='red')
    
    # Axlar och titel
    plt.xlabel('Index')
    plt.ylabel(col)
    plt.title(f'{col} - Line plot with statistics')
    plt.legend(loc='upper left', bbox_to_anchor=(1,1))
    plt.tight_layout()
    plt.show()
