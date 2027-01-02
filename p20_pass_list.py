def show_items(items):
    position = 1
    for item in items:
        print(str(position) + ".", item)
        position = position + 1
subjects = ["Python", "Database", "Statistics"]
show_items(subjects)
