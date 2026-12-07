mport requests
 
def get_exchange_rates(base_currency):
    url = f"https://open.er-api.com/v6/latest/{base_currency}"
 
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
 
        data = response.json()
 
        if data["result"] == "success":
            return data["rates"]
 
        print("API error:", data.get("error"))
        return None
 
    except requests.RequestException as e:
        print("Network error:", e)
        return None


def currency_converter():
 
    print("\n========== UNIVERSAL CURRENCY CONVERTER ==========")
 
    amount = float(input("Enter amount: "))
 
    from_currency = input("From currency (e.g. USD): ").upper()
    to_currency = input("To currency (e.g. INR): ").upper()
 
    rates = get_exchange_rates(from_currency)
 
    if rates is None:
        return
 
    if to_currency not in rates:
        print("Target currency is not supported.")
        return
 
    exchange_rate = rates[to_currency]
    converted_amount = amount * exchange_rate
 
    print("\n========== CONVERSION RESULT ==========")
    print(f"Amount: {amount:,.2f} {from_currency}")
    print(f"Exchange Rate: 1 {from_currency} = {exchange_rate} {to_currency}")
    print(f"Converted Amount: {converted_amount:,.2f} {to_currency}")


if __name__ == "__main__":
    currency_converter()
