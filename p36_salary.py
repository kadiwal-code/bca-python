from decimal import (
    Decimal, InvalidOperation,
)
from employee import DA, HRA, PF, ITAX
from employee import money


def main():
    raw = input("Basic salary: ")
    try:
        basic = Decimal(raw)
        if (
            not basic.is_finite()
            or basic < 0
        ):
            raise InvalidOperation
        basic = money(basic)
    except InvalidOperation:
        print("Use a valid salary.")
        return

    da = DA(basic)
    hra = HRA(basic)
    gross = basic + da + hra
    pf = PF(basic)
    tax = ITAX(gross)
    net = gross - pf - tax

    print(f"DA: {da:.2f}")
    print(f"HRA: {hra:.2f}")
    print(f"PF: {pf:.2f}")
    print(f"ITAX: {tax:.2f}")
    print(f"Gross salary: {gross:.2f}")
    print(f"Net salary: {net:.2f}")


main()
