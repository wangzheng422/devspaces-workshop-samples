from decimal import Decimal, ROUND_HALF_UP


def settle(fare, adjustment):
    gross = Decimal(fare) + Decimal(adjustment)
    return gross.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


print("DS-07", settle("129.99", "0.015"))
print("DS-07-R", settle("-130", "-0.005"))
