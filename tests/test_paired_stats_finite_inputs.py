"""Non-finite or non-numeric deltas must not yield a spurious p-value or CI."""
import pytest

from protocol.paired_stats import (
    bootstrap_ci,
    clustered_bootstrap_ci,
    paired_permutation_pvalue,
)

BAD = [float("nan"), float("inf"), float("-inf"), True, "0.5", None]


@pytest.mark.parametrize("bad", BAD)
def test_permutation_flat_rejects_bad_delta(bad):
    with pytest.raises(ValueError):
        paired_permutation_pvalue([bad, 0.5, 0.5])


@pytest.mark.parametrize("bad", BAD)
def test_permutation_clustered_rejects_bad_delta(bad):
    with pytest.raises(ValueError):
        paired_permutation_pvalue({"a": [bad], "b": [0.5]})


@pytest.mark.parametrize("bad", BAD)
def test_clustered_bootstrap_rejects_bad_value(bad):
    with pytest.raises(ValueError):
        clustered_bootstrap_ci({"a": [bad], "b": [1.0]}, n_boot=10)


@pytest.mark.parametrize("bad", BAD)
def test_bootstrap_rejects_bad_value(bad):
    with pytest.raises(ValueError):
        bootstrap_ci([bad, 1.0], n_boot=10)


def test_finite_inputs_unchanged():
    assert paired_permutation_pvalue([0.0, 0.0]) == 1.0
    assert paired_permutation_pvalue({"a": [1, 0], "b": [0.5]}, n_perm=50) > 0
    assert bootstrap_ci([]) == (0.0, 0.0)
    assert clustered_bootstrap_ci({}) == (0.0, 0.0)


def test_clustered_bootstrap_single_cluster_interval_is_degenerate():
    """Pins why callers must report an unavailable status below two clusters."""
    low, high = clustered_bootstrap_ci({"only": [0.2, 0.4]}, n_boot=50)
    assert low == high == pytest.approx(0.3)
