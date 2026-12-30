from decimal import (
    Decimal, ROUND_HALF_UP,
)


def money(amount):
    return amount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


def DA(basic):
    return money(basic * Decimal("0.10"))


def HRA(basic):
    return money(basic * Decimal("0.20"))


def PF(basic):
    return money(basic * Decimal("0.12"))


def ITAX(gross):
    return money(gross * Decimal("0.05"))
