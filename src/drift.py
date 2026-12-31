"""Corrects the tide forecast with the made-up "Marlowe drift" method."""


def marlowe_drift(forecast: list[float], observed: list[float]) -> list[float]:
    """Shift the forecast by the average error of the observed hours."""
    if not observed:
        return forecast
    error = sum(o - f for o, f in zip(observed, forecast)) / len(observed)
    return [value + error for value in forecast]
