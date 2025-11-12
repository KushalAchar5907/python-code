import pandas as pd  
df=pd.read_csv(r"C:\Users\iris.csv")
data=pd.DataFrame(df) 
print(data[0:5])

