import pandas as pd
student_details={
    "name":["sohail","waseem","altamsh","azad"],
    "age":[20,23,21,20],
    "city":["kolkata", "arariya","sitamarhi","madhubani"],
    "grade":[405,445,420,436]
    }
obj=pd.DataFrame(student_details)
print(obj)
print(obj.head(1))
print(obj.tail(1))
print(obj.shape)
print(obj.columns)
print(obj.index)
print(obj.info())
print(obj.describe)
print(obj.dtypes)
print(obj.sample())
print(obj.nunique())
print(obj.count())
print(obj.isnull().sum())
print(obj.duplicated())




import pandas as pd

student_details={
    "name":["sohail","waseem","altamsh","azad"],
    "age":[20,23,21,20],
    "city":["kolkata", "arariya","sitamarhi","madhubani"],
    "grade":[405,445,420,436]
    }
obj=pd.DataFrame(student_details)
print("Sample Dataframe")
print(obj)
print("discriptive statistics")
print(obj.describe())
print('shape',obj.shape)
print(obj.columns)
x=obj["name"]
print(x)
Y=obj[['age','city']]
print(Y)
Z=obj[obj['age']>20]
print(Z)
#multiiple conditions (AND)
multi=obj[(obj['age'] > 20) &(obj['city']=='kolkata')]
print(multi)
#multiple or method 
print("or method")
sohail=obj[(obj["age"]>20) |(obj["city"]=='sitamarhi')]
print(sohail)