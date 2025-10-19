import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

# Parameters for each group
# Group 1: mean=0, std=1
mean1, std1 = 0, 1
# Group 2: mean=5, std=1.5
mean2, std2 = 5, 1.5
# Group 3: mean=10, std=2
mean3, std3 = 10, 2

# Number of samples
total_samples = 2000
shared_samples = 667
unique_samples = total_samples - shared_samples

# Generate shared samples (will be added to all groups)
# Using a middle range so they overlap with all groups
shared_data = np.random.normal(loc=5, scale=3, size=shared_samples)

# Generate unique samples for each group
group1_unique = np.random.normal(loc=mean1, scale=std1, size=unique_samples)
group2_unique = np.random.normal(loc=mean2, scale=std2, size=unique_samples)
group3_unique = np.random.normal(loc=mean3, scale=std3, size=unique_samples)

# Combine shared and unique samples for each group
group1 = np.concatenate([shared_data, group1_unique])
group2 = np.concatenate([shared_data, group2_unique])
group3 = np.concatenate([shared_data, group3_unique])

# Shuffle each group to mix shared and unique samples
np.random.shuffle(group1)
np.random.shuffle(group2)
np.random.shuffle(group3)

# Create y-coordinates for scatter plot (just indices)
y1 = np.arange(len(group1))
y2 = np.arange(len(group2))
y3 = np.arange(len(group3))

# Create the visualization
plt.figure(figsize=(14, 10))

# Plot scatter plots showing x,y coordinates of each point
plt.scatter(group1, y1, alpha=0.5, color='blue', s=10, label=f'Group 1 (μ={mean1}, σ={std1})')
plt.scatter(group2, y2, alpha=0.5, color='red', s=10, label=f'Group 2 (μ={mean2}, σ={std2})')
plt.scatter(group3, y3, alpha=0.5, color='green', s=10, label=f'Group 3 (μ={mean3}, σ={std3})')

# Add labels and title
plt.xlabel('Value (X)', fontsize=12)
plt.ylabel('Sample Index (Y)', fontsize=12)
plt.title('Three Gaussian Distributions - Scatter Plot with 667 Shared Samples', fontsize=14, fontweight='bold')
plt.legend(loc='upper right', fontsize=11)
plt.grid(True, alpha=0.3)

# Add text annotation about shared samples
plt.text(0.02, 0.98, f'Shared samples: {shared_samples}\nUnique samples per group: {unique_samples}\nTotal per group: {total_samples}',
         transform=plt.gca().transAxes, fontsize=10, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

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
    'Sample_Index': y1,
    'X_Value': group1
})

df2 = pd.DataFrame({
    'Group': 'Group 2',
    'Sample_Index': y2,
    'X_Value': group2
})

df3 = pd.DataFrame({
    'Group': 'Group 3',
    'Sample_Index': y3,
    'X_Value': group3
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
print(f"Group 1: mean={np.mean(group1):.2f}, std={np.std(group1):.2f}")
print(f"Group 2: mean={np.mean(group2):.2f}, std={np.std(group2):.2f}")
print(f"Group 3: mean={np.mean(group3):.2f}, std={np.std(group3):.2f}")

# Display first few rows of the combined table
print("\n=== Sample of Combined Data Table ===")
print(df_all.head(10))
