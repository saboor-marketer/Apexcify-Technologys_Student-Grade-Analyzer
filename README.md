# Student Grade Analyzer

A Python application that analyzes student grades from a CSV file, calculates averages, and identifies top performers using Pandas.

## Features

- **Load CSV Data**: Reads student grades from a CSV file with Math, English, and Science scores
- **Calculate Averages**: Computes individual student averages across all subjects
- **Find Top Performer**: Identifies the student with the highest average score
- **Class Statistics**: Provides overall class performance metrics
- **Subject Analysis**: Shows average performance by subject
- **Export Results**: Saves analysis results to a new CSV file

## Requirements

- Python 3.7+
- pandas >= 1.5.0
- numpy >= 1.21.0

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start
Run the analyzer with the provided sample data:
```bash
python student_grade_analyzer.py
```

### Using Your Own Data
1. Create a CSV file with the following columns:
   - `Name`: Student name
   - `Math`: Math score
   - `English`: English score
   - `Science`: Science score

2. Update the `csv_file` variable in the script or modify the filename to match your CSV file.

### Sample CSV Format
```csv
Name,Math,English,Science
Alice Johnson,92,88,95
Bob Smith,78,82,74
Charlie Brown,85,79,88
```

## Output

The analyzer provides:

1. **Original Data Display**: Shows the raw student data
2. **Data with Averages**: Displays calculated averages for each student
3. **Top Performer**: Highlights the student with the highest average
4. **Class Statistics**: Shows class average, highest, and lowest scores
5. **Top 3 Students**: Lists the three best-performing students
6. **Subject Averages**: Displays average performance by subject
7. **Export File**: Creates `student_grades_with_averages.csv` with results

## Example Output

```
STUDENT GRADE ANALYZER
==================================================

[DATA] Original Student Data:
         Name  Math  English  Science
Alice Johnson    92       88       95
    Bob Smith    78       82       74
...

[TOP PERFORMER]
Student: Ivy Chen
Average Score: 93.67
Math: 94, English: 90, Science: 97

[CLASS STATISTICS]
Class Average: 85.83
Highest Average: 93.67
Lowest Average: 78.0
```

## Key Pandas Concepts Demonstrated

- **DataFrames**: Loading and manipulating tabular data
- **mean()**: Calculating averages across rows and columns
- **max()**: Finding maximum values
- **idxmax()**: Locating the index of maximum values
- **nlargest()**: Getting top N records
- **round()**: Rounding numerical values

## Files

- `student_grade_analyzer.py`: Main analysis script
- `student_grades.csv`: Sample input data
- `student_grades_with_averages.csv`: Output file with results
- `requirements.txt`: Python dependencies
- `README.md`: This documentation

## Error Handling

The script includes robust error handling for:
- Missing CSV files
- Incorrect column names
- Data format issues
- General exceptions

## Customization

You can easily modify the script to:
- Add more subjects
- Change grading criteria
- Include additional statistics
- Modify output formatting
- Add data validation

## License

This project is open source and available under the MIT License.
