
#DataFrame1
import pandas as pd
student=({
"student name":["sohail","waseem","azad","farhan"],
"subject":["TOC","OS","DL","TOCE"],
"student id":[1,2,3,4],
"student marks":[408,412,416,420] })


df1=pd.DataFrame(student)
print(df1)

#DataFrame2 M 
student2=({
"subject":["TOC","OS","DL","TOCE"],
"student id":[1,2,5,4]
})
df2=pd.DataFrame(student2)
print("inner join")
result=pd.merge(df1,df2,on="student id",how="inner")
print("left join")
result=pd.merge(df1,df2,on="student id",how="left")
print("right join")
result=pd.merge(df1,df2,on="student id",how="right")
print("outer join")
result=pd.merge(df1,df2,on="student id",how="outer")
print(result)
