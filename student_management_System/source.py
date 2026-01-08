import pandas as pd
import os
import matplotlib.pyplot as plt

Name=input("Name :")
rollNumber=int(input("Roll Number : "))
maths = int(input("Maths: "))
english = int(input("English: "))
science = int(input("Science: "))
social = int(input("Social: "))

avg = (maths + english + science + social) / 4

if avg > 65:
    result = "Pass"
else:
    result = "Fail"


new_data = {
    "Name" : [Name],
    "rollNumber" : [rollNumber],
    "Maths": [maths],
    "English": [english],
    "Science": [science],
    "Social": [social],
    "Average": [avg],
    "Result": [result]
}

df_new = pd.DataFrame(new_data)

file_name = "Student.xlsx"


if os.path.exists(file_name):
    df_old = pd.read_excel(file_name)
    df_final = pd.concat([df_old, df_new], ignore_index=True)
else:
    df_final = df_new

df_final.to_excel(file_name, index=False)

print("Data appended successfully")
print(df_final)


plt.figure()

plt.plot(df_final.index + 1, df_final["Average"], marker='o')

plt.xlabel("Student Number")
plt.ylabel("Average Marks")
plt.title("Average Marks of All Students")
plt.grid(True)

plt.show()
