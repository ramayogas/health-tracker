def calculate_bmi(mass, height):
    return mass / (height ** 2) *10000

def calculate_age(birth_date):
    from datetime import datetime
    today = datetime.today()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age