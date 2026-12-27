# Currency Conversion Rates
rates = {
    "USD": 1.0,
    "INR": 83.0,
    "EUR": 0.92,
    "GBP": 0.79
}


def usd_to_inr(amount):
    return amount * rates["INR"]


def inr_to_usd(amount):
    return amount / rates["INR"]


def usd_to_eur(amount):
    return amount * rates["EUR"]


def eur_to_usd(amount):
    return amount / rates["EUR"]


def usd_to_gbp(amount):
    return amount * rates["GBP"]


def gbp_to_usd(amount):
    return amount / rates["GBP"]


print("===== CURRENCY CONVERTER =====")
print("1. USD to INR")
print("2. INR to USD")
print("3. USD to EUR")
print("4. EUR to USD")
print("5. USD to GBP")
print("6. GBP to USD")

choice = int(input("Enter Your Choice: "))
amount = float(input("Enter Amount: "))

if amount < 0:
    print("Amount cannot be negative!")

elif choice == 1:
    result = usd_to_inr(amount)
    print("Converted Amount:", result, "INR")

elif choice == 2:
    result = inr_to_usd(amount)
    print("Converted Amount:", result, "USD")

elif choice == 3:
    result = usd_to_eur(amount)
    print("Converted Amount:", result, "EUR")

elif choice == 4:
    result = eur_to_usd(amount)
    print("Converted Amount:", result, "USD")

elif choice == 5:
    result = usd_to_gbp(amount)
    print("Converted Amount:", result, "GBP")

elif choice == 6:
    result = gbp_to_usd(amount)
    print("Converted Amount:", result, "USD")

else:
    print("Invalid Choice!")
