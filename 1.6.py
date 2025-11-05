def f1(x): return x/(x+5)
def f2(x): return ((3*x+4)**2)/(x+1e-10) if abs(x) < 1e-10 else ((3*x+4)**2)/x
def f3(x): return ((3*x+4)**3)/(x+4)
def f4(x): return (3*x+4)/(x**2+7)
def f5(x): 
    if abs(x) < 1e-10:
        return (x**2+4)/(1e-10*(49-x**2)**0.5)
    return (x**2+4)/(x*(49-x**2)**0.5)

def rectangle_left(f, a, b, h):
    n = int((b - a) / h)
    integral = 0
    for i in range(n):
        integral += f(a + i * h)
    return integral * h

def rectangle_right(f, a, b, h):
    n = int((b - a) / h)
    integral = 0
    for i in range(1, n+1):
        integral += f(a + i * h)
    return integral * h

def rectangle_mid(f, a, b, h):
    n = int((b - a) / h)
    integral = 0
    for i in range(n):
        integral += f(a + (i + 0.5) * h)
    return integral * h

def trapezoidal(f, a, b, h):
    n = int((b - a) / h)
    integral = (f(a) + f(b)) / 2
    for i in range(1, n):
        integral += f(a + i * h)
    return integral * h

def simpson(f, a, b, h):
    n = int((b - a) / h)
    if n % 2 != 0:
        n -= 1
    integral = f(a) + f(b)
    for i in range(1, n):
        if i % 2 == 0:
            integral += 2 * f(a + i * h)
        else:
            integral += 4 * f(a + i * h)
    return integral * h / 3

data = [
    {'f': f1, 'a': -1, 'b': 1, 'h': 0.5},
    {'f': f2, 'a': 0.001, 'b': 4, 'h': 1.0},
    {'f': f3, 'a': -1, 'b': 1, 'h': 0.5},
    {'f': f4, 'a': -2, 'b': 2, 'h': 1.0},
    {'f': f5, 'a': -2, 'b': 2, 'h': 1.0}
]

for i, dataset in enumerate(data, 1):
    print(f"Вариант {i}:")
    f = dataset['f']
    a, b, h = dataset['a'], dataset['b'], dataset['h']
    
    rl = rectangle_left(f, a, b, h)
    rr = rectangle_right(f, a, b, h)
    rm = rectangle_mid(f, a, b, h)
    tr = trapezoidal(f, a, b, h)
    sm = simpson(f, a, b, h)
    
    print(f"Левые прямоугольники: {rl:.6f}")
    print(f"Правые прямоугольники: {rr:.6f}")
    print(f"Средние прямоугольники: {rm:.6f}")
    print(f"Трапеции: {tr:.6f}")
    print(f"Симпсон: {sm:.6f}")
    print()