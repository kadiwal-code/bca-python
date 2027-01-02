from employee import calculate_salary
basic = float(input("Enter the basic salary: "))
if basic < 0:
    print("Salary cannot be negative.")
else:
    da, hra, pf, net = calculate_salary(basic)
    print("Basic:", round(basic, 2))
    print("DA (10%):", round(da, 2))
    print("HRA (5%):", round(hra, 2))
    print("PF (12%):", round(pf, 2))
    print("Net salary:", round(net, 2))
