import pandas as pd

data ={

    "EmpID " : [101,102,103,104,105],
    "EmpName" :["hami","chinnu","navs","nandz","karima"],
    "Salary" :[25000,35000,45000,5000,69000]

}

df=pd.DataFrame(data)

print(df)

df.to_csv("emp.csv",index=False)

print("Dataset created successfully")


df=pd.read_csv("emp.csv")

new_record={
    "EmpID" : 106,
    "EmpName" : "hami",
    "Salary" : None
}

df.loc[len(df)]=new_record

df.to_csv("emp.csv",index=False)

print(df)
print("New employee record created successfully")


df=pd.read_csv("emp.csv")

df["Salary"] =df["Salary"].fillna(40000)

df.to_csv("emp.csv",index=False)
print("\nAfter filling missing values:")

print(df)

print("\nMissing values filled successfully")