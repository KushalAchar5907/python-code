# Import necessary libraries
from sklearn import datasets  
import pandas as pd  
from sklearn.preprocessing import StandardScaler 
from sklearn.decomposition import PCA 
import seaborn as sns  
import matplotlib.pyplot as plt
#Load the Dataset
iris = datasets.load_iris()
df = pd.DataFrame(iris['data'], columns = iris['feature_names'])
df.head ()

#Standardize the features
scalar = StandardScaler() 
scaled_data = pd.DataFrame (scalar.fit_transform (df)) 
scaled_data

#Check the Co-relation between features without PCA
sns.heatmap (scaled_data.corr())

#  Applying PCA   Taking no. of Principal Components as 3
pca = PCA(n_components = 3)
pca.fit(scaled_data)
data_pca = pca.transform(scaled_data)
data_pca = pd.DataFrame(data_pca,columns=['PC1','PC2','PC3'])

#Checking Co-relation between features after PCA
sns.heatmap (data_pca.corr())
plt.show()
