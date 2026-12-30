def display(items):
    for position, item in enumerate(items, start=1):
        print(f"{position}. {item}")


subjects = ["Python", "Database", "Statistics"]
display(subjects)
