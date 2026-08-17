import pandas as pd
student_details={

    "name":["sohail","waseem","altamsh","azad"],
    "age":[20,23,21,20],
    "city":["kolkata", "arariya","sitamarhi","madhubani"],
    "grade":[405,445,420,436],
    "college":["sandip university", "IIT BOMBAY", "IIT JAMSHAIDPUR", "ITI KHARAGPUR"]
    
    }

df=pd.DataFrame(student_details)
print('sample data')
print(df)

#adding new column
df["student_id"]=['41001','41011','41041','41025']
print('adding new column by without location(insert)')
print(df)

#adding new column by insert method 
df.insert(2 ,'student_course', ['AI&ML', 'BCA', 'CSE','MCA'])
print('adding new column by insert')
print(df)

#updating values
#.loc[]
#df.loc[row_index,"column name"]=new_value
df.loc[1,"grade"]=450
print(" waseem's grade updated")
print(df)

#updating  multiple values 
df["grade"] =df["grade"]*1.01 #increment sallary 1%
print(df)

#drop columns
df.drop(columns=['student_course'],inplace=True)
print(df)