def least_squares(x, y, degree):
    n = len(x)
    m = degree + 1
    
    # Создание матрицы системы
    A = [[0] * m for _ in range(m)]
    b = [0] * m
    
    # Заполнение матрицы A и вектора b
    for k in range(m):
        for j in range(m):
            for i in range(n):
                A[k][j] += x[i]**(k + j)
        for i in range(n):
            b[k] += y[i] * x[i]**k
    
    # Решение системы методом Гаусса
    coefficients = gauss(A, b)
    return coefficients

def gauss(A, b):
    n = len(b)
    
    # Прямой ход
    for i in range(n):
        # Поиск главного элемента
        max_row = i
        for k in range(i + 1, n):
            if abs(A[k][i]) > abs(A[max_row][i]):
                max_row = k
        
        # Перестановка строк
        A[i], A[max_row] = A[max_row], A[i]
        b[i], b[max_row] = b[max_row], b[i]
        
        # Обнуление элементов ниже главной диагонали
        for k in range(i + 1, n):
            factor = A[k][i] / A[i][i]
            for j in range(i, n):
                A[k][j] -= factor * A[i][j]
            b[k] -= factor * b[i]
    
    # Обратный ход
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = b[i]
        for j in range(i + 1, n):
            x[i] -= A[i][j] * x[j]
        x[i] /= A[i][i]
    
    return x

def polynomial_value(x, coeffs):
    result = 0
    for i, c in enumerate(coeffs):
        result += c * x**i
    return result

# Данные из таблицы
data = [
    {
        'x': [-1.0, 0.0, 1.0, 2.0, 3.0, 4.0],
        'y': [-0.5, 0.0, 0.5, 0.86603, 1.0, 0.86603]
    },
    {
        'x': [-1.0, 0.0, 1.0, 2.0, 3.0, 4.0],
        'y': [0.86603, 1.0, 0.86603, 0.50, 0.0, -0.50]
    },
    {
        'x': [-0.9, 0.0, 0.9, 1.8, 2.7, 3.6],
        'y': [-0.36892, 0.0, 0.36892, 0.85408, 1.7856, 6.3138]
    },
    {
        'x': [1.0, 1.9, 2.8, 3.7, 4.6, 5.5],
        'y': [2.4142, 1.0818, 0.50953, 0.11836, -0.24008, -0.66818]
    },
    {
        'x': [0.1, 0.5, 0.9, 1.3, 1.7, 2.1],
        'y': [-2.3026, -0.69315, -0.10536, 0.26236, 0.53063, 0.74194]
    },
    {
        'x': [-3.0, -2.0, -1.0, 0.0, 1.0, 2.0],
        'y': [0.04979, 0.13534, 0.36788, 1.0, 2.7183, 7.3891]
    }
]

for i, dataset in enumerate(data, 1):
    print(f"Вариант {i}:")
    
    for degree in [1, 2, 3]:
        coeffs = least_squares(dataset['x'], dataset['y'], degree)
        print(f"Степень {degree}: {[f'{c:.6f}' for c in coeffs]}")
    
    print()