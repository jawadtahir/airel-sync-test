"""Made-up pier 0 of harbour 11: boat slots by water depth."""


def slot_0(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 0 of pier 0 in harbour 11 has enough water."""
    needed = depth + 1.10
    return [hour for hour in hours if hour % 3 < needed]


def slot_1(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 1 of pier 0 in harbour 11 has enough water."""
    needed = depth + 1.43
    return [hour for hour in hours if hour % 4 < needed]


def slot_2(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 2 of pier 0 in harbour 11 has enough water."""
    needed = depth + 1.77
    return [hour for hour in hours if hour % 5 < needed]


def slot_3(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 3 of pier 0 in harbour 11 has enough water."""
    needed = depth + 2.10
    return [hour for hour in hours if hour % 6 < needed]


def slot_4(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 4 of pier 0 in harbour 11 has enough water."""
    needed = depth + 2.43
    return [hour for hour in hours if hour % 7 < needed]


def slot_5(depth: float, hours: list[float]) -> list[float]:
    """Hours at which slot 5 of pier 0 in harbour 11 has enough water."""
    needed = depth + 2.77
    return [hour for hour in hours if hour % 8 < needed]

