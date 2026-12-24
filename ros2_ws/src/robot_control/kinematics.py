"""Kinematika robot differential drive."""

import math


def forward(
    v_left: float,
    v_right: float,
    wheel_base: float
) -> tuple[float, float]:
    """Mengubah kecepatan roda menjadi kecepatan linear dan angular robot."""

    v = (v_right + v_left) / 2.0
    w = (v_right - v_left) / wheel_base

    return v, w


def integrate_pose(
    x: float,
    y: float,
    theta: float,
    v: float,
    w: float,
    dt: float
) -> tuple[float, float, float]:
    """Memperbarui posisi robot menggunakan integrasi Euler."""

    x += v * math.cos(theta) * dt
    y += v * math.sin(theta) * dt

    theta = math.atan2(
        math.sin(theta + w * dt),
        math.cos(theta + w * dt)
    )

    return x, y, theta


def inverse(v: float, w: float, wheel_base: float) -> tuple[float, float]:
    """Konversi kecepatan linear dan angular robot menjadi kecepatan roda."""

    v_left = v - w * wheel_base / 2.0
    v_right = v + w * wheel_base / 2.0

    return v_left, v_right


def saturate(v_left: float, v_right: float, v_max: float) -> tuple[float, float]:
    """Skalakan kedua roda secara proporsional agar tidak melebihi v_max."""
    peak = max(abs(v_left), abs(v_right))
    if peak <= v_max:
        return v_left, v_right
    k = v_max / peak
    return v_left * k, v_right * k


def odometry_from_ticks(
    ticks_l: int,
    ticks_r: int,
    ticks_per_rev: int,
    wheel_radius: float,
    wheel_base: float,
) -> tuple[float, float]:
    """Tick encoder -> jarak tempuh pusat robot (m) dan perubahan arah (rad)."""
    if ticks_per_rev <= 0 or wheel_base <= 0:
        raise ValueError("ticks_per_rev dan wheel_base harus positif")
    meter_per_tick = 2.0 * math.pi * wheel_radius / ticks_per_rev
    d_left = ticks_l * meter_per_tick
    d_right = ticks_r * meter_per_tick
    return (d_right + d_left) / 2.0, (d_right - d_left) / wheel_base
