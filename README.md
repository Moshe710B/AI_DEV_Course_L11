# Gaussian Distribution - 3 Groups Visualization

This project generates and visualizes three 2D Gaussian (normal) distributions with shared samples, demonstrating overlap between different statistical groups in a 2D coordinate space.

![Gaussian 3 Groups Visualization](gaussian_3groups.png)

## Overview

The code creates three groups of 2D normally distributed data points, where each group has:
- **2000 total samples** (6000 total across all groups)
- **667 shared samples** (identical across all 3 groups)
- **1333 unique samples** (specific to each group)
- **Different center positions** in 2D space
- **Same standard deviation** for all groups (σ=1.5)

Each point has both X and Y coordinates that follow a Gaussian distribution, creating distinct clusters in 2D space.

## Features

- Generates three 2D Gaussian distributions with different center positions
- Creates a scatter plot visualization showing all data points in 2D space
- Color-codes each group for easy identification
- Marks the center of each cluster with a large "X" marker
- Saves visualization as a high-resolution PNG image
- Exports all data points (X, Y coordinates) to CSV files for further analysis
- Displays statistical summary of each group (mean and std for both X and Y)

## Requirements

Install the required Python packages:

```bash
pip install numpy matplotlib pandas
```

## Usage

Run the script:

```bash
python gaussian_3groups.py
```

## Group Parameters

| Group | Color | Center Position (μx, μy) | Standard Deviation (σ) |
|-------|-------|--------------------------|------------------------|
| Group 1 | Blue | (-2, -2) | 1.5 |
| Group 2 | Red | (2, 2) | 1.5 |
| Group 3 | Green | (5, -2) | 1.5 |

## Output Files

### 1. Visualization
- **`gaussian_3groups.png`** - Scatter plot showing all three groups with different colors

### 2. Data Tables (CSV)
- **`gaussian_3groups_data.csv`** - Combined table with all 6000 points from all groups
- **`gaussian_group1_data.csv`** - Group 1 data only (2000 points)
- **`gaussian_group2_data.csv`** - Group 2 data only (2000 points)
- **`gaussian_group3_data.csv`** - Group 3 data only (2000 points)

### CSV Table Structure

Each CSV file contains the following columns:

| Column | Description |
|--------|-------------|
| `Group` | Group identifier (Group 1, Group 2, or Group 3) |
| `Sample_Index` | Y-coordinate (sample index from 0-1999) |
| `X_Value` | X-coordinate (the actual Gaussian-distributed value) |

## Visualization

The scatter plot displays:
- **X-axis**: The actual values from the Gaussian distribution
- **Y-axis**: Sample index (0 to 1999)
- **Colors**:
  - Blue = Group 1
  - Red = Group 2
  - Green = Group 3
- **Transparency**: Points have alpha=0.5 to show overlapping regions

## Key Concepts

### Gaussian (Normal) Distribution
A probability distribution that is symmetric around the mean, showing that data near the mean are more frequent than data far from the mean.

### Shared Samples
667 samples are identical across all three groups, creating overlap regions where all three distributions share common values. These shared samples are generated from a normal distribution with mean=5 and std=3 to ensure they overlap with all three groups.

### Statistical Properties
The script calculates and displays:
- Mean (average value)
- Standard deviation (measure of spread)

## Customization

You can modify the parameters in the script:

```python
# Change group parameters
mean1, std1 = 0, 1      # Group 1
mean2, std2 = 5, 1.5    # Group 2
mean3, std3 = 10, 2     # Group 3

# Change sample sizes
total_samples = 2000
shared_samples = 667

# Change colors
# In the scatter plot section, modify the color parameter:
# plt.scatter(..., color='blue', ...)
```

## Example Output

When you run the script, you'll see:
1. A scatter plot window displaying all three distributions
2. Console output showing:
   - Confirmation of saved files
   - Statistical summary (mean and std for each group)
   - Preview of the first 10 rows from the combined data table

```
Graph saved as 'gaussian_3groups.png'
Data table saved as 'gaussian_3groups_data.csv'
Individual group data saved as 'gaussian_group1_data.csv', 'gaussian_group2_data.csv', 'gaussian_group3_data.csv'

=== Statistics ===
Group 1: mean=2.31, std=2.84
Group 2: mean=4.86, std=2.68
Group 3: mean=8.42, std=3.47

=== Sample of Combined Data Table ===
      Group  Sample_Index   X_Value
0   Group 1             0  5.234567
1   Group 1             1  1.234567
...
```

## Use Cases

This visualization is useful for:
- Understanding Gaussian distributions
- Demonstrating data overlap between groups
- Teaching statistical concepts
- Machine learning classification problems
- Data analysis and pattern recognition

## License

This project is open source and available for educational purposes.

## Author

Created for AI DEV Course - Deep Learning and Gaussian Distributions
