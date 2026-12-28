
import subprocess
import sys

print("\n================================")
print(" RETAIL BUSINESS ANALYTICS")
print("================================")


print("\nStep 1: Data Cleaning")
subprocess.run([sys.executable, "src/data_cleaning.py"], check=True)


print("\nStep 2: Data Analysis")
subprocess.run([sys.executable, "src/data_analysis.py"], check=True)


print("\nStep 3: Data Visualization")
subprocess.run([sys.executable, "src/visualization.py"], check=True)


print("\nStep 4: Sales Prediction")
subprocess.run([sys.executable, "src/prediction.py"], check=True)

print("\n================================")
print(" PROJECT COMPLETED SUCCESSFULLY")
print("================================")
