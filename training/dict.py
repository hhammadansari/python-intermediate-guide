students = {
    "Abhishek" : 79,
    "Hammad" : 94,
    "Elloit" : 81,
    "Skyler" : 97,
    "Jesse" : 62,
}

print(students,"\n")

for student in students:
    marks = students[student]
    if marks >= 80:
        print(student)

items = list(students.items())

print("\n",len(items))

print("\n",items)

for i in range(len(items)):
    for j in range(i + 1, len(items)):
        if items[i][1] > items[j][1]:
            items[i], items[j] = items[j], items[i]

sorted_dict = dict(items)
print("\nSorted Dict:\n", sorted_dict)