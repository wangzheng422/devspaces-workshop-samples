"""Read the two local synthetic records and compare decimal totals."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import csv,json
def compute(rows):
    return {order:str((Decimal(base)+Decimal(change)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)) for order,base,change in rows}
def run():
    result=compute(csv.reader(Path(__file__).with_name('orders.csv').read_text().splitlines()))
    if result!={'DS-07':'130.01','DS-07-R':'-130.01'}:raise ValueError('Unexpected synthetic order result')
    print(json.dumps(result,sort_keys=True))
    return result
if __name__=='__main__':run()
