import numpy as np

def make_hours() -> list[int]:
    a = np.arange(0, 22, 3)
    return a.tolist()

def vector_report(values: list[float]) -> dict:
    a = np.asarray(values, dtype=float)
    return {
        "third": a[2].item(),
        "last": a[-1].item(),
        "middle": a[2:6].tolist(),
        "every_second": a[::2].tolist(),
        "reversed": a[::-1].tolist()
    }

def change_vector(values: list[float]) -> list[float]:
    a = np.asarray(values).copy()
    a[2:5] = 99
    a[::2] = -1
    return a.tolist()

def cap_above(values: list[float], limit: float) -> list[float]:
    a = np.asarray(values).copy()
    m = a > limit
    a[m] = limit
    return a.tolist()
def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    a = np.asarray(values)
    f = a * 9 / 5 + 32
    return f.tolist()