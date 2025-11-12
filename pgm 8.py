import pandas as pd
dataset = pd.read_csv(r"C:\Users\Salary.csv")
x = dataset.iloc[:, :-1].values
y = dataset.iloc[:,1].values
print(x)
print(y)
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=1/3, random_state=0)
from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
x__pred = regressor.predict(X_train)
import matplotlib.pyplot as plt
plt.scatter(X_train, y_train, color='green')
plt.plot(X_train, x__pred, color='red')
plt.title('Salary vs Experience (Train Dataset)')
plt.xlabel('Years of Experience')
plt.ylabel('Salary (In Rupees)')
plt.show()
plt.scatter(X_test, y_test, color='blue')
plt.plot(X_train, x__pred, color='red')
plt.title('Salary vs Experience (Test Dataset)')
plt.xlabel('Years of Experience')
plt.ylabel('Salary (In Rupees)')
plt.show()
