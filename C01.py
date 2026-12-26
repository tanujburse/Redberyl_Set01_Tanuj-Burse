def summarize_orders(lines):
    totals = {}
    seen = []

    for line in lines:
        line_id = line["line_id"]

        if line_id not in seen:
            seen.append(line_id)

            order_id = line["order_id"]
            cost = line["qty"] * line["unit_cents"]

            if order_id in totals:
                totals[order_id] += cost
            else:
                totals[order_id] = cost

    return totals


def row(line_id, order_id, qty, unit_cents):
    return {
        "line_id": line_id,
        "order_id": order_id,
        "qty": qty,
        "unit_cents": unit_cents
    }


data = [
    row("L1", "O1", 2, 150),
    row("L2", "O2", 1, 400),
    row("L1", "O1", 2, 150),
    row("L3", "O1", 3, 100)
]

print(summarize_orders(data))

# Time complexity:: n = number of lines. Time O(n) average;
# space O(n) for the seen set and totals