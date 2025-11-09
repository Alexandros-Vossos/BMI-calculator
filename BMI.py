import time

weight = 0
height = 0
sex = ""
age = 0

print("===================================")
print("Καλη σας ημέρα! Καλώς ήρθατε στον Υπολογιστή BMI.")
print("===================================")

def main():
    global weight, height, sex, age
    age = float(input('Γράψε την ηλικία σου: '))

    # Έλεγχος εγκυρότητας για το φύλο
    while True:
        sex = input('Γράψε το φύλο σου (M/F): ').strip().lower()
        if sex in ['m', 'f']:
            break
        print("Λάθος είσοδος. Παρακαλώ γράψε μόνο M ή F.")

    weight = float(input('Γράψε το βάρος σου (kg): '))
    height = float(input('Γράψε το ύψος σου: '))

def RepeatOrNot():
    while True:
        main()
        ideal_calculation()
        repeat = input("Θέλετε να κάνουμε άλλον υπολογισμό? (Yes/No): ")
        if repeat.lower() != "yes":
            print("Ευχαριστούμε για την προτίμηση!")
            break

def ideal_calculation():
    bmi = round(weight / (height * height), 1)

    # age group check
    if age <= 34:  # bmi=21-23
        handle_bmi(bmi, 23 if sex.lower() == 'm' else 21)
    elif 35 <= age <= 54:  # bmi=23-25
        handle_bmi(bmi, 25 if sex.lower() == 'm' else 23)
    elif 55 <= age <= 65:  # bmi=24-26
        handle_bmi(bmi, 26 if sex.lower() == 'm' else 24)
    else:  # bmi=25-27 (over 65)
        handle_bmi(bmi, 27 if sex.lower() == 'm' else 25)

def handle_bmi(bmi, ideal_bmi):
    global weight, height, sex
    ideal_weight = round(ideal_bmi * (height * height), 1)
    diff = round(weight - ideal_weight)

    if bmi < 18.5:
        print(f"Το BMI σου είναι {bmi}, είσαι λιποβαρής και πρέπει να πάρεις {abs(diff)} κιλά για να φτάσεις το ιδανικό βάρος!")
    elif 18.5 <= bmi <= 24.9:
        if bmi <= (ideal_bmi - 1):
            print(f"Το BMI σου είναι {bmi}, έχεις φυσιολογικό βάρος και αν θέλεις να φτάσεις το ιδανικό θα πρέπει να πάρεις {abs(diff)} κιλά!")
        elif bmi >= (ideal_bmi + 1):
            print(f"Το BMI σου είναι {bmi}, έχεις φυσιολογικό βάρος και αν θέλεις να φτάσεις το ιδανικό θα πρέπει να χάσεις {abs(diff)} κιλά!")
        else:
            print(f"Το BMI σου είναι {bmi} και έχεις το ιδανικό βάρος!")
    elif 25 <= bmi <= 29.9:
        print(f"Το BMI σου είναι {bmi}, είσαι υπέρβαρος/η και πρέπει να χάσεις {abs(diff)} κιλά για να φτάσεις το ιδανικό βάρος!")
    else:
        print(f"Το BMI σου είναι {bmi}, είσαι παχύσαρκος/η και πρέπει να χάσεις {abs(diff)} κιλά για να φτάσεις το ιδανικό βάρος!")

    time.sleep(2)

RepeatOrNot()
