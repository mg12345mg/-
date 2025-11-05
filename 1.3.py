def lagrange(x, y, x_star):
    n = len(x)
    result = 0
    for i in range(n):
        term = y[i]
        for j in range(n):
            if i != j:
                term *= (x_star - x[j]) / (x[i] - x[j])
        result += term
    return result

def newton(x, y, x_star):
    n = len(x)
    
    # Создаем таблицу разделенных разностей
    f = [[0] * n for _ in range(n)]
    for i in range(n):
        f[i][0] = y[i]
    
    for j in range(1, n):
        for i in range(n - j):
            f[i][j] = (f[i+1][j-1] - f[i][j-1]) / (x[i+j] - x[i])
    
    # Вычисляем значение полинома
    result = f[0][0]
    product = 1
    for i in range(1, n):
        product *= (x_star - x[i-1])
        result += f[0][i] * product
    
    return result

# Данные из таблицы
data = [
    {
        'f': 'sin(x)',
        'x': [0.1*3.14159, 0.2*3.14159, 0.3*3.14159, 0.4*3.14159],
        'y': [0.309017, 0.587785, 0.809017, 0.951057],
        'x_star': 3.14159/4
    },
    {
        'f': 'cos(x)',
        'x': [0, 3.14159/6, 2*3.14159/6, 3*3.14159/6],
        'y': [1.0, 0.866025, 0.5, 0.0],
        'x_star': 3.14159/4
    },
    {
        'f': 'exp(x)',
        'x': [-2, -1, 0, 1],
        'y': [0.135335, 0.367879, 1.0, 2.71828],
        'x_star': -0.5
    },
    {
        'f': 'sqrt(x)',
        'x': [0, 1.7, 3.4, 5.1],
        'y': [0.0, 1.30384, 1.84391, 2.25832],
        'x_star': 3.0
    },
    {
        'f': 'x*sin(x)',
        'x': [0, 3.14159/6, 2*3.14159/6, 3*3.14159/6],
        'y': [0.0, 0.261799, 0.9069, 1.5708],
        'x_star': 3.14159/4
    },
    {
        'f': 'x^2*exp(x)',
        'x': [-1.2, -0.7, -0.2, 0.3],
        'y': [0.433464, 0.347609, 0.327492, 0.444858],
        'x_star': -0.5
    }
]

for i, dataset in enumerate(data, 1):
    print(f"Вариант {i}: {dataset['f']}")
    
    L_val = lagrange(dataset['x'], dataset['y'], dataset['x_star'])
    N_val = newton(dataset['x'], dataset['y'], dataset['x_star'])
    
    print(f"Лагранж: {L_val:.6f}")
    print(f"Ньютон: {N_val:.6f}")
    print()