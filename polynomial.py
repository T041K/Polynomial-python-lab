# polynomial.py

class Polynomial:

    def __init__(self, *coefficients):
        self._iter_idx = 0

        if len(coefficients) == 0:
            self.coeffs = [0]
        elif len(coefficients) == 1:
            arg = coefficients[0]
            if isinstance(arg, Polynomial):
                self.coeffs = arg.coeffs.copy()
            elif isinstance(arg, dict):
                if not arg:
                    self.coeffs = [0]
                else:
                    max_deg = max(arg.keys())
                    self.coeffs = [0] * (max_deg + 1)
                    for deg, val in arg.items():
                        self.coeffs[deg] = val
            elif isinstance(arg, (list, tuple)):
                self.coeffs = list(arg) if arg else [0]
            elif isinstance(arg, (int, float)):
                self.coeffs = [arg]
            else:
                raise TypeError("Неподдерживаемый тип аргумента")
        else:
            self.coeffs = list(coefficients)

        while len(self.coeffs) > 1 and self.coeffs[-1] == 0:
            self.coeffs.pop()

    def __repr__(self):
        return f"Polynomial {self.coeffs}"

    def __str__(self):
        parts = []
        for deg in range(len(self.coeffs) - 1, -1, -1):
            val = self.coeffs[deg]
            if val == 0:
                continue

            abs_val = abs(val)
            if deg == 0:
                term = str(abs_val)
            elif deg == 1:
                term = "x" if abs_val == 1 else f"{abs_val}x"
            else:
                term = f"x^{deg}" if abs_val == 1 else f"{abs_val}x^{deg}"

            if not parts:
                parts.append(term if val > 0 else f"-{term}")
            else:
                parts.append(f" + {term}" if val > 0 else f" - {term}")

        return "".join(parts) if parts else "0"

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return False
        return self.coeffs == other.coeffs

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented

        max_len = max(len(self.coeffs), len(other.coeffs))
        res = []
        for i in range(max_len):
            a = self.coeffs[i] if i < len(self.coeffs) else 0
            b = other.coeffs[i] if i < len(other.coeffs) else 0
            res.append(a + b)
        return Polynomial(res)

    def __radd__(self, other):
        return self.__add__(other)

    def __neg__(self):
        return Polynomial([0 if c == 0 else -c for c in self.coeffs])

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self + (-other)

    def __rsub__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented
        return other - self

    def __call__(self, x):
        result = 0
        for deg, coeff in enumerate(self.coeffs):
            result += coeff * (x ** deg)
        return result

    def degree(self):
        return len(self.coeffs) - 1

    def der(self, d=1):
        if d <= 0:
            return Polynomial(self)

        res = self.coeffs.copy()
        for _ in range(d):
            if len(res) <= 1:
                return Polynomial(0)
            res = [res[i] * i for i in range(1, len(res))]
        return Polynomial(res)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented

        if self.coeffs == [0] or other.coeffs == [0]:
            return Polynomial(0)

        res = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(other.coeffs):
                res[i + j] += a * b
        return Polynomial(res)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __iter__(self):
        self._iter_idx = 0
        return self

    def __next__(self):
        if self._iter_idx < len(self.coeffs):
            pair = (self._iter_idx, self.coeffs[self._iter_idx])
            self._iter_idx += 1
            return pair
        raise StopIteration