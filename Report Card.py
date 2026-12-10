
name = input("Student name: ")
m = int(input("Maths: "))
s = int(input("Science: "))
e = int(input("English: "))
 
marks = {"maths": m, "science": s,
         "english": e}
report = {"name": name, "marks": marks}
 
print("===== REPORT CARD =====")
print("Name :", report["name"])
print("Marks:", report["marks"])
 


total = sum(marks.values())
average = round(total / len(marks), 1)
bestmark = max(marks.values())

print("Total Marks:", total)
print("Average Marks:", average)
print("Best Marks:", bestmark)