import sympy as sp

x = sp.Symbol('x')
N = 3  # число базисных функций

# задача: y'' + x*y' + y = x, y(0) = y(1) = 0
# базис: sin(k*pi*x) - нули на 0 и 1
basis = [sp.sin(k*sp.pi*x) for k in range(1, N+1)]
c = sp.symbols(f'c1:{N+1}')

# приближённое решение
y = sum(c[i]*basis[i] for i in range(N))

# невязка
R = sp.diff(y, x, 2) + x*sp.diff(y, x) + y - x

# условия Бубнова-Галёркина: (R, phi_i) = 0
eqs = [sp.integrate(sp.expand(R*basis[i]), (x, 0, 1)) for i in range(N)]
sol = sp.solve(eqs, c)

y_approx = y.subs(sol)
print("Коэффициенты:", sol)
print("Решение:")
sp.pprint(y_approx)
print("Численно:", sp.N(y_approx, 6))
