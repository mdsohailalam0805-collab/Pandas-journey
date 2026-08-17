import pandas as pd
student_details={

    "name":["sohail","waseem","altamsh","azad"],
    "PRN":[41001,41011,41041,31030],
    "age":[20,23,21,22],
    "city":["kolkata", "arariya","sitamarhi","madhubani"],
    "grade":[405,445,420,434],
    "college":["sandip university", "IIT BOMBAY", "IIT JAMSHAIDPUR", "sandip collge"]
    
    }

df=pd.DataFrame(student_details)
print(df)
#sort by single column
df.sort_values(by="age",ascending=False, inplace=True)
print("sorting method")
print(df)

#sort by multiple columns
df.sort_values(by=["age","grade"], ascending=[False,False], inplace=True )
print(df)

#aggregation method
aggregation=df[["grade","age"]].agg(["sum","mean" ])
print(aggregation)

#groupby + aggregation
group=df.groupby("city")["grade"].mean()
print(group)

group=df.groupby("city")["age"].mean()
print(group)