from datetime import date

#returns [is_correct_pesel, comment, birthday, gender]
def decode_pesel(pesel: str):
    if len(pesel) != 11 or not pesel.isdigit():
        return False, "PESEL musi składać się z 11 cyfr", None, None

    #weights to calculate checksum
    weights = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]

    #pesel_num*weights
    checksum = sum(int(pesel[i]) * weights[i] for i in range(10))

    #control num 
    control = (10 - (checksum % 10)) % 10

    if control != int(pesel[10]):
        return False, "Niepoprawna suma kontrolna", None, None

    yy = int(pesel[0:2])
    mm = int(pesel[2:4])
    dd = int(pesel[4:6])

    #checking month and calculating year
    if 1 <= mm <= 12:
        year = 1900 + yy
        month = mm
    elif 21 <= mm <= 32:
        year = 2000 + yy
        month = mm - 20
    elif 81 <= mm <= 92:
        year = 1800 + yy
        month = mm - 80
    else:
        return False, "Niepoprawna data urodzenia w PESEL", None, None

    #checking date
    try:
        birthdate = date(year, month, dd)
    except ValueError:
        return False, "Niepoprawna data urodzenia w PESEL", None, None

    #calculating gender
    gender = "Kobieta" if int(pesel[9]) % 2 == 0 else "Mężczyzna"

    return True, "PESEL poprawny", birthdate, gender
