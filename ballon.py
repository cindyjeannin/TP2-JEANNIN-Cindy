import csv
from matplotlib import pyplot as plt
a=[]
with open('Donnees.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        a.append(row)
b=[]
for i in range(1,len(a)):
    x,y,z=a[i][0].split(':')
    b.append(int(x)+int(y)/60+float(z)/3600)
altitude=[float(a[i][3]) for i in range(1,len(a))]
temperature_interieur=[float(a[i][5]) for i in range(1,len(a))]
temperature_exterieur=[float(a[i][6]) for i in range(1,len(a))]
pression=[float(a[i][8]) for i in range(1,len(a))]
c=altitude.index(max(altitude))
print("altitude maximale: ",max(altitude),"m à",a[c+1][0])

plt.plot(b,temperature_interieur,label='temperature interieure')
plt.plot(b,temperature_exterieur,label='temperature exterieure')
plt.title("temperature interieures et exterieures")
plt.ylabel('°C')
plt.xlabel('h')
plt.legend()
plt.show()

plt.plot(altitude,temperature_exterieur)
plt.title("temperature en fonction de l'altitude")
plt.ylabel('°C')
plt.xlabel('m')
plt.show()

plt.plot(altitude,pression)
plt.title("pression en fonction de l'altitude")
plt.ylabel('hPa')
plt.xlabel('m')
plt.show()
