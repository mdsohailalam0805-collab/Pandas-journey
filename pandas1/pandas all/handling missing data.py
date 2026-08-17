
#detect missing values
import pandas as pd
student_details={

    "name":["sohail","waseem","altamsh","azad"],
    "PRN":[41001,41011,41041,None],
    "age":[20,23,21,None],
    "city":["kolkata", "arariya","sitamarhi","madhubani"],
    "grade":[405,445,420,None],
    "college":["sandip university", "IIT BOMBAY", "IIT JAMSHAIDPUR", "sandip collge"]
    
    
    }

df=pd.DataFrame(student_details)
print(df)
print(df.isnull())
print(df.isnull().sum()) 

#handling missing values
print("drop missing values")
df.dropna(axis=0, inplace=True)
df.dropna(axis=1, inplace=True)
print(df)
print("fill missing value")
df.fillna(0,inplace=True)
print(df)

print("fill with mean values")
df[["age","PRN"]]=df[["age","PRN"]].fillna(df[["age","PRN"]].mean())
print(df)
print("Interpolation")
df[["age","PRN"]]=df[["age","PRN"]].interpolate()
print(df)