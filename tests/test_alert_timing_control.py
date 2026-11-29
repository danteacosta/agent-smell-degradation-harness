from eval.alert_timing_control import timing_by_label


def ep(i, defect, alerts, terminal=100):
    stages = [{"stage": s, "available_ms": 10 * (k + 1), "alert": a, "cost_microusd": 0}
              for k, (s, a) in enumerate(zip(("T1", "T2", "T3"), alerts))]
    return {"episode_id": i, "intent_id": i, "terminal_ms": terminal, "terminal_defect": defect, "stages": stages}


def test_stage_profiles_are_separated_by_label():
    rows = [ep("a", True, (False, True, False)), ep("b", True, (True, False, False)),
            ep("c", False, (True, False, False)), ep("d", False, (False, False, False)),
            ep("e", None, (False, False, True))]
    g = timing_by_label(rows)["groups"]
    assert g["defective"]["first_alert_stage_counts"] == {"T1": 1, "T2": 1, "T3": 0}
    assert g["defective"]["median_lead_time_ms"] == 85
    assert g["nondefective"]["alert_rate_prefix_complete"] == 0.5
    assert g["unlabeled"]["first_alert_stage_counts"]["T3"] == 1


def test_prefix_incomplete_alerts_are_excluded_not_counted():
    row = ep("a", True, (False, True, False))
    row["stages"] = [row["stages"][1]]  # T2 alert but T1 missing
    g = timing_by_label([row])["groups"]["defective"]
    assert g["alerted_prefix_complete"] == 0 and g["alerted_prefix_incomplete_excluded"] == 1


def test_report_approves_nothing():
    assert timing_by_label([ep("a", True, (True, True, True))])["approves_nothing"] is True
