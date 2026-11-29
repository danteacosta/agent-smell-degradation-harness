from __future__ import annotations

import json
import pytest

from label_plane.annotation_protocol import freeze_blinded_tasks


def test_freeze_blinded_tasks_is_outcome_blind_and_reproducible() -> None:
    records = [
        {
            "episode_id": f"episode-{index}",
            "presented_text": f"Visible annotation material {index}.",
            "variant": "smelly",
            "oracle_label": "degraded",
            "model_id": "provider-secret",
            "artifact": {"terminal": True},
        }
        for index in range(10)
    ]

    tasks_a, selection_a = freeze_blinded_tasks(records, fraction=0.2, seed=17)
    tasks_b, selection_b = freeze_blinded_tasks(
        list(reversed(records)),
        fraction=0.2,
        seed=17,
    )

    assert tasks_a == tasks_b
    assert selection_a == selection_b
    assert selection_a["duplicate_item_count"] == 2
    assert all(task["duplicate_subset"] is (task["item_id"] in selection_a["duplicate_item_ids"]) for task in tasks_a)
    for task in tasks_a:
        assert "variant" not in task
        assert "oracle_label" not in task
        assert "model_id" not in task
        assert "artifact" not in task


def test_primary_outcome_packets_show_artifact_and_reference_without_condition() -> None:
    from label_plane.annotation_protocol import freeze_blinded_outcome_tasks

    tasks, selection = freeze_blinded_outcome_tasks(
        [
            {
                "episode_id": "e-1",
                "artifact": {"criterion": "reject after 5 minutes"},
                "reference_constraints": ["reject after 5 minutes"],
                "variant": "smelly",
                "defect_family": "incompleteness_missing_condition",
                "oracle_label": "degraded",
                "model_id": "gpt-secret",
            }
        ],
        fraction=0.2,
        seed=0,
    )

    assert selection["task_kind"] == "primary_outcome"
    assert tasks[0]["generated_acceptance_criteria"].startswith("{")
    assert tasks[0]["reference_constraints"] == ["reject after 5 minutes"]
    assert "variant" not in tasks[0]
    assert "defect_family" not in tasks[0]
    assert "oracle_label" not in tasks[0]
    assert "model_id" not in tasks[0]
    assert "artifact" not in tasks[0]


@pytest.mark.parametrize('value', [None, False, 3, {'variant':'defective','oracle_label':'severe'}, ['nested']])
@pytest.mark.parametrize('boundary', ['constructor', 'record', 'payload'])
def test_primary_reference_constraints_reject_nontext_without_stringifying(value, boundary):
    from label_plane.annotation_protocol import (
        BlindedOutcomeTask, freeze_blinded_outcome_tasks, validate_blinded_outcome_payload,
    )
    with pytest.raises(ValueError, match='reference constraints'):
        if boundary == 'constructor':
            BlindedOutcomeTask(item_id='e-1',generated_acceptance_criteria='Reject expired requests.',
                               reference_constraints=(value,))
        elif boundary == 'record':
            freeze_blinded_outcome_tasks([{'episode_id':'e-1',
                'generated_acceptance_criteria':'Reject expired requests.',
                'reference_constraints':[value]}])
        else:
            payload=BlindedOutcomeTask(item_id='e-1',generated_acceptance_criteria='Reject expired requests.',
                reference_constraints=('Reject expired requests.',)).to_annotation_payload()
            payload['reference_constraints']=[value]
            validate_blinded_outcome_payload(payload)


@pytest.mark.parametrize('references', ['Reject after five minutes.', ['Reject after five minutes.','Preserve café names.']])
def test_primary_text_references_preserve_original_content(references):
    from label_plane.annotation_protocol import freeze_blinded_outcome_tasks
    tasks,_=freeze_blinded_outcome_tasks([{'episode_id':'e-1',
        'generated_acceptance_criteria':'Reject expired requests.',
        'independent_reference_constraints':references}])
    assert tasks[0]['reference_constraints'] == ([references] if isinstance(references,str) else references)
