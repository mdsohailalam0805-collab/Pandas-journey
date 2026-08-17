import pandas as pd
record={
    "name":['sohail','waseem','altamsh'],
    "age":[20,23,21],
    "city":['sitamrhi','katihar','sitamrhi']
}
obj=pd.DataFrame(record)
print(obj)

#obj.to_csv('output.csv',index=False)
#obj.to_excel('output.xlsx')
#obj.to_json('output.json')


import pandas as pd
df=pd.read_excel("output.xlsx")
print(df)