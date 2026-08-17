
import pandas as pd
student=({
"student name":["sohail","waseem","azad","farhan"],
"student id":[1,2,3,4],
})

df1=pd.DataFrame(student)

student2={
"student marks":["sohail",412,416,420],
"student prn":[41001,41011,31001,31022]
}
df2=pd.DataFrame(student2)
print("joining both data frame")
print(df1.join(df2))

print(" print specific column ")
df1=df1.set_index("student name")
df2=df2.set_index("student marks")
print(df1.join(df2))
result=pd.concat([df1,df2])
print("concatantion")
print(result)