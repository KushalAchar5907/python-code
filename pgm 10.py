import pandas as pd
import matplotlib.pyplot as plt
data_set = pd.read_csv(r"C:\Users\Salary.csv")
x = data_set.iloc[:, :-1].values
y = data_set.iloc[:, 1].values
from sklearn.linear_model import LinearRegression
lin_regs = LinearRegression()
lin_regs.fit(x, y)
from sklearn.preprocessing import PolynomialFeatures
poly_regs = PolynomialFeatures(degree=2)
x_poly = poly_regs.fit_transform(x)
lin_reg_2 = LinearRegression()
lin_reg_2.fit(x_poly, y)
plt.scatter(x, y, color="blue")
plt.plot(x, lin_regs.predict(x), color="red")
plt.title("Bluff detection model (Linear Regression)")
plt.xlabel("Position Levels")
plt.ylabel("Salary")
plt.show()
plt.scatter(x, y, color="green")
plt.plot(x, lin_reg_2.predict(x_poly), color="black")
plt.title("Bluff detection model (Polynomial Regression)")
plt.xlabel("Position Levels")
plt.ylabel("Salary")
plt.show()