import matplotlib.pyplot as plt


students = [
    "Youssef", "Amira", "Mehdi", "Salma", "Karim",
    "Ines", "Rami", "Nour", "Oussama", "Meriem",
    "Tarek", "Safa", "Bilel", "Kenza", "Firas",
    "Rania", "Hamza", "Lina", "Skander", "Yasmine",
]

marks = [
    85, 72, 91, 64, 78,
    95, 58, 82, 88, 74,
    69, 93, 80, 76, 84,
    62, 90, 77, 86, 71,
]

hours_studied = [
    12, 8, 16, 5, 10,
    19, 4, 11, 14, 9,
    7, 17, 11, 9, 13,
    6, 15, 10, 12, 8,
]

sizes=[(m-50) * 8 for m in marks]


plt.scatter(hours_studied,marks, color="blue" ,label="Students", s=sizes )


for name,h,m in zip(students,hours_studied,marks):
    plt.annotate(name,(h,m),textcoords="offset pixels", xytext=(0,10), ha='center')


    
plt.xlabel("Hours studied")
plt.ylabel("Marks")
plt.title("Study Hours vs. Scores")
plt.legend(title="Legend")

plt.show() 