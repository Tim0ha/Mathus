import sympy as sp
import scipy.integrate as spi
import numpy as np
from multiprocessing import Pool, TimeoutError


def calculate_derivative(expression_str, num_diff, variable='x'):
    """
    Принимает исходное выражение, номер производной и возвращает производную n-ого порядка
    """
    try:
        x = sp.Symbol(variable)

        parsed_expr = sp.sympify(expression_str)

        derivative = sp.diff(parsed_expr, x, num_diff)

        return derivative
    except Exception as e:
        return None


def calculate_point_derivative(expression_str, num_diff, point):
    """
    Принимает производную и её номер, возвращает значение n-ой производной точке
    """
    derivative = calculate_derivative(expression_str, num_diff)

    if derivative is None:
        return "Ошибка при разборе функции. Проверьте правильность ввода."

    try:
        x = sp.Symbol('x')

        return derivative.subs(x, point).evalf()
    except Exception as e:
        return None


def calculate_indefinite_integral(expression_str, variable='x'):
    """
    Принимает функцию, возвращает её первообразную
    """
    try:
        x = sp.Symbol(variable)
        parsed_expr = sp.sympify(expression_str)

        integral = sp.integrate(parsed_expr, x)
        return integral
    except Exception as e:
        return None


def _raw_definite_integral(expression_str, lower_limit, upper_limit, variable):
    """
    Внутренняя функция. Выполняет математику SymPy без защиты от зависаний.
    """
    try:
        x = sp.Symbol(variable)

        parsed_expr = sp.sympify(expression_str)

        lower = sp.sympify(lower_limit)
        upper = sp.sympify(upper_limit)

        return sp.integrate(parsed_expr, (x, lower, upper))
    except Exception:
        return None


def calculate_definite_integral(expression_str, lower_limit, upper_limit, variable='x', timeout=5):
    """
    Функция для запуска вычисления интеграла, при зависании SymPy выдает TIMEOUT
    """
    with Pool(1) as pool:
        async_result = pool.apply_async(_raw_definite_integral, (expression_str, lower_limit, upper_limit, variable))
        try:
            return async_result.get(timeout=timeout)
        except TimeoutError:
            return "TIMEOUT"


def calculate_numerical_integral(expression_str, lower_limit, upper_limit, variable='x'):
    """
    Запасной план через SciPy. Вычисляет интеграл численным методом.
    """
    try:
        x = sp.Symbol(variable)
        parsed_expr = sp.sympify(expression_str)

        # Для численного метода пределы должны быть конкретными числами
        lower = float(sp.sympify(lower_limit).evalf())
        upper = float(sp.sympify(upper_limit).evalf())

        # Превращаем выражение SymPy в быструю функцию Python
        f_numeric = sp.lambdify(x, parsed_expr, 'numpy')

        # quad возвращает кортеж: (результат, погрешность)
        result, error = spi.quad(f_numeric, lower, upper)

        return result, error

    except Exception as e:
        return None, str(e)
