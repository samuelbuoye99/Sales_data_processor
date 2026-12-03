from functools import reduce

def line_totals(sales):
    totals = map(lambda x: x["price"]*x["qty"], sales)
    return list(totals)

def expensive_sales(sales, min_total):
    expensive = filter(lambda x: (x["price"]*x["qty"]) >= min_total, sales)
    return list(expensive)

def grand_total(sales):
    totals = line_totals(sales)
    return reduce(lambda acc, x: acc + x, totals)

def apply_discount(sales, discount_fn):
    discount = map(lambda x: {"item": x["item"], "price": discount_fn(x["price"]), "qty": x["qty"]}, sales)
    return list(discount)