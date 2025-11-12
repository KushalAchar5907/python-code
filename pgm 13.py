import numpy as np  
import seaborn as sns  
import matplotlib.pyplot as plt  
from sklearn.metrics import confusion_matrix
actual = np.array(['dog', 'not dog', 'not dog', 'dog', 'dog', 'not dog'])
predicted = np.array(['not dog', 'dog', 'dog', 'not dog', 'dog', 'not dog'])
cm = confusion_matrix(actual, predicted, labels=['dog', 'not dog'])
sns.heatmap(cm, annot=True, fmt='g', xticklabels=['dog', 'not dog'], yticklabels=['dog', 'not dog'])
plt.xlabel('Predicted', fontsize=13)
plt.ylabel('Actual', fontsize=13)
plt.title('Confusion Matrix', fontsize=17)
plt.show() 
