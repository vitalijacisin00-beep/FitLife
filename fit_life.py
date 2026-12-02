# Проект FitLife - MVP версия 1.2

# Константы для расчётов
BMI_HEIGHT_POWER = 2          # Степень роста для формулы ИМТ
WATER_PER_KG_ML = 30          # Миллилитры воды на 1 кг веса
ML_TO_LITER = 1000            # Миллилитров в одном литре
BMI_DECIMAL_PLACES = 1        # Точность округления ИМТ


def get_int(prompt: str) -> int:
    """Запрашивает целое число у пользователя с обработкой ошибок."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: нужно ввести целое число.")


def get_float(prompt: str) -> float:
    """Запрашивает число с плавающей точкой у пользователя
    с обработкой ошибок.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: нужно ввести число.")


# 1. Знакомство с пользователем, необходимо ввести имя и возраст
user_name = input("Введите ваше имя: ")
user_age = get_int("Введите ваш возраст: ")


# 2. Сбор данных о пользователе,
# обратить внимание на рост (через точку)
user_weight = get_float("Введите ваш вес (в кг): ")
user_height = get_float("Введите ваш рост (в метрах, например 1.75): ")


# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
bmi = round(
    user_weight / (user_height ** BMI_HEIGHT_POWER),
    BMI_DECIMAL_PLACES,
)


# Подсчет воды: вес * 30 мл, переводим в литры
water_needed = user_weight * WATER_PER_KG_ML / ML_TO_LITER


# 4. Вывод читаемого и понятного результата
print(f"Привет, {user_name}!")
print(f"Ваш возраст: {user_age}")
print(f"Ваш ИМТ: {bmi}")
print(f"Норма воды: {water_needed} л")
print("Расчет окончен. Будьте здоровы!")
