def calculate_salary(basic):
    da = basic * 10 / 100
    hra = basic * 5 / 100
    pf = basic * 12 / 100
    net = basic + da + hra - pf
    return da, hra, pf, net
