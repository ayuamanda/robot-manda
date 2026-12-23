
import pytest

from kinematics import inverse


WHEEL_BASE = 0.30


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
