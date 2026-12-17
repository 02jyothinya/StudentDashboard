import pandas as pd
# Create employee dataset
data ={
    "EmpID": [101,102,103,104,105],
    "EmpName": ["Ravi","Priya","Kiran","Sita","Arun"],
    "Salary": [25000,35000,40000,30000,45000]
}
# Convert into DataFrame
df = pd.DataFrame(data)
# Display dataset
print(df)
# Save dataset into CSV file
df.to_csv( "emp1.csv",index=False)
print("Dataset created successfully")