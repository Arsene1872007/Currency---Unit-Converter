def currency_converting(conversion, num):
    if conversion == "1":
        # EUR-USD
        return num * 1.05
    elif conversion == "2":
        # USD-EUR
        return num / 1.05
    elif conversion == "3":
        # EUR-GBP
        return num * 0.83
    elif conversion == "4":
        # GBP-EUR
        return num / 0.83

    else:
        return "invalid choice"


def temperature_converting(conversion, num):
    # celsius to fahrenheit
    if conversion == "1":
        return (num * (9 / 5)) + 32
    # fahrenheit to celsius
    elif conversion == "2":
        return (num - 32) * (5 / 9)

    else:
        return "invalid choice"


def Distance_converting(conversion, num):
    # kilometres-miles
    if conversion == "1":
        return num / 1.609344
    # miles-kilometres
    elif conversion == "2":
        return num * 1.609344
    else:
        return "invalid choice"


def main():
    print("=" * 26)
    print("UNIVERSAL CONVERTER")
    print("=" * 26)
    print("1.Currency\n2.Temperature\n3.Distance")
    conversion_category =input("select a category: ").strip()
    if conversion_category in("1","2","3"):
    
        # selections,setting units and calling of conversions
        if conversion_category == "1":
            print("1. EUR to USD\n 2. USD to EUR\n 3. EUR to GBP\n 4. GBP to EUR")
            conversion = input("select a conversion: ").strip()
            amount = float(input("enter amount: ").strip())
            if conversion == "1":
                base_unit = "EUR"
                final_unit = "USD"
            elif conversion == "2":
                base_unit = "USD"
                final_unit = "EUR"
            elif conversion == "3":
                base_unit = "EUR"
                final_unit = "GBP"
            elif conversion == "4":
                base_unit = "GBP"
                final_unit = "EUR"
            curreny_conversion = currency_converting(conversion, amount)
            if curreny_conversion=="invalid choice":
                print("invalid choice could not convert")
            else:
                print(f"result: {amount:.2f}{base_unit} = {curreny_conversion:.2f}{final_unit}")

        elif conversion_category == "2":
            print("1.celsius to fahrenheit\n 2. fahrenheit to celsius ")
            conversion = input("select a conversion: ").strip()
            temperature = float(input("enter temperature: ").strip())
            if conversion == "1":
                base_unit = "C"
                final_unit = "F"
            elif conversion == "2":
                base_unit = "F"
                final_unit = "C"
            temperature_conversion = temperature_converting(conversion, temperature)
            if temperature_conversion=="invalid choice":
                print("invalid choice could not convert")
            else:
                print(f"result: {temperature:.2f}{base_unit} = {temperature_conversion:.2f}{final_unit}")

        elif conversion_category == "3":
            print("1. kilometers to miles\n 2. miles to kilometers")
            conversion = input("select a conversion: ").strip()
            distance = float(input("enter Distance: ").strip())
            if conversion == "1":
                base_unit = "KM"
                final_unit = "miles"
            elif conversion == "2":
                base_unit = "miles"
                final_unit = "KM"
            distance_conversion = Distance_converting(conversion, distance)
            if distance_conversion=="invalid choice":
                print("invalid choice could not convert")
            else:
                print(f"result: {distance:.2f}{base_unit} = {distance_conversion:.2f}{final_unit}")

    else:
        print(f"invalid category can not proceed!!")
main()
