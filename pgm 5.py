#use map function 
students=[
    {"name":"john doe",
     "father name":"Robert doe",
     "address":"123 hall street"},
     {"name":"Rahul garg",
     "father name":"kamal garg",
     "address":"3-upper-street corner"},
     {"name":"Angela steven",
     "father name":"jabob steven",
     "address":"unknown"}
]
print(list(map(lambda student:student['name'],students)))
print(list(map(lambda student:student['address'],students)))




#use map and lambda function
import numpy as np
import pandas as pd  
tech={'Fees':[20000,25000,23000,np.nan,26000],
      'Duration':['30 days','50 days','30 days','35 days','40 days']}
df=pd.DataFrame(tech)
print(df)
df['Fees']=df['Fees'].map(lambda X:X==(X*10/100))
print(df)





#use reduce function
from functools import reduce
num=[2,4,6,8]
# Find largest element
max=reduce(lambda X,Y:X if X>Y else Y,num)
print(max)
# Find smallest element
min=reduce(lambda X,Y:X if X<Y else Y,num)
print(min)
    



