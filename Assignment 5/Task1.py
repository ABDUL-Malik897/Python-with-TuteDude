dict_sample = {
    "Alice": 25,
    "Bob": 30,
    "Charlie": 35,
    "David": 40,
    "Eve": 45,
}

a = str(input("Enter the student's name: "))

if a in dict_sample:
    print(f"{a}'s marks: { dict_sample[a]}")
else:
    print("Student not found.")