
def inverse(v: float, w: float, wheel_base: float) -> tuple[float, float]:
    """Konversi kecepatan linear dan angular robot menjadi kecepatan roda."""

    v_left = v - w * wheel_base / 2.0
    v_right = v + w * wheel_base / 2.0

    return v_left, v_right
