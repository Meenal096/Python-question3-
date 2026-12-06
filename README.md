
# Sales Visualization using Matplotlib and Seaborn

## Aim
To create a Python program that analyzes sales data and visualizes it using Matplotlib and Seaborn.

## Problem Statement
Write a Python program that accepts sales records containing labels and sales values, stores the data in a Pandas DataFrame, and generates visualizations.

The program performs the following operations:
- Calculates total sales.
- Identifies the label with the highest sales.
- Creates a line chart using Matplotlib.
- Creates a bar chart using Seaborn.
- Saves both charts as PNG files.
- Displays sales values with exactly two decimal places.
- If multiple labels have the same highest sales, selects the first one entered.

## Requirements
- Python 3
- Pandas
- Matplotlib
- Seaborn

## Files Included
- `q3.py` - Main Python program.
- `sales_line.png` - Matplotlib line chart.
- `sales_bar.png` - Seaborn bar chart.

## How the Program Works
1. Reads the number of sales records.
2. Accepts labels and their corresponding sales values.
3. Creates a Pandas DataFrame.
4. Calculates the total sales.
5. Finds the highest sales value and its label.
6. Generates and saves a line chart.
7. Generates and saves a bar chart.
8. Displays the results with two decimal places.

## Sample Input/Output

### Sample 1: Equal Highest Sales

**Input:**
```text
4
North 120.50
South 200.75
East 200.75
West 80.00
```

**Output:**
```text
Total Sales: 602.00
Highest Sales Label: South
Highest Sales Value: 200.75
```

### Sample 2: Different Sales Values

**Input:**
```text
3
Jan 0
Feb 150
Mar 75
```

**Output:**
```text
Total Sales: 225.00
Highest Sales Label: Feb
Highest Sales Value: 150.00
```

### Sample 3: Two Sales Records

**Input:**
```text
2
A 10
B 25.50
```

**Output:**
```text
Total Sales: 35.50
Highest Sales Label: B
Highest Sales Value: 25.50
```

## Installation

Install the required libraries:

```bash
pip install pandas matplotlib seaborn
```

## How to Run

```bash
python q3.py
```

## Output Charts

### Sales Line Chart
Generated using Matplotlib and saved as `sales_line.png`.

### Sales Bar Chart
Generated using Seaborn and saved as `sales_bar.png`.

## Conclusion
The program successfully analyzes sales records, calculates total sales, identifies the highest-selling label, and generates line and bar chart visualizations using Python libraries.
