import sympy as sp

x = sp.Symbol('x')
N = 3  # число базисных функций

# базис: sin(k*pi*x) — нули на 0 и 1
basis = [sp.sin(k*sp.pi*x) for k in range(1, N+1)]
a = sp.symbols(f'a1:{N+1}')

# приближённое решение
y = sum(a[i]*basis[i] for i in range(N))

# невязка: y'' + x*y' + y - x
R = sp.diff(y, x, 2) + x*sp.diff(y, x) + y - x

# условия Галёркина: интеграл R*basis[i] = 0
eqs = [sp.integrate(R*basis[i], (x, 0, 1)) for i in range(N)]
sol = sp.solve(eqs, a)

# итог
y_approx = y.subs(sol)
print("Коэффициенты:", sol)
print("Решение:")
sp.pprint(y_approx)