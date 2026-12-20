import csv
from datetime import date
from pathlib import Path


def main():
    lines = []
    with open(Path(__file__).parent / "items.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            quantity = int(row["quantity"])
            price = float(row["price"])
            total = quantity * price
            lines.append((name, quantity, price, total))

    subtotal = 0
    for line in lines:
        subtotal += line[3]
    tax = subtotal * 0.14
    grand_total = subtotal + tax
    print(f"الإجمالي: {subtotal:.2f}  الضريبة: {tax:.2f}  الكلي: {grand_total:.2f}")
    today = date.today()
    file_name = f"invoice_{today}.txt"
    invoice_path = Path(__file__).parent / file_name

    print(invoice_path)

    invoice_text = f"فاتورة {today}\n\n"
    for name, qty, price, total in lines:
        invoice_text += f"{name} × {qty} = {total:.2f}\n"
    invoice_text += f"\nالإجمالي: {subtotal:.2f}\n"
    invoice_text += f"الضريبة: {tax:.2f}\n"
    invoice_text += f"الإجمالي الكلي: {grand_total:.2f}\n"
    invoice_path.write_text(invoice_text, encoding="utf-8")
    print("اتكتبت:", invoice_path.name)


if __name__ == "__main__":
    main()
