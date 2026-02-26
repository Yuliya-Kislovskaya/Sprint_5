import random

def generate_email():
    # Формат: name_surname_cohort_3cifri@yandex.ru
    cohort =  random.randint(1, 90)  
    random_id = random.randint(100, 999)
    return f"ivan_ivanov_{cohort}_{random_id}@yandex.ru"

def generate_password():
    return f"pass_{random.randint(100, 999)}" # не меньше 6 символов по условию