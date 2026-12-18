import pytest

from eval.calibration import CalibrationError, evaluate_threshold, fit_threshold, select_family

NAN = float("nan")
INF = float("inf")


@pytest.mark.parametrize("bad", [NAN, INF, -INF, True, "0.5", None])
def test_fit_threshold_rejects_non_finite_or_non_numeric_scores(bad):
    with pytest.raises(CalibrationError, match="finite real"):
        fit_threshold([0.9, bad, 0.2, 0.8, 0.1], [1, 0, 1, 0, 0])


@pytest.mark.parametrize("bad", [NAN, INF, True])
def test_evaluate_threshold_rejects_bad_scores_and_thresholds(bad):
    with pytest.raises(CalibrationError, match="finite real"):
        evaluate_threshold([0.9, bad, 0.2], [1, 0, 1], 0.5)
    with pytest.raises(CalibrationError, match="threshold"):
        evaluate_threshold([0.9, 0.3, 0.2], [1, 0, 1], bad)


def test_select_family_rejects_nan_scores():
    with pytest.raises(CalibrationError, match="finite real"):
        select_family({"a": [0.9, NAN, 0.2, 0.1]}, [1, 0, 1, 0])


def test_finite_input_is_unchanged():
    assert fit_threshold([0.9, 0.3, 0.2, 0.8, 0.1], [1, 0, 1, 0, 0])["threshold"] == 0.9
    assert evaluate_threshold([0.9, 0.3, 0.2], [1, 0, 1], 0.5)["tp"] == 1
