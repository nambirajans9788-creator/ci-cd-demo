
import requests


def get_exchange_rates(base_currency):
    url = f"https://open.er-api.com/v6/latest/{base_currency}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("result") == "success":
            return data["rates"]

        print("API Error:", data.get("error"))
        return None

    except requests.RequestException as e:
        print("Network Error:", e)
        return None


def convert_amount(amount, rates, to_currency):

    if to_currency not in rates:
        raise ValueError("Target currency is not supported.")

    return amount * rates[to_currency]


def currency_converter():

    print("\n========== UNIVERSAL CURRENCY CONVERTER ==========")

    try:
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative.")
            return

        from_currency = input("From currency: ").strip().upper()
        to_currency = input("To currency: ").strip().upper()

        rates = get_exchange_rates(from_currency)

        if rates is None:
            return

        converted_amount = convert_amount(
            amount, rates, to_currency
        )

        exchange_rate = rates[to_currency]

        print("\n========== CONVERSION RESULT ==========")
        print(f"Amount: {amount:,.2f} {from_currency}")
        print(
            f"Exchange Rate: 1 {from_currency} = "
            f"{exchange_rate} {to_currency}"
        )
        print(
            f"Converted Amount: "
            f"{converted_amount:,.2f} {to_currency}"
        )

    except ValueError as e:
        print("Input Error:", e)


if __name__ == "__main__":
    currency_converter()

