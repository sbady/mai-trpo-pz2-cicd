"""Планирование отрезков рабочего времени в минутах."""


def total_minutes(blocks: list[int]) -> int:
    """Сложить длительность рабочих блоков."""
    if any(minutes < 0 for minutes in blocks):
        raise ValueError("Длительность блока не может быть отрицательной")
    return sum(blocks)


def split_minutes(minutes: int) -> tuple[int, int]:
    """Разложить длительность на полные часы и остаток минут."""
    return divmod(total_minutes([minutes]), 60)
