#Bar chart
import matplotlib.pyplot as plt
x = ['Grocery','Rent','Education of Children','Medicine','Fuel', 'Entertainment']
y = [4, 5, 5, 2, 2, 1]
plt.bar(x, y, color='green', edgecolor='blue',linewidth=2)
plt.title("Family Monthly plan")
plt.ylabel('Expenditure (in thousand rupees)')
plt.xlabel('Heads') 
plt.xticks(x, rotation=45)
plt.show()

#Histogram
import matplotlib.pyplot as plt
x=[22, 87, 5, 43, 56, 73, 55, 54, 11, 20, 51, 5, 79, 31, 27]
plt.hist(x, bins=[0,20,40,60,80,100], color='green', edgecolor='red', linestyle='-')
plt.title("Dataset")
plt.ylabel('Frequency')
plt.xlabel('Total Bill')
plt.show()

#pie chart
import matplotlib.pyplot as plt
cars=['AUDI','BMW','FORD','TESLA','JAGUAR']
data=[23,13,35,15,12]
explode=[0.1,0.5,0,0,0]
colors=("orange","cyan","yellow","grey","green")
plt.pie(data,labels=cars,explode=explode,autopct='%1.2f%%',colors=colors,shadow=True)
plt.show()

#Scattar plot
import matplotlib.pyplot as plt
price = [2.50, 1.23, 4.02, 3.25, 5.00, 4.40]
sales = [34, 62, 49, 22, 13, 19]
plt.scatter(price, sales, c='RED', s=60,marker='D', alpha=1)
plt.title("Dataset")
plt.ylabel('price')
plt.xlabel('sales')
plt.show()

#line graph
import matplotlib.pyplot as plt  
Q=["Q1","Q2","Q3","Q4"]
ssd=[200,230,350,400]
hdd=[250,240,320,250]
plt.plot(Q,ssd,'^-',color='green')
plt.plot(Q,hdd,'o-.b')
plt.xlabel("quarters in 2025")
plt.ylabel("sales units")
plt.title("ssd & hdd sales in store")
plt.legend(['ssd','hdd'])
plt.show()
