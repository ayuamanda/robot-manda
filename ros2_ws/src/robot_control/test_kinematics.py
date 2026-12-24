import math

import pytest
from kinematics import forward, integrate_pose, inverse, odometry_from_ticks, saturate

WHEEL_BASE = 0.30


def test_maju_lurus():
    v, w = forward(0.5, 0.5, WHEEL_BASE)

    assert v == pytest.approx(0.5)
    assert w == pytest.approx(0.0)


def test_putar_di_tempat():
    v, w = forward(-0.15, 0.15, WHEEL_BASE)

    assert v == pytest.approx(0.0)
    assert w == pytest.approx(1.0)


def test_integrasi_seperempat_lingkaran():
    x = y = theta = 0.0

    for _ in range(1000):
        x, y, theta = integrate_pose(
            x, y, theta, 0.0, math.pi / 2, 0.001
        )

    assert theta == pytest.approx(math.pi / 2, abs=1e-6)


def test_inverse_maju_lurus():
    vl, vr = inverse(0.5, 0.0, WHEEL_BASE)

    assert vl == pytest.approx(0.5)
    assert vr == pytest.approx(0.5)


def test_inverse_berbelok():
    vl, vr = inverse(0.4, 0.8, WHEEL_BASE)

    assert vl == pytest.approx(0.28)
    assert vr == pytest.approx(0.52)


def test_inverse_putar_di_tempat():
    vl, vr = inverse(0.0, 1.0, WHEEL_BASE)

    assert vl == pytest.approx(-0.15)
    assert vr == pytest.approx(0.15)


def test_saturasi_menjaga_rasio():
    vl, vr = saturate(0.5, 1.0, 0.8)

    assert vr == pytest.approx(0.8)
    assert vl / vr == pytest.approx(0.5)


def test_odometri_maju_satu_putaran():
    jarak, dtheta = odometry_from_ticks(360, 360, 360, 0.05, WHEEL_BASE)

    assert jarak == pytest.approx(2 * math.pi * 0.05)
    assert dtheta == pytest.approx(0.0)


def test_odometri_putar_di_tempat():
    jarak, dtheta = odometry_from_ticks(-360, 360, 360, 0.05, WHEEL_BASE)

    assert jarak == pytest.approx(0.0)
    assert dtheta == pytest.approx(4 * math.pi * 0.05 / WHEEL_BASE)
