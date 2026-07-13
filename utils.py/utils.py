def get_currency_name(note):

    currency = {
        "10": "Ten",
        "20": "Twenty",
        "50": "Fifty",
        "100": "One Hundred",
        "200": "Two Hundred",
        "500": "Five Hundred",
        "2000": "Two Thousand"
    }

    return currency.get(note, note)