import pytest

from app.domain.scoring import confidence_score, priority_for, risk_score


def test_documented_confidence_example():
    assert confidence_score(0.9, 1.0, 0.8, 0.5, 1.0) == 84


def test_documented_risk_example():
    assert risk_score(80, 75, 60, 50, 70) == 69


@pytest.mark.parametrize(
    ("score", "priority"),
    [
        (90, "P1_CRITICAL"),
        (79, "P2_HIGH"),
        (58, "P3_MEDIUM"),
        (40, "P4_LOW"),
        (10, "P5_INFORMATIONAL"),
    ],
)
def test_priority_bands(score, priority):
    assert priority_for(score) == priority


def test_score_rejects_out_of_range_factors():
    with pytest.raises(ValueError):
        risk_score(101, 1, 1, 1, 1)
