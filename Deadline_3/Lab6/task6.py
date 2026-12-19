from fractions import Fraction


class Frange:
    def __init__(self, start, stop, step):
        if step == 0:
            raise ValueError("Шаг не может быть равен нулю")

        self._start = start
        self._current = Fraction(str(start))
        self._stop = Fraction(str(stop))
        self._step = Fraction(str(step))
        self._value_type = float if isinstance(start + step, float) else int
        self._first = True

    def __iter__(self):
        return self

    def __next__(self):
        current = self._current
        if self._step > 0 and current >= self._stop:
            raise StopIteration
        if self._step < 0 and current <= self._stop:
            raise StopIteration

        self._current += self._step
        if self._first:
            self._first = False
            return self._start
        return self._value_type(current)


if __name__ == "__main__":
    for x in Frange(1, 3, 0.5):
        print(x)
