"""Made-up pier 3 of harbour 4: boat slots by water depth."""


def slot_0(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 0 of pier 3 in harbour 4 has enough water."""
    needed = depth + 1.00
    return [hour for hour in hours if hour % 3 < needed]


def slot_1(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 1 of pier 3 in harbour 4 has enough water."""
    needed = depth + 1.33
    return [hour for hour in hours if hour % 4 < needed]


def slot_2(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 2 of pier 3 in harbour 4 has enough water."""
    needed = depth + 1.67
    return [hour for hour in hours if hour % 5 < needed]


def slot_3(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 3 of pier 3 in harbour 4 has enough water."""
    needed = depth + 2.00
    return [hour for hour in hours if hour % 6 < needed]


def slot_4(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 4 of pier 3 in harbour 4 has enough water."""
    needed = depth + 2.33
    return [hour for hour in hours if hour % 7 < needed]


def slot_5(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 5 of pier 3 in harbour 4 has enough water."""
    needed = depth + 2.67
    return [hour for hour in hours if hour % 8 < needed]

