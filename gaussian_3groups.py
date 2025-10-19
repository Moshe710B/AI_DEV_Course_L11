import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

# Parameters for each group (mean for both X and Y, std for both)
# Group 1: center at (-2, -2)
mean1_x, mean1_y = -2, -2
std1 = 1.5
# Group 2: center at (2, 2)
mean2_x, mean2_y = 2, 2
std2 = 1.5
# Group 3: center at (5, -2)
mean3_x, mean3_y = 5, -2
std3 = 1.5

# Number of samples
total_samples = 2000
shared_samples = 667
unique_samples = total_samples - shared_samples

# Generate shared samples (will be added to all groups)
# Using a central location so they overlap with all groups
shared_x = np.random.normal(loc=1.5, scale=3, size=shared_samples)
shared_y = np.random.normal(loc=0, scale=3, size=shared_samples)

# Generate unique samples for each group (both X and Y coordinates)
# Group 1
group1_x_unique = np.random.normal(loc=mean1_x, scale=std1, size=unique_samples)
group1_y_unique = np.random.normal(loc=mean1_y, scale=std1, size=unique_samples)

# Group 2
group2_x_unique = np.random.normal(loc=mean2_x, scale=std2, size=unique_samples)
group2_y_unique = np.random.normal(loc=mean2_y, scale=std2, size=unique_samples)

# Group 3
group3_x_unique = np.random.normal(loc=mean3_x, scale=std3, size=unique_samples)
group3_y_unique = np.random.normal(loc=mean3_y, scale=std3, size=unique_samples)

# Combine shared and unique samples for each group
group1_x = np.concatenate([shared_x, group1_x_unique])
group1_y = np.concatenate([shared_y, group1_y_unique])

group2_x = np.concatenate([shared_x, group2_x_unique])
group2_y = np.concatenate([shared_y, group2_y_unique])

group3_x = np.concatenate([shared_x, group3_x_unique])
group3_y = np.concatenate([shared_y, group3_y_unique])

# Shuffle each group to mix shared and unique samples
indices1 = np.arange(len(group1_x))
np.random.shuffle(indices1)
group1_x = group1_x[indices1]
group1_y = group1_y[indices1]

indices2 = np.arange(len(group2_x))
np.random.shuffle(indices2)
group2_x = group2_x[indices2]
group2_y = group2_y[indices2]

indices3 = np.arange(len(group3_x))
np.random.shuffle(indices3)
group3_x = group3_x[indices3]
group3_y = group3_y[indices3]

# Create the visualization
plt.figure(figsize=(12, 10))

# Plot scatter plots showing x,y coordinates of each point
plt.scatter(group1_x, group1_y, alpha=0.6, color='blue', s=20, label=f'Group 1 (μ=[{mean1_x},{mean1_y}], σ={std1})', edgecolors='darkblue', linewidth=0.3)
plt.scatter(group2_x, group2_y, alpha=0.6, color='red', s=20, label=f'Group 2 (μ=[{mean2_x},{mean2_y}], σ={std2})', edgecolors='darkred', linewidth=0.3)
plt.scatter(group3_x, group3_y, alpha=0.6, color='green', s=20, label=f'Group 3 (μ=[{mean3_x},{mean3_y}], σ={std3})', edgecolors='darkgreen', linewidth=0.3)

# Mark the center of each group with a larger marker
plt.scatter([mean1_x], [mean1_y], color='darkblue', s=200, marker='X', edgecolors='black', linewidth=2, zorder=5)
plt.scatter([mean2_x], [mean2_y], color='darkred', s=200, marker='X', edgecolors='black', linewidth=2, zorder=5)
plt.scatter([mean3_x], [mean3_y], color='darkgreen', s=200, marker='X', edgecolors='black', linewidth=2, zorder=5)

# Add labels and title
plt.xlabel('X Coordinates', fontsize=13, fontweight='bold')
plt.ylabel('Y Coordinates', fontsize=13, fontweight='bold')
plt.title(f'Three Pure Gaussian Distributions (n={total_samples*3})', fontsize=15, fontweight='bold')
plt.legend(loc='upper left', fontsize=10, framealpha=0.9)
plt.grid(True, alpha=0.3, linestyle='--')
plt.axis('equal')

# Add text annotation about shared samples
stats_text = f'Gaussian Statistics (Per Group):\n'
stats_text += f'Group 1: μx={mean1_x:.1f}, μy={mean1_y:.1f}, σ={std1:.2f}\n'
stats_text += f'Group 2: μx={mean2_x:.1f}, μy={mean2_y:.1f}, σ={std2:.2f}\n'
stats_text += f'Group 3: μx={mean3_x:.1f}, μy={mean3_y:.1f}, σ={std3:.2f}\n\n'
stats_text += f'Dataset Details:\n'
stats_text += f'Shared samples: {shared_samples}\n'
stats_text += f'Unique samples per group: {unique_samples}\n'
stats_text += f'Total per group: {total_samples}'

plt.text(0.98, 0.02, stats_text,
         transform=plt.gca().transAxes, fontsize=9, verticalalignment='bottom',
         horizontalalignment='right',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

plt.tight_layout()

# Save the figure
plt.savefig('gaussian_3groups.png', dpi=300, bbox_inches='tight')
print("Graph saved as 'gaussian_3groups.png'")

# Show the plot
plt.show()

# Save all points to a CSV table
# Create a dataframe for each group
df1 = pd.DataFrame({
    'Group': 'Group 1',
    'Sample_Index': np.arange(len(group1_x)),
    'X_Coordinate': group1_x,
    'Y_Coordinate': group1_y
})

df2 = pd.DataFrame({
    'Group': 'Group 2',
    'Sample_Index': np.arange(len(group2_x)),
    'X_Coordinate': group2_x,
    'Y_Coordinate': group2_y
})

df3 = pd.DataFrame({
    'Group': 'Group 3',
    'Sample_Index': np.arange(len(group3_x)),
    'X_Coordinate': group3_x,
    'Y_Coordinate': group3_y
})

# Combine all groups into one table
df_all = pd.concat([df1, df2, df3], ignore_index=True)

# Save to CSV
df_all.to_csv('gaussian_3groups_data.csv', index=False)
print("Data table saved as 'gaussian_3groups_data.csv'")

# Also save each group to separate CSV files
df1.to_csv('gaussian_group1_data.csv', index=False)
df2.to_csv('gaussian_group2_data.csv', index=False)
df3.to_csv('gaussian_group3_data.csv', index=False)
print("Individual group data saved as 'gaussian_group1_data.csv', 'gaussian_group2_data.csv', 'gaussian_group3_data.csv'")

# Print statistics
print("\n=== Statistics ===")
print(f"Group 1: mean_x={np.mean(group1_x):.2f}, mean_y={np.mean(group1_y):.2f}, std_x={np.std(group1_x):.2f}, std_y={np.std(group1_y):.2f}")
print(f"Group 2: mean_x={np.mean(group2_x):.2f}, mean_y={np.mean(group2_y):.2f}, std_x={np.std(group2_x):.2f}, std_y={np.std(group2_y):.2f}")
print(f"Group 3: mean_x={np.mean(group3_x):.2f}, mean_y={np.mean(group3_y):.2f}, std_x={np.std(group3_x):.2f}, std_y={np.std(group3_y):.2f}")

# Display first few rows of the combined table
print("\n=== Sample of Combined Data Table ===")
print(df_all.head(10))
