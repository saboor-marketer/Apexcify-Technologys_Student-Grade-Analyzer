import pandas as pd
import numpy as np

def analyze_student_grades(csv_file_path):
    """
    Analyze student grades from a CSV file.
    
    Args:
        csv_file_path (str): Path to the CSV file containing student grades
        
    Returns:
        dict: Analysis results including averages and top student
    """
    try:
        # Load the CSV file
        print(f"Loading data from: {csv_file_path}")
        df = pd.read_csv(csv_file_path)
        
        # Display the original data
        print("\n[DATA] Original Student Data:")
        print(df.to_string(index=False))
        
        # Calculate average score for each student
        subject_columns = ['Math', 'English', 'Science']
        df['Average'] = df[subject_columns].mean(axis=1)
        
        # Round averages to 2 decimal places for better display
        df['Average'] = df['Average'].round(2)
        
        # Display data with averages
        print("\n[ANALYSIS] Student Data with Averages:")
        print(df.to_string(index=False))
        
        # Find the student with the highest average
        max_avg_idx = df['Average'].idxmax()
        top_student = df.loc[max_avg_idx]
        
        # Calculate overall class statistics
        class_average = df['Average'].mean()
        highest_average = df['Average'].max()
        lowest_average = df['Average'].min()
        
        # Display results
        print(f"\n[TOP PERFORMER]")
        print(f"Student: {top_student['Name']}")
        print(f"Average Score: {top_student['Average']}")
        print(f"Math: {top_student['Math']}, English: {top_student['English']}, Science: {top_student['Science']}")
        
        print(f"\n[CLASS STATISTICS]")
        print(f"Class Average: {class_average:.2f}")
        print(f"Highest Average: {highest_average}")
        print(f"Lowest Average: {lowest_average}")
        
        # Find top 3 students
        top_3 = df.nlargest(3, 'Average')
        print(f"\n[TOP 3 STUDENTS]")
        for i, (idx, student) in enumerate(top_3.iterrows(), 1):
            print(f"{i}. {student['Name']} - Average: {student['Average']}")
        
        # Subject-wise analysis
        print(f"\n[SUBJECT-WISE CLASS AVERAGES]")
        for subject in subject_columns:
            subject_avg = df[subject].mean()
            print(f"{subject}: {subject_avg:.2f}")
        
        return {
            'dataframe': df,
            'top_student': top_student,
            'class_average': class_average,
            'highest_average': highest_average,
            'lowest_average': lowest_average,
            'top_3': top_3
        }
        
    except FileNotFoundError:
        print(f"[ERROR] File '{csv_file_path}' not found.")
        return None
    except KeyError as e:
        print(f"[ERROR] Missing column {e}. Please ensure your CSV has 'Name', 'Math', 'English', and 'Science' columns.")
        return None
    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return None

def create_sample_data(file_path):
    """Create a sample CSV file with student grades for demonstration."""
    sample_data = {
        'Name': ['Alice Johnson', 'Bob Smith', 'Charlie Brown', 'Diana Prince', 'Eve Wilson', 
                'Frank Miller', 'Grace Lee', 'Henry Davis', 'Ivy Chen', 'Jack Taylor'],
        'Math': [92, 78, 85, 96, 73, 88, 91, 82, 94, 76],
        'English': [88, 82, 79, 93, 85, 76, 89, 87, 90, 81],
        'Science': [95, 74, 88, 91, 79, 92, 86, 85, 97, 83]
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv(file_path, index=False)
    print(f"[SUCCESS] Sample data created at: {file_path}")
    return df

if __name__ == "__main__":
    # File path for the CSV
    csv_file = "student_grades.csv"
    
    print("STUDENT GRADE ANALYZER")
    print("=" * 50)
    
    # Create sample data if file doesn't exist
    try:
        pd.read_csv(csv_file)
        print(f"Using existing file: {csv_file}")
    except FileNotFoundError:
        print(f"Creating sample data file: {csv_file}")
        create_sample_data(csv_file)
    
    # Analyze the grades
    results = analyze_student_grades(csv_file)
    
    if results:
        print("\n[SUCCESS] Analysis completed successfully!")
        
        # Optional: Save results to a new CSV file
        output_file = "student_grades_with_averages.csv"
        results['dataframe'].to_csv(output_file, index=False)
        print(f"[OUTPUT] Results saved to: {output_file}")
