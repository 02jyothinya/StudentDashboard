import matplotlib.pyplot as plt
students = ["Poornima","Rishi","Anu","Ravi"]
hours = [10,8,12,6]
#Create line plot
plt.plot(students,hours,color="red",linewidth=2,linestyle="--",marker="o")
plt.title("Students Study Hours")
plt.xlabel("Student Names")
plt.ylabel("Hours")
#Display chart
plt.show()