def total_score(*scores):
    return sum(scores)


def show_details(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


print("Two scores:", total_score(20, 30))
print("Three scores:", total_score(20, 30, 40))
show_details(name="Asha", course="BCA")
