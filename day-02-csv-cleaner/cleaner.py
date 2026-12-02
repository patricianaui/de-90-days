import csv

clean_rows = []
quarantine_rows = []

with open("raw_sales.csv", mode="r", encoding="utf-8") as infile:
    reader = csv.DictReader(infile)

    for row in reader:
        # TODO 1: Grab order_id, customer_name, and product from `row`.
        # Use .strip() on all three, and .title() on customer_name.
        order_id = (row.get("order_id") or "").strip()
        customer = (row.get("customer_name") or "").strip().title()
        product = (row.get("product") or "").strip()
        quantity = (row.get("quantity") or "").strip()
        unit_price = (row.get("unit_price") or "").strip()
        
        # TODO 2: Check if order_id, customer, or product is empty.
        # If any are empty: set row["error_reason"] = "Missing text field",
        # append `row` to quarantine_rows, and `continue` to the next row.
        if not order_id and customer and product:
            row["error_reason"] = "Missing text field"
            quarantine_rows.append(row)
            continue

        # TODO 3: Convert quantity to int() and unit_price to float() inside try/except.
        # In the except block: set row["error_reason"] = "Invalid number",
        # append `row` to quarantine_rows, and `continue`.
        try:
            qty = int(quantity)
            price = float(unit_price)
        except ValueError:
            row["error_reason"] = "Invalid number"
            quarantine_rows.append(row)
            continue

        # TODO 4: Check if qty <= 0 or price <= 0.
        # If so: set row["error_reason"] = "Non-positive value",
        # append `row` to quarantine_rows, and `continue`.
        if qty <= 0 or price <= 0:
            row["error_reason"] = "Non-positive value"
            quarantine_rows.append(row)
            continue


        # TODO 5: The row passed all checks! Append a dictionary to `clean_rows`
        # with keys: order_id, customer_name, product, quantity, unit_price, total_amount
        clean_rows.append(
            {
                "order_id": order_id,
                "customer_name": customer,
                "product": product,
                "quantity": qty,
                "unit_price": price,
                "total_amount": round(qty * price, 2),
            }
        )

# Write clean rows
with open("clean_sales.csv", mode="w", encoding="utf-8", newline="") as outfile:
    clean_cols = [
        "order_id",
        "customer_name",
        "product",
        "quantity",
        "unit_price",
        "total_amount",
    ]
    writer = csv.DictWriter(outfile, fieldnames=clean_cols)
    writer.writeheader()
    writer.writerows(clean_rows)

# Write quarantine rows
with open(
    "quarantine_sales.csv", mode="w", encoding="utf-8", newline=""
) as qfile:
    quarantine_cols = [
        "order_id",
        "customer_name",
        "product",
        "quantity",
        "unit_price",
        "error_reason",
    ]
    writer = csv.DictWriter(qfile, fieldnames=quarantine_cols)
    writer.writeheader()
    writer.writerows(quarantine_rows)

print(f"Done! Clean: {len(clean_rows)} | Quarantined: {len(quarantine_rows)}")