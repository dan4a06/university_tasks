import sympy as sp

x = sp.Symbol('x')
N = 3  # число базисных функций

# задача: -y'' + y = x, y(0) = y(1) = 0
# функционал: I[y] = int_0^1 (y'^2 + y^2 - 2*x*y) dx -> min
basis = [sp.sin(k*sp.pi*x) for k in range(1, N+1)]
c = sp.symbols(f'c1:{N+1}')

# приближённое решение
y = sum(c[i]*basis[i] for i in range(N))

# подставляем y в функционал, получаем функцию от c1..cN
I = sp.integrate(sp.expand(sp.diff(y, x)**2 + y**2 - 2*x*y), (x, 0, 1))

# условия Ритца: dI/dc_i = 0
eqs = [sp.diff(I, ci) for ci in c]
sol = sp.solve(eqs, c)

y_approx = y.subs(sol)
print("Коэффициенты:", sol)
print("Решение:")
sp.pprint(y_approx)

# сравнение с точным решением x - sh(x)/sh(1)
exact = x - sp.sinh(x)/sp.sinh(1)
for t in (0.25, 0.5, 0.75):
    print(f"x={t}: приближённое={float(y_approx.subs(x, t)):.6f}, точное={float(exact.subs(x, t)):.6f}")
