def format_rupiah(amount):
    amount = round(float(amount), 2)
    if amount.is_integer():
        return "Rp" + f"{int(amount):,}".replace(",", ".")
    return "Rp" + f"{amount:,.2f}".replace(",", ".")