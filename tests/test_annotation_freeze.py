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


@pytest.mark.parametrize('value', [True, 1, -2.5, float('nan'), float('inf')])
def test_primary_outcome_constructor_rejects_nontext_with_validation_error(value):
    from label_plane.annotation_protocol import BlindedOutcomeTask

    with pytest.raises(ValueError, match='generated artifact'):
        BlindedOutcomeTask(item_id='e-1', generated_acceptance_criteria=value,
                           reference_constraints=('Reject expired requests.',))


@pytest.mark.parametrize('field', ['generated_acceptance_criteria', 'artifact'])
@pytest.mark.parametrize('value', [True, 1, -2.5, float('nan'), float('inf')])
def test_primary_outcome_rejects_nontext_scalars_before_coercion(field, value):
    from label_plane.annotation_protocol import freeze_blinded_outcome_tasks

    with pytest.raises(ValueError, match='generated artifact'):
        freeze_blinded_outcome_tasks([{'episode_id': 'e-1', field: value,
                                      'reference_constraints': ['Reject expired requests.']}])


@pytest.mark.parametrize('field', ['generated_acceptance_criteria', 'artifact'])
@pytest.mark.parametrize('artifact', ['Reject expired café requests.',
    {'criterion': 'Reject expired café requests.', 'threshold': 5, 'enabled': True},
    ['Reject expired café requests.', {'threshold': 5}],
    ('Reject expired café requests.',)])
def test_primary_outcome_preserves_text_and_structured_artifacts(field, artifact):
    import json
    from label_plane.annotation_protocol import freeze_blinded_outcome_tasks

    tasks, selection = freeze_blinded_outcome_tasks([
        {'episode_id': 'e-1', field: artifact,
         'reference_constraints': ['Reject expired requests.']}])
    expected = artifact if isinstance(artifact, str) else json.dumps(
        artifact, ensure_ascii=False, indent=2, sort_keys=True)
    assert tasks[0]['generated_acceptance_criteria'] == expected
    assert selection['item_count'] == 1
    assert tasks[0]['reference_constraints'] == ['Reject expired requests.']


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


@pytest.mark.parametrize('task_kind', ['requirement', 'primary_outcome'])
@pytest.mark.parametrize('id_field', ['episode_id', 'item_id'])
@pytest.mark.parametrize('identifier', [' e-1', 'e-1 ', 'e-1\t', 1, True])
def test_annotation_selection_rejects_ids_that_cannot_match_visible_packets(task_kind, id_field, identifier):
    from label_plane.annotation_protocol import freeze_blinded_tasks, freeze_blinded_outcome_tasks
    prepare=freeze_blinded_tasks if task_kind=='requirement' else freeze_blinded_outcome_tasks
    row={id_field:identifier,'presented_text':'Keep the expiry condition.',
         'generated_acceptance_criteria':'Reject expired requests.',
         'reference_constraints':['Reject expired requests.']}
    with pytest.raises(ValueError,match='canonical'):
        prepare([row],fraction=1)


@pytest.mark.parametrize('task_kind', ['requirement', 'primary_outcome'])
def test_duplicate_selection_ids_exactly_match_visible_packet_ids(task_kind):
    from label_plane.annotation_protocol import freeze_blinded_tasks, freeze_blinded_outcome_tasks
    prepare=freeze_blinded_tasks if task_kind=='requirement' else freeze_blinded_outcome_tasks
    rows=[{'item_id':identifier,'presented_text':'Keep the expiry condition.',
           'generated_acceptance_criteria':'Reject expired requests.',
           'reference_constraints':['Reject expired requests.']}
          for identifier in ['item-café','e-2','e-3']]
    tasks,selection=prepare(rows,fraction=.5,seed=17)
    assert set(selection['duplicate_item_ids']) == {t['item_id'] for t in tasks if t['duplicate_subset']}
    assert {t['item_id'] for t in tasks} == {r['item_id'] for r in rows}
    assert prepare(list(reversed(rows)),fraction=.5,seed=17) == (tasks,selection)


@pytest.mark.parametrize("field,value", [
    ("condition", "defective"),
    ("provider_name", "provider-under-test"),
    ("terminal_label", "lost"),
    ("trace", {"T4": "terminal evidence"}),
    ("metadata", {"variant": "clean", "oracle_label": "preserved"}),
    ("future_extension", "unreviewed"),
])
def test_requirement_packet_validator_rejects_unreviewed_extra_fields(field, value):
    from label_plane.annotation_protocol import validate_blinded_payload

    tasks, _ = freeze_blinded_tasks([
        {"item_id": "item-café", "presented_text": "Reject expired requests."}
    ], fraction=1)
    packet = {**tasks[0], field: value}
    before = json.dumps(packet, ensure_ascii=False, sort_keys=True)
    with pytest.raises(ValueError, match="invalid field set"):
        validate_blinded_payload(packet)
    assert json.dumps(packet, ensure_ascii=False, sort_keys=True) == before


