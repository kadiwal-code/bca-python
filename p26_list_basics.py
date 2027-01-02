subjects = ["Python", "Database", "English"]
print("Full list:", subjects)
print("First:", subjects[0])
print("Last:", subjects[-1])
print("First two:", subjects[0:2])
subjects[2] = "Statistics"
print("Updated:", subjects)
subjects.append("Operating System")
print("After append:", subjects)
subjects.remove("Database")
print("After remove:", subjects)
print("Length:", len(subjects))
