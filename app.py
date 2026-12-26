import random
import matplotlib.pyplot as plt

rolls=[]

for i in range (10000):
    die1=random.randint(1,6)
    die2=random.randint(1,6)
    roll=die1+die2
    rolls.append(roll)



print(rolls)
print(max(rolls))
print(min(rolls))


plt.hist(rolls, bins=range(2,14), align='left', edgecolor='black')

plt.title('Histogram of Dice Rolls')
plt.xlabel('Sum of two dice')
plt.ylabel('Frequency')
plt.show()