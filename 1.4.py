def cubic_spline(x, y, x_star):
    n = len(x) - 1
    h = [x[i+1] - x[i] for i in range(n)]
    
    # Матрица для нахождения c
    A = [[0]*(n+1) for _ in range(n+1)]
    b = [0]*(n+1)
    
    # Граничные условия (нулевая кривизна)
    A[0][0] = 1
    A[n][n] = 1
    
    # Внутренние точки
    for i in range(1, n):
        A[i][i-1] = h[i-1]
        A[i][i] = 2*(h[i-1] + h[i])
        A[i][i+1] = h[i]
        b[i] = 3*((y[i+1]-y[i])/h[i] - (y[i]-y[i-1])/h[i-1])
    
    # Решение СЛАУ методом прогонки
    c = thomas_algorithm(A, b)
    
    # Коэффициенты
    a = y[:-1]
    b_coef = []
    d = []
    for i in range(n):
        b_coef.append((y[i+1]-y[i])/h[i] - h[i]*(c[i+1]+2*c[i])/3)
        d.append((c[i+1]-c[i])/(3*h[i]))
    
    # Находим интервал для x_star
    for i in range(n):
        if x[i] <= x_star <= x[i+1]:
            dx = x_star - x[i]
            return a[i] + b_coef[i]*dx + c[i]*dx**2 + d[i]*dx**3
    
    return None

def thomas_algorithm(A, b):
    n = len(b)
    c = [0]*n
    d = [0]*n
    
    # Прямой ход
    c[0] = A[0][1] / A[0][0]
    d[0] = b[0] / A[0][0]
    
    for i in range(1, n-1):
        denom = A[i][i] - A[i][i-1]*c[i-1]
        c[i] = A[i][i+1] / denom
        d[i] = (b[i] - A[i][i-1]*d[i-1]) / denom
    
    d[n-1] = (b[n-1] - A[n-1][n-2]*d[n-2]) / (A[n-1][n-1] - A[n-1][n-2]*c[n-2])
    
    # Обратный ход
    x = [0]*n
    x[n-1] = d[n-1]
    for i in range(n-2, -1, -1):
        x[i] = d[i] - c[i]*x[i+1]
    
    return x

# Данные из таблицы
data = [
    {
        'x': [0.0, 1.0, 2.0, 3.0, 4.0],
        'y': [0.0, 0.5, 0.86603, 1.0, 0.86603],
        'x_star': 1.5
    },
    {
        'x': [0.0, 1.0, 2.0, 3.0, 4.0],
        'y': [1.0, 0.86603, 0.5, 0.0, -0.5],
        'x_star': 1.5
    },
    {
        'x': [0.0, 0.9, 1.8, 2.7, 3.6],
        'y': [0.0, 0.86892, 0.85408, 0.7856, 6.3138],
        'x_star': 1.5
    },
    {
        'x': [1.0, 1.9, 2.8, 3.7, 4.6],
        'y': [2.4142, 1.0818, 0.50953, 0.11836, -0.24008],
        'x_star': 2.66666
    },
    {
        'x': [0.1, 0.5, 0.9, 1.3, 1.7],
        'y': [-2.3026, -0.69315, -0.10536, 0.26236, 0.53063],
        'x_star': 0.8
    },
    {
        'x': [-2.0, -1.0, 0.0, 1.0, 2.0],
        'y': [0.13534, 0.36788, 1.0, 2.7183, 7.3891],
        'x_star': 0.2
    }
]

for i, dataset in enumerate(data, 1):
    result = cubic_spline(dataset['x'], dataset['y'], dataset['x_star'])
    print(f"Вариант {i}: f({dataset['x_star']}) = {result:.6f}")