def test_requirement_packet_validator_preserves_the_frozen_payload_contract():
    from label_plane.annotation_protocol import validate_blinded_payload

    tasks, selection = freeze_blinded_tasks([
        {"item_id": "item-café", "presented_text": "Preserve café names.\nReject expired requests.",
         "condition": "defective", "metadata": {"oracle_label": "lost"}}
    ], fraction=1, seed=17)
    packet = tasks[0]
    assert set(packet) == {"item_id", "presented_text", "rubric_version", "duplicate_subset"}
    before = json.dumps(packet, ensure_ascii=False, sort_keys=True)
    validate_blinded_payload(packet)
    assert json.dumps(packet, ensure_ascii=False, sort_keys=True) == before
    assert packet["presented_text"] == "Preserve café names.\nReject expired requests."
    assert selection["duplicate_item_ids"] == [packet["item_id"]]


@pytest.mark.parametrize("task_kind", ["requirement", "outcome"])
@pytest.mark.parametrize("field,value", [
    ("item_id", None),
    ("item_id", {"variant": "defective"}),
    ("text", None),
    ("text", {"oracle_label": "lost"}),
    ("text", " \t"),
    ("rubric_version", {"provider": "secret"}),
    ("rubric_version", ""),
    ("duplicate_subset", "false"),
    ("duplicate_subset", 0),
    ("duplicate_subset", 1),
])
def test_blinded_payload_validators_reject_invalid_scalar_values(task_kind, field, value):
    from label_plane.annotation_protocol import (
        BlindedAnnotationTask, BlindedOutcomeTask,
        validate_blinded_payload, validate_blinded_outcome_payload,
    )
    if task_kind == "requirement":
        payload = BlindedAnnotationTask("item-café", "Reject expired requests.", "rubric-v3").to_annotation_payload()
        validate = validate_blinded_payload
        text_field = "presented_text"
    else:
        payload = BlindedOutcomeTask("item-café", "Reject expired requests.",
            ("Reject after five minutes.",)).to_annotation_payload()
        validate = validate_blinded_outcome_payload
        text_field = "generated_acceptance_criteria"
    payload[text_field if field == "text" else field] = value
    before = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    with pytest.raises(ValueError, match="non-empty text scalar|boolean"):
        validate(payload)
    assert json.dumps(payload, ensure_ascii=False, sort_keys=True) == before


@pytest.mark.parametrize("duplicate", [False, True])
def test_blinded_scalar_validation_preserves_valid_visible_content(duplicate):
    from label_plane.annotation_protocol import (
        BlindedAnnotationTask, BlindedOutcomeTask,
        validate_blinded_payload, validate_blinded_outcome_payload,
    )
    text = " Preserve café names.\nReject expired requests. "
    packets = [
        (BlindedAnnotationTask("item-café", text, "rubric-v3", duplicate).to_annotation_payload(), validate_blinded_payload),
        (BlindedOutcomeTask("item-café", text, ("Reject after five minutes.",),
            duplicate_subset=duplicate).to_annotation_payload(), validate_blinded_outcome_payload),
    ]
    for packet, validate in packets:
        before = json.dumps(packet, ensure_ascii=False, sort_keys=True)
        validate(packet)
        assert json.dumps(packet, ensure_ascii=False, sort_keys=True) == before
        assert packet["duplicate_subset"] is duplicate


@pytest.mark.parametrize('text_field', ['presented_text', 'requirement_text', 'prompt'])
@pytest.mark.parametrize('value', [
    {'variant': 'defective', 'oracle_label': 'lost'},
    ['Reject expired requests.', {'model_id': 'hidden-provider'}],
    42,
    True,
])
def test_requirement_freeze_rejects_nontext_source_before_coercion(text_field, value):
    record = {'item_id': 'item-1', text_field: value}
    before = json.dumps(record, ensure_ascii=False, sort_keys=True)
    with pytest.raises(ValueError, match='text scalar'):
        freeze_blinded_tasks([record], fraction=1)
    assert json.dumps(record, ensure_ascii=False, sort_keys=True) == before


@pytest.mark.parametrize('text_field', ['presented_text', 'requirement_text', 'prompt'])
def test_requirement_freeze_preserves_text_aliases_and_visible_content(text_field):
    text = ' Preserve café names.\nReject expired requests. '
    tasks, selection = freeze_blinded_tasks([
        {'item_id': 'item-1', text_field: text, 'metadata': {'variant': 'defective'}}
    ], fraction=1)
    assert tasks[0]['presented_text'] == text
    assert tasks[0]['duplicate_subset'] is True
    assert selection['duplicate_item_ids'] == ['item-1']
    assert set(tasks[0]) == {'item_id', 'presented_text', 'rubric_version', 'duplicate_subset'}
