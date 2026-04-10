import sys
from math_core.calculus import (
    calculate_derivative,
    calculate_point_derivative,
    calculate_indefinite_integral,
    calculate_definite_integral,
    calculate_numerical_integral
)


def get_input(prompt, expected_type=str):
    """
    Универсальная функция для безопасного получения данных от пользователя.
    Сама обрабатывает ошибки конвертации и команду выхода.
    """
    while True:
        user_input = input(prompt).strip()

        # Единая точка выхода из программы
        if user_input.lower() == 'q':
            print("Завершение работы...")
            sys.exit(0)

        # Защита от случайного нажатия Enter (пустой строки)
        if not user_input:
            print("Ввод не может быть пустым. Попробуйте еще раз.")
            continue

        # Если ожидаем просто текст (например, формулу 'sin(x)')
        if expected_type == str:
            return user_input

        # Если ожидаем число (int или float), пытаемся конвертировать
        try:
            return expected_type(user_input)
        except ValueError:
            type_name = "целое число" if expected_type == int else "число с точкой"
            print(f"[!] Ошибка: Ожидалось {type_name}. Проверьте ввод.")


if __name__ == "__main__":
    print("""
    == Математическая утилита Mathus ==
    Выберите действие:
    0 - Производная n-ой степени
    1 - Значение производной в точке
    2 - Неопределенный интеграл
    3 - Определенный интеграл
    ===================================
    """)

    while True:
        function = get_input("Введите номер действия (или q для выхода): ", int)

        if function == 0:
            expr = get_input("Введите математическое выражение: ")
            n = get_input("Введите номер n производной: ", int)

            result = calculate_derivative(expr, n)

            if result is None:
                print(f'Ошибка синтаксиса или вычислений. Проверьте ввод.')
                continue

            print(f'{n} Производная заданной функции {expr} равна: {result}')

        elif function == 1:
            expr = get_input("Введите математическое выражение: ")
            n = get_input("Введите номер n производной: ", int)
            point = get_input("Введите точку x: ", float)

            result = calculate_point_derivative(expr, n, point)

            if result is None:
                print(f'Ошибка синтаксиса или вычислений. Проверьте ввод.')
                continue

            print(f'Значение {n}-ой производной заданной функции'
                  f' {expr} в точке {point} равна: {result}')

        elif function == 2:
            expr = get_input("Введите математическое выражение: ")

            result = calculate_indefinite_integral(expr)

            if result is None:
                print(f'Ошибка синтаксиса или вычислений. Проверьте ввод.')
                continue

            print(f'Неопределенный интеграл от {expr} равен: {result}')

        elif function == 3:
            expr = get_input("Введите математическое выражение: ")
            lower = get_input("Введите нижний предел (число, 'pi' или '-oo'): ")
            upper = get_input("Введите верхний предел (число, 'pi' или 'oo'): ")

            print("Вычисляю точное аналитическое значение (до 5 секунд)...")
            result = calculate_definite_integral(expr, lower, upper)

            if result == "TIMEOUT":
                print("Интеграл слишком сложен для аналитического решения (таймаут)!")
                print("Автоматически переключаюсь на численный метод SciPy...")

                num_result, error = calculate_numerical_integral(expr, lower, upper)

                if num_result is not None:
                    print(f"Приблизительное значение: {num_result}")
                    print(f"Оценка погрешности: {error}")
                else:
                    print(f"Ошибка численного вычисления. Проверьте пределы или функцию.")

            elif result is None:
                print("Ошибка вычислений. Проверьте синтаксис функции.")
            else:
                print(f"Точный ответ: {result}")
                print(f"В десятичном виде: {result.evalf()}")
        else:
            print("Такого действия не существует. Введите число от 0 до 3.")
