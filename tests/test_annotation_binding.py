"""Bind a private annotation selection to the exact visible packet content."""

from copy import deepcopy

import pytest

from label_plane import annotation_protocol as protocol


def freeze(kind='primary_outcome'):
    rows = [dict(episode_id=f'e-{i}', presented_text=f'Keep café condition {i}.',
                 generated_acceptance_criteria=f'Reject after {i + 5} minutes.',
                 reference_constraints=[f'Reject after {i + 5} minutes.'],
                 variant='hidden-condition', model_id='hidden-provider') for i in range(3)]
    freezer = protocol.freeze_blinded_tasks if kind == 'requirement' else protocol.freeze_blinded_outcome_tasks
    return rows, freezer


@pytest.mark.parametrize('kind,field,value', [
    ('requirement', 'presented_text', 'Changed requirement.'),
    ('primary_outcome', 'generated_acceptance_criteria', 'Accept expired requests.'),
    ('primary_outcome', 'reference_constraints', ['Reject after ten minutes.']),
])
def test_visible_content_changes_cannot_reuse_the_same_selection_hash(kind, field, value):
    rows, freezer = freeze(kind)
    tasks, before = freezer(rows, seed=17)
    changed = deepcopy(rows)
    changed[0][field] = value
    other_tasks, after = freezer(changed, seed=17)
    assert tasks != other_tasks
    assert before['duplicate_item_ids'] == after['duplicate_item_ids']
    assert before['selection_sha256'] != after['selection_sha256']


@pytest.mark.parametrize('kind', ['requirement', 'primary_outcome'])
def test_binding_is_stable_across_source_order_and_hidden_metadata(kind):
    rows, freezer = freeze(kind)
    tasks, selection = freezer(rows, seed=17)
    changed = deepcopy(list(reversed(rows)))
    for row in changed:
        row.update(variant='different-condition', model_id='different-provider', oracle_label='hidden')
    assert freezer(changed, seed=17) == (tasks, selection)
    protocol.validate_annotation_packet_binding(tasks, selection)


@pytest.mark.parametrize('kind,field,value', [
    ('requirement', 'presented_text', 'Changed requirement.'),
    ('primary_outcome', 'generated_acceptance_criteria', 'Changed artifact.'),
    ('primary_outcome', 'reference_constraints', ['Changed reference.']),
    ('primary_outcome', 'rubric_version', 'changed-rubric'),
    ('primary_outcome', 'duplicate_subset', False),
])
def test_packet_tampering_is_detected(kind, field, value):
    rows, freezer = freeze(kind)
    tasks, selection = freezer(rows, fraction=1)
    changed = deepcopy(tasks)
    changed[0][field] = value
    with pytest.raises(ValueError, match='packet binding'):
        protocol.validate_annotation_packet_binding(changed, selection)


@pytest.mark.parametrize('mutation', ['order', 'missing', 'extra'])
def test_packet_sequence_tampering_is_detected(mutation):
    rows, freezer = freeze()
    tasks, selection = freezer(rows)
    changed = list(reversed(tasks)) if mutation == 'order' else tasks[:-1] if mutation == 'missing' else tasks + [tasks[0]]
    with pytest.raises(ValueError, match='packet binding'):
        protocol.validate_annotation_packet_binding(changed, selection)


@pytest.mark.parametrize('field,value', [('item_count', 99), ('duplicate_subset_seed', 99),
    ('selection_sha256', '0' * 64), ('annotation_tasks_sha256', '0' * 64)])
def test_manifest_tampering_is_detected(field, value):
    rows, freezer = freeze()
    tasks, selection = freezer(rows)
    changed = dict(selection, **{field: value})
    with pytest.raises(ValueError, match='binding|checksum'):
        protocol.validate_annotation_packet_binding(tasks, changed)


def test_legacy_selection_is_not_silently_treated_as_content_bound():
    rows, freezer = freeze()
    tasks, selection = freezer(rows)
    legacy = {k: v for k, v in selection.items() if k != 'annotation_tasks_sha256'}
    with pytest.raises(ValueError, match='packet binding'):
        protocol.validate_annotation_packet_binding(tasks, legacy)
