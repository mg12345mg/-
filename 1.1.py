import math

def compute_function(func_num, x, eps=1e-6):
    """
    Вычисление одной из функций по номеру из таблицы методички
    """
    if func_num == 1:  # sin(x)
        return compute_sin(x, eps)
    elif func_num == 2:  # exp(x)
        return compute_exp(x, eps)
    elif func_num == 3:  # lg(x) 
        return compute_lg(x, eps)
    elif func_num == 4:  # cos(x)
        return compute_cos(x, eps)
    elif func_num == 5:  # ln(x)
        return compute_ln(x, eps)
    elif func_num == 6:  # log_a(x)
        a = float(input("Введите основание a для log_a(x): "))
        return compute_log_a(x, a, eps)
    else:
        raise ValueError("Неверный номер функции")

def compute_sin(x, eps=1e-6):
    """Вычисление sin(x) """
    # Шаг 1: проверка малых значений
    if abs(x) <= eps:
        return x
    
    # Шаг 2: приведение к [-2п, 2п]
    if abs(x) >= 2 * math.pi:
        x = x % (2 * math.pi)
    
    # Шаг 3: приведение к [-п, п] со сменой знака
    if abs(x) > math.pi:
        x = math.copysign(math.pi - (abs(x) - math.pi), -x)
    
    # Шаг 4: приведение к [-п/2, п/2]
    if abs(x) > math.pi/2:
        return math.copysign(compute_sin(math.pi - abs(x), eps), x)
    
    # Шаг 5: приведение к [-п/4, п/4] с использованием cos
    if abs(x) > math.pi/4:
        return compute_cos(math.pi/2 - x, eps)
    
    # Вычисление ряда Тейлора для sin(x)
    term = x
    result = term
    n = 1
    
    while abs(term) > eps:
        term *= -x * x / ((2 * n) * (2 * n + 1))
        result += term
        n += 1
    
    return result

def compute_cos(x, eps=1e-6):
    """Вычисление cos(x) через sin(x)"""
    return compute_sin(math.pi/2 - x, eps)

def compute_exp(x, eps=1e-6):
    """Вычисление exp(x) разложением в ряд"""
    # Для отрицательных x
    if x < 0:
        return 1 / compute_exp(-x, eps)
    
    term = 1
    result = term
    n = 1
    
    while abs(term) > eps:
        term *= x / n
        result += term
        n += 1
    
    return result

def compute_ln(x, eps=1e-6):
    """Вычисление ln(x) """
    if x <= 0:
        raise ValueError("ln(x) определен только для x > 0")
    
    # Приведение к диапазону |x| < 1
    if x > 1:
        k = 0
        temp = x
        while temp > 1:
            temp /= 10
            k += 1
        return compute_ln(temp, eps) + k * 2.302585092994046 
   
    if x < 0.5:
       
        y = x - 1
    else:
       
        y = x - 1
    
    term = y
    result = term
    n = 2
    
    while abs(term) > eps:
        term *= -y * (n - 1) / n
        result += term
        n += 1
    
    return result

def compute_lg(x, eps=1e-6):
    """Вычисление lg(x) - десятичного логарифма"""
    return compute_ln(x, eps) / 2.302585092994046  

def compute_log_a(x, a, eps=1e-6):
    """Вычисление log_a(x)"""
    return compute_ln(x, eps) / compute_ln(a, eps)

def main():
    """Основная функция"""
    print("Лабораторная работа 1.1")
    print("Приближенное вычисление элементарных функций")
    print("=" * 50)
    print("Таблица функций:")
    print("1 - sin(x)")
    print("2 - exp(x)")
    print("3 - lg(x)")
    print("4 - cos(x)")
    print("5 - ln(x)")
    print("6 - log_a(x)")
    print()
    
    try:
       
        func_num = int(input("Выберите номер функции (1-6): "))
        x = float(input("Введите значение x: "))
        eps = float(input("Введите точность (по умолчанию 1e-6): ") or "1e-6")
        
      
        result = compute_function(func_num, x, eps)
        
       
        print("\nРезультат:")
        print(f"Вычисленное значение: {result:.10f}")
        
        
        if func_num == 1:
            lib_val = math.sin(x)
            print(f"math.sin(x): {lib_val:.10f}")
        elif func_num == 2:
            lib_val = math.exp(x)
            print(f"math.exp(x): {lib_val:.10f}")
        elif func_num == 3:
            lib_val = math.log10(x)
            print(f"math.log10(x): {lib_val:.10f}")
        elif func_num == 4:
            lib_val = math.cos(x)
            print(f"math.cos(x): {lib_val:.10f}")
        elif func_num == 5:
            lib_val = math.log(x)
            print(f"math.log(x): {lib_val:.10f}")
        elif func_num == 6:
            a = float(input("Введите основание a для сравнения: "))
            lib_val = math.log(x) / math.log(a)
            print(f"math.log(x)/math.log(a): {lib_val:.10f}")
        
        print(f"Разница: {abs(result - lib_val):.2e}")
        
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
    except Exception as e:
        print(f"Ошибка вычисления: {e}")

if __name__ == "__main__":
    main()