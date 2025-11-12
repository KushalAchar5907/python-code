import pandas as pd  
import matplotlib.pyplot as plt
data=pd.read_csv(r'C:\Users\iris.csv')
df=pd.DataFrame(data)
df.columns=['sepal.length','sepal.width','petal.length','petal.width','variety']
print(df.head())
from pandas.api.types import is_numeric_dtype
for col in df.columns:
    if is_numeric_dtype(df[col]):
        print('%s'%(col))
        print('\t Mean=%.3f'%df[col].mean())
        print('\t Standard deviation=%.3f'%df[col].std())
        print('\t Minimum=%.3f'%df[col].min())
        print('\t Maximum=%.3f'%df[col].max())
        numeric_columns=df.select_dtypes(include='number').columns
        covariance_series=df[numeric_columns].cov()[col]
        for covariate,value in covariance_series.items():
            print(f'{covariate}:{value:.2f}')
data['sepal.length'].hist(bins=8)
data.boxplot()
plt.show()  
plt.show()


