import numpy as np  
import pandas as pd 
dict={
    'first score':[50,80,55,np.nan,45],
    'second score':[46,66,22,65,np.nan],
    'third score':[np.nan,78,54,34,77]

}
data=pd.DataFrame(dict)
print(data)
print('isnull method:',data.isnull())
print('notnull method:',data.notnull())
print('forward fill:',data.ffill())
print('backward fill:',data.bfill())
print('fillna method:',data.fillna(45))