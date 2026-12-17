# Individual project by Bishant Gharti Chhetri
import pytest

from evaluate_diagnostics import score_cases


def test_diagnostics_counts_flagged_errors_and_separates_unsupported():
    cases = [
        {"kind": "supported", "expected_category": "groceries"},
        {"kind": "supported", "expected_category": "transport"},
        {"kind": "supported", "expected_category": "bills"},
        {"kind": "ambiguous", "expected_category": ""},
        {"kind": "unsupported", "expected_category": ""},
    ]
    predictions = [
        {"predicted_category": "groceries", "needs_review": False},
        {"predicted_category": "shopping", "needs_review": True},
        {"predicted_category": "shopping", "needs_review": False},
        {"predicted_category": "bills", "needs_review": False},
        {"predicted_category": "transport", "needs_review": True},
    ]
    report = score_cases(cases, predictions)
    assert report["supported"]["support"] == 3
    assert report["supported"]["accuracy"] == pytest.approx(1 / 3)
    assert report["supported_review_count"] == 1
    assert report["supported_unflagged_errors"] == 1
    assert report["supported_unflagged_count"] == 2
    assert report["ambiguous_or_unsupported_count"] == 2
    assert report["ambiguous_or_unsupported_review_count"] == 1


def test_diagnostics_rejects_missing_predictions():
    with pytest.raises(ValueError, match="exactly one"):
        score_cases([{"kind": "supported", "expected_category": "groceries"}], [])


def test_diagnostics_rejects_absent_supported_cases():
    with pytest.raises(ValueError, match="At least one"):
        score_cases([], [])
