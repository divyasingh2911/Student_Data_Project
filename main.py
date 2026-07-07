from src.load_data import load_dataset
from src.clean_data import clean_dataset
from src.transform import transform_data
from src.analyze import analyze_data
from src.report import generate_reports

# Load Data
df = load_dataset("data/student_dataset_v2.csv")

# Clean Data
df = clean_dataset(df)

# Transform Data
df = transform_data(df)

# Analyze Data
analyze_data(df)

# Generate Reports
generate_reports(df)

print("\nProject Completed Successfully.")