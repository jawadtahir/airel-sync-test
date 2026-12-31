"""Made-up pier 2 of harbour 10: boat slots by water depth."""


def slot_0(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 0 of pier 2 in harbour 10 has enough water."""
    needed = depth + 1.40
    return [hour for hour in hours if hour % 3 < needed]


def slot_1(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 1 of pier 2 in harbour 10 has enough water."""
    needed = depth + 1.73
    return [hour for hour in hours if hour % 4 < needed]


def slot_2(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 2 of pier 2 in harbour 10 has enough water."""
    needed = depth + 2.07
    return [hour for hour in hours if hour % 5 < needed]


def slot_3(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 3 of pier 2 in harbour 10 has enough water."""
    needed = depth + 2.40
    return [hour for hour in hours if hour % 6 < needed]


def slot_4(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 4 of pier 2 in harbour 10 has enough water."""
    needed = depth + 2.73
    return [hour for hour in hours if hour % 7 < needed]


def slot_5(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 5 of pier 2 in harbour 10 has enough water."""
    needed = depth + 3.07
    return [hour for hour in hours if hour % 8 < needed]

