"""Finite checks of two-qubit entanglement swapping. Run with Python and NumPy."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt

import numpy as np
from numpy.linalg import det, eigh, norm, qr, svd

Y = np.array([[0, -1j], [1j, 0]])
FLIP = np.kron(Y, Y)
PHI = np.eye(2) / np.sqrt(2)
BELL = [PHI, PHI @ np.diag([1, -1]), PHI[:, ::-1], PHI @ Y]
TOL = 2e-6


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def close(actual, expected, atol=1e-11):
    np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=atol)


def x_state(a, b, c, d, u, v, den):
    rows = [[a, 0, 0, u], [0, b, v, 0], [0, v, c, 0], [u, 0, 0, d]]
    return np.array([[Q(x, den) for x in row] for row in rows], dtype=object)


A = x_state(3, 1, 1, 3, 3, 0, 8)  # Pauli weights I,X,Y,Z = (6,1,1,0)/8
B = x_state(5, 1, 0, 2, 2, 0, 8)


def sqrt_q(x):
    y = Q(isqrt(x.numerator), isqrt(x.denominator))
    check(y * y == x, "expected a rational square")
    return y


def exact_checks():
    # Check the ordered Bell labels as well as the spectrum.
    check([A[0, 0]+A[0, 3], A[1, 1]+A[1, 2],
           A[1, 1]-A[1, 2], A[0, 0]-A[0, 3]]
          == [Q(6, 8), Q(1, 8), Q(1, 8), 0], "A Pauli labels")
    # The two invariant blocks of each X state have rational eigenvalues.
    for state in (A, B):
        values = []
        for i, j in ((0, 3), (1, 2)):
            a, d, u = state[i, i], state[j, j], state[i, j]
            gap = sqrt_q((a - d)**2 + 4*u*u)
            values.extend([(a+d+gap)/2, (a+d-gap)/2])
        check(sorted(values) == [0, Q(1, 8), Q(1, 8), Q(3, 4)], "spectrum")

    def connect(left, right):
        # Projection on Phi+ identifies the two station indices on each side.
        return np.array([[sum(left[2*i+a, 2*k+b] * right[2*a+j, 2*b+l]
                              for a, b in product(range(2), repeat=2)) / 2
                          for k, l in product(range(2), repeat=2)]
                         for i, j in product(range(2), repeat=2)], dtype=object)

    x, y = A, B
    for n in range(1, 13):
        # For x, the largest Bell eigenweight belongs to Phi+.
        check(x[0, 0] == x[3, 3] and x[1, 1] == x[2, 2], "Bell form")
        peak = max(x[0, 0]+abs(x[0, 3]), x[1, 1]+abs(x[1, 2]))
        target = max(0, (2*Q(3, 4)**n + Q(1, 2)**n - 1)/2)
        check(x.trace() == Q(1, 4)**(n-1), "A probability")
        check(max(0, 2*peak/x.trace()-1) == target, "A concurrence")
        if n <= 3:
            check(target == (Q(1, 2), Q(3, 16), 0)[n-1], "A horizon")

        # For y, the |10> row vanishes and twice the corner gives p*C.
        scale = 8**n * 2**(n-1)
        z = Q(4*5**n + 2*2**n, 3)
        expected = x_state(5**n, (5**n-2**n)//3, 0, 2**n, 2**n, 0, scale)
        check(np.array_equal(y, expected), "B contraction")
        check(y.trace() == z/scale, "B probability")
        check(2*y[0, 3]/y.trace() == 2*2**n/z > 0, "B concurrence")
        if n == 1:
            check(2*y[0, 3] == Q(1, 2), "B initial concurrence")
        x, y = connect(x, A), connect(y, B)
    print("PASS  exact spectra and Phi+ contractions for lengths 1 to 12")


def roots(rho):
    # For rho = X X†, the spin-flip roots are singular values of X^T J X.
    vals, vecs = eigh(rho)
    check(vals.min() > -1e-10, "nonpositive state")
    x = vecs * np.sqrt(vals.clip(min=0))
    return svd(x.T @ FLIP @ x, compute_uv=False)


def concurrence(rho):
    mu = roots(rho)
    return max(0., 2*mu[0]-sum(mu))


def bound(links):
    mu = np.array([roots(link) for link in links])
    s = mu.sum(axis=1)
    if np.any(2*mu[:, 0] <= s):
        return np.prod(s), 0.
    d = 2*(mu[:, :1] + mu[:, 1:])/s[:, None] - 1
    return np.prod(s), max(0., (np.prod(d, axis=0).sum()-1)/2)


def contract(left, right, v):
    return np.einsum("ijkl,mnop,jm,lo->inkp", left.reshape((2,)*4),
                     right.reshape((2,)*4), v.conj(), v).reshape(4, 4)


def branch(links, stations, a, b):
    out = links[0]
    for link, v in zip(links[1:], stations):
        out = contract(out, link, v)
    ab = np.kron(a, b)
    return ab @ out @ ab.conj().T


def determinant_form(links, stations, a, b):
    # Compose channels on row-major vectorized matrices, in propagation order.
    def unit_det(f):
        return f / np.sqrt(det(f))

    def transfer(r):
        return 2*r.reshape((2,)*4).transpose(1, 3, 0, 2).reshape(4, 4)

    def conjugation(f):
        g = unit_det(f)
        return np.kron(g, g.conj())

    weight = abs(det(a)*det(b))
    matrix = transfer(links[0]) @ conjugation(a.T)
    for r, v in zip(links[1:], stations):
        matrix = transfer(r) @ conjugation(v.conj().T) @ matrix
        weight *= abs(det(v))/2
    matrix = conjugation(b) @ matrix
    # Invert the reshuffling to recover the normalized-convention Choi matrix.
    choi = matrix.reshape((2,)*4).transpose(2, 0, 3, 1).reshape(4, 4)/2
    return weight, choi


def boundary_checks():
    rho = B.astype(float)
    v = np.diag(np.sqrt([2/7, 5/7]))
    for n in (1, 2, 3, 6):
        limit = (2/np.sqrt(10))**n
        close(bound([rho]*n)[1], limit, TOL)
        last_p, last_c = 1., 0.
        for k in range(1, 7):
            t = 2.**(-k)
            left, right = np.diag([t, 1]), np.diag([1, np.sqrt(2.5)*t])
            f = np.kron(left, right)
            filtered = f @ rho @ f.T
            out = branch([filtered]*n, [PHI]*(n-1), np.eye(2), np.eye(2))
            p = out.trace().real
            c = concurrence(out/p)
            expected_p = (5*t*t/8)**n * (2 + n*t*t/2) / 2**(n-1)
            close(p/expected_p, 1.)
            close(c, limit/(1 + n*t*t/4), TOL)
            check(0 < p < last_p and last_c < c < limit, "boundary sequence")
            last_p, last_c = p, c

            # Absorb each internal filter pair into the station bra, then
            # normalize it to restore the probability lost at that station.
            direct = branch([rho]*n, [v]*(n-1), left, right)
            mass = direct.trace().real
            prediction = (5*t*t/8)*(5/28)**(n-1)*(2 + n*t*t/2)
            close(mass/prediction, 1.)
            close(direct/mass, out/p)
            close(concurrence(direct/mass), c, TOL)
    print("PASS  24 comparisons of two protocols for a single B run")


def two_run_checks():
    # Separate two B links by an isotropic state of visibility 4/5.
    rho = B.astype(float)
    iso = .8*np.outer(PHI.ravel(), PHI.ravel()) + .05*np.eye(4)
    optimum = .22
    close(bound([rho, iso, rho])[1], optimum, TOL)
    for k in range(1, 7):
        t = 2.**(-k)
        f = np.kron(np.diag([t, 1]), np.diag([1, np.sqrt(2.5)*t]))
        filtered = f @ rho @ f.T
        out = branch([filtered, iso, filtered], [PHI, PHI], np.eye(2), np.eye(2))
        p = out.trace().real
        c = concurrence(out/p)

        # Multiply just the population blocks of the X states by hand.
        x = t*t/2
        z = 1 + x + .05*x*x
        other = .05 + .9*x + .05*x*x
        close(p/t**4, 25*z/256)
        close(c, 2*(.16 - np.sqrt(.05*other))/z)
        check(.1 < (optimum-c)/t**2 < .6, "two-run deficit")
    print("PASS  six probability and concurrence checks for two separated B runs")


def complex_gaussian(rng, shape):
    return rng.standard_normal(shape) + 1j*rng.standard_normal(shape)


def bell_checks(rng):
    # A common ordering aligns the three Pauli axes across all links.
    vecs = np.array(BELL).reshape(4, 4)
    for n in range(2, 6):
        weights = np.sort(rng.dirichlet(np.ones(3), size=n), axis=1)[:, ::-1]
        noise = rng.uniform(.025, .12, (n, 1))
        probs = np.column_stack([1-noise, noise*weights])
        links = [(vecs.T * p) @ vecs.conj() for p in probs]
        m, optimum = bound(links)
        close(m, 1.)
        check(optimum > 0, "nontrivial Bell case")
        for record in product(BELL, repeat=n-1):
            out = branch(links, record, np.eye(2), np.eye(2))
            close(out.trace(), 4.**(1-n))
            close(concurrence(out/out.trace()), optimum)
    print("PASS  all 340 outcomes for four aligned Bell chains")


def zero_checks():
    # A product bra, a one-dimensional endpoint, and a separable input.
    phi = np.outer(PHI.ravel(), PHI.ravel())
    zero = np.diag([1., 0.])
    cut = np.kron(zero, zero)
    eye = np.eye(2)
    cases = [([phi, phi], [zero], eye, eye),
             ([phi, phi], [PHI], zero, eye),
             ([phi, cut, phi], [PHI, PHI], eye, eye)]
    for links, stations, a, b in cases:
        out = branch(links, stations, a, b)
        p = out.trace().real
        check(p > 0, "expected a nonzero record")
        close(concurrence(out/p), 0., TOL)
    close(bound([phi, cut, phi])[1], 0.)
    print("PASS  singular operations and a separable cut")


def random_checks(rng):
    # Include pure, rank-deficient and full-rank mixed states.
    def link(rank):
        x = complex_gaussian(rng, (4, rank))
        x[:, 0] *= 4
        r = x @ x.conj().T
        return r/r.trace()

    def endpoint():
        f = np.eye(2) + .35*complex_gaussian(rng, (2, 2))
        return f/norm(f, 2)

    positives = 0
    for trial in range(800):
        n = 2 + trial % 5
        links = [link(rng.integers(1, 5)) for _ in range(n)]
        m, optimum = bound(links)
        a, b = endpoint(), endpoint()
        stations = [complex_gaussian(rng, (2, 2)) for _ in range(n-1)]
        stations = [v/norm(v) for v in stations]
        out = branch(links, stations, a, b)
        p = out.trace().real
        check(0 < p <= 1, "probability")
        w, choi = determinant_form(links, stations, a, b)
        close(out/p, w*choi/p)
        c = concurrence(out/p)
        check(p >= w*m*(1-TOL), "trace lower bound")
        check(c <= optimum+TOL, "conditional bound")
        check(p*c <= w*m*optimum+p*TOL, "weighted bound")
        positives += c > TOL
    check(0 < positives < 800, "expected both entangled and separable outputs")
    print("PASS  800 complex filter records and Choi identities")


def complete_measurements(rng):
    # Random orthonormal measurement bases at two stations, no endpoint filters.
    for _ in range(20):
        links = []
        for _ in range(3):
            x = complex_gaussian(rng, (4, 4))
            x[:, 0] *= 8
            rho = x @ x.conj().T
            links.append(rho/rho.trace())
        m, optimum = bound(links)
        bases = [qr(complex_gaussian(rng, (4, 4)))[0].T.reshape(4, 2, 2)
                 for _ in range(2)]
        mass, mean = 0., 0.
        for record in product(*bases):
            out = branch(links, record, np.eye(2), np.eye(2))
            p = out.trace().real
            mass += p
            mean += p*concurrence(out/p)
        close(mass, 1.)
        check(mean <= m*optimum+TOL, "mean concurrence")
    print("PASS  20 complete measurements with 16 outcomes each")


if __name__ == "__main__":
    random = np.random.default_rng(991)
    exact_checks()
    boundary_checks()
    two_run_checks()
    bell_checks(random)
    zero_checks()
    random_checks(random)
    complete_measurements(random)
