"""Exact scalar checks for PROOF.md, not a formalization of its analysis."""

import sympy as sp


def check(label, expression):
    residual = sp.simplify(expression)
    if residual != 0:
        raise ArithmeticError((label, residual))
    print('PASS', label)


unstable, root = sp.symbols('unstable root', positive=True)
log_derivative = (root**2 - unstable**2) / unstable
check('Riccati square remainder', 2 * (unstable - root) + log_derivative
      - (unstable - root)**2 / unstable)
coord, length, rate, bound, excess = sp.symbols('coord length rate bound excess', positive=True)
barrier = bound * (sp.exp(-rate * coord) + sp.exp(-rate * (length - coord)))
check('Jacobi residual is minus excess times barrier',
      sp.diff(barrier, coord, 2) - (rate**2 + excess) * barrier + excess * barrier)
radius, lip, distance, growth, beta = sp.symbols('radius lip distance growth beta', positive=True)
offset = lip * (2 * distance + bound + sp.log(2 * bound) / rate)
window = lip * sp.log(1 / radius) / rate + offset
margin = window / lip - 2 * distance - bound
check('tracking radius', 2 * bound * sp.exp(-rate * margin) - radius)
power = 1 - 2 * beta - 2 * growth * lip / rate
check('Poisson power before logarithms',
      sp.expand_log(2 * growth * (window - offset) + (1 - 2 * beta - power) * sp.log(radius)))
slack = sp.Symbol('slack', positive=True)
check('positive power dominates two logarithms',
      sp.limit(radius**slack * (1 - sp.log(radius))**2, radius, 0, dir='+'))
horizontal, vertical = sp.symbols('horizontal vertical', real=True)
base = sp.Function('base')(horizontal, vertical)
change = sp.Function('change')(horizontal, vertical)


def flat_laplace(field):
    return sp.diff(field, horizontal, 2) + sp.diff(field, vertical, 2)


def curvature(field):
    return -sp.exp(-2 * field) * flat_laplace(field)


check('conformal curvature sign', curvature(base + change) - sp.exp(-2 * change)
      * (curvature(base) - sp.exp(-2 * base) * flat_laplace(change)))
upper = sp.Symbol('upper', positive=True)
check('tube mass coefficient slack', 4 * upper * radius**beta
      - 2 * lip * upper / (radius**(-beta) / lip) - 2 * upper * radius**beta * (2 - lip**2))
for entropy, exponent in [(0, sp.Rational(49, 100)), (sp.Rational(1, 4), sp.Rational(6, 25))]:
    values = {lip: sp.Rational(101, 100), rate: sp.Rational(99, 100),
              growth: entropy + sp.Rational(1, 1000), beta: exponent}
    gap = power.subs(values)
    if not (gap > 0 and values[lip]**2 < 2):
        raise ArithmeticError(values)
    print('PASS reference a=1, entropy', entropy, 'beta', exponent, 'power', gap)
