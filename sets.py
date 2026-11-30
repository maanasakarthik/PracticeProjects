# Sets
student1_hobbies = {"reading", "painting", "cycling", "gaming"}
student2_hobbies = {"gaming", "swimming", "reading", "cooking"}

common_hobbies = student1_hobbies.intersection(student2_hobbies)
print("Common hobbies:", common_hobbies)

unique_hobbies = student1_hobbies.union(student2_hobbies)
print("All unique hobbies:", unique_hobbies)

onlystudent1 = student1_hobbies.difference(student2_hobbies)
print("Hobbies only Student 1 has:", onlystudent1)