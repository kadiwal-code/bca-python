def add_numbers(*numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total
def show_details(**details):
    for key in details:
        print(key + ":", details[key])
print("Sum:", add_numbers(10, 20, 30))
show_details(name="Asha", course="BCA")
