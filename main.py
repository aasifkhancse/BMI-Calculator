def get_input(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Please enter a positive number.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter numbers only.")


def calculate_bmi(weight, height):
    height_meter = height / 100
    bmi = weight / (height_meter**2)
    return bmi


def get_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal Weight"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obesity"


def main():

    print("=" * 40)
    print("          BMI CALCULATOR")
    print("=" * 40)

    name = input("Enter your name: ").strip()

    if not name:
        name = "User"

    weight = get_input("Enter your weight in kilograms (kg): ")

    height = get_input("Enter your height in centimeters (cm): ")

    bmi = calculate_bmi(weight, height)

    category = get_category(bmi)

    print("\n" + "=" * 40)
    print("             BMI RESULT")
    print("=" * 40)

    print(f"Name       : {name}")
    print(f"Weight     : {weight:.2f} kg")
    print(f"Height     : {height:.2f} cm")
    print(f"BMI        : {bmi:.2f}")
    print(f"Category   : {category}")

    print("=" * 40)
    print("BMI is a screening measure, not a diagnosis.")


if __name__ == "__main__":
    main()
