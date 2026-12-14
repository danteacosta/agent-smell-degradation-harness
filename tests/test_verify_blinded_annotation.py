"""Private handoff verification must be anchored, fail closed, and read only."""

import json
from pathlib import Path
import sys

import pytest

from label_plane import annotation_protocol as protocol
from scripts import verify_blinded_annotation as verify


def handoff(tmp_path, kind='primary_outcome', format='jsonl'):
    rows = [dict(episode_id=f'e-{i}', presented_text='Preserve café expiry.',
                 generated_acceptance_criteria='Reject expired café requests.',
                 reference_constraints=['Reject after five minutes.']) for i in range(3)]
    freezer = protocol.freeze_blinded_tasks if kind == 'requirement' else protocol.freeze_blinded_outcome_tasks
    tasks, manifest = freezer(rows, fraction=1)
    task_path, manifest_path = tmp_path/('tasks.' + format), tmp_path/'selection.json'
    task_path.write_text(('\n'.join(json.dumps(t, ensure_ascii=False) for t in tasks) + '\n')
                         if format == 'jsonl' else json.dumps(tasks, ensure_ascii=False), encoding='utf-8')
    manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
    return task_path, manifest_path, tasks, manifest


def invoke(monkeypatch, tasks, manifest, expected):
    monkeypatch.setattr(sys, 'argv', ['verify_blinded_annotation', '--tasks', str(tasks),
        '--manifest', str(manifest), '--expected-selection-sha256', expected])
    return verify.main()


@pytest.mark.parametrize('kind', ['requirement', 'primary_outcome'])
@pytest.mark.parametrize('format', ['json', 'jsonl'])
def test_valid_private_handoff_is_read_only_and_does_not_print_material(kind, format, tmp_path, monkeypatch, capsys):
    tasks, manifest, _, selection = handoff(tmp_path, kind, format)
    before = {p: p.read_bytes() for p in (tasks, manifest)}
    assert invoke(monkeypatch, tasks, manifest, selection['selection_sha256']) == 0
    output = capsys.readouterr().out
    assert json.loads(output)['status'] == 'binding_verified'
    assert json.loads(output)['item_count'] == 3
    assert 'café' not in output and 'reference_constraints' not in output
    assert all(p.read_bytes() == content for p, content in before.items())
    assert set(tmp_path.iterdir()) == set(before)


@pytest.mark.parametrize('case', ['changed_task', 'changed_manifest', 'both_rehashed',
    'wrong_receipt', 'blank_receipt', 'invalid_receipt', 'legacy', 'duplicate_task_key',
    'duplicate_manifest_key', 'scalar_tasks', 'scalar_manifest', 'empty_tasks', 'missing_tasks',
    'missing_manifest', 'unsupported_kind', 'bad_count', 'duplicate_ids', 'leaked_field',
    'wrong_rubric', 'wrong_duplicate_ids'])
def test_invalid_handoff_never_emits_success_or_modifies_files(case, tmp_path, monkeypatch, capsys):
    task_path, manifest_path, tasks, selection = handoff(tmp_path, format='json')
    expected = selection['selection_sha256']
    if case in ('changed_task', 'both_rehashed'):
        tasks[0]['generated_acceptance_criteria'] = 'Accept expired requests.'
    elif case == 'changed_manifest':
        selection['duplicate_subset_seed'] = 99
    elif case in ('wrong_receipt', 'blank_receipt', 'invalid_receipt'):
        expected = {'wrong_receipt': '0' * 64, 'blank_receipt': '', 'invalid_receipt': 'x' * 64}[case]
    elif case == 'legacy':
        del selection['annotation_tasks_sha256']
    elif case == 'unsupported_kind':
        selection['task_kind'] = 'unknown'
    elif case == 'bad_count':
        selection['item_count'] = True
    elif case == 'duplicate_ids':
        tasks[1]['item_id'] = tasks[0]['item_id']
    elif case == 'leaked_field':
        tasks[0]['model_id'] = 'private-model'
    elif case == 'wrong_rubric':
        tasks[0]['rubric_version'] = 'wrong-version'
    elif case == 'wrong_duplicate_ids':
        selection['duplicate_item_ids'] = []
    task_path.write_text(json.dumps(tasks), encoding='utf-8')
    manifest_path.write_text(json.dumps(selection), encoding='utf-8')
    if case == 'both_rehashed':
        selection['annotation_tasks_sha256'] = protocol._canonical_sha256(tasks)
        selection['selection_sha256'] = protocol._canonical_sha256(
            {k: v for k, v in selection.items() if k != 'selection_sha256'})
        manifest_path.write_text(json.dumps(selection), encoding='utf-8')
    elif case == 'duplicate_task_key':
        task_path.write_text(task_path.read_text().replace('"item_id": "e-0"',
                            '"item_id": "e-0", "item_id": "e-0"'), encoding='utf-8')
    elif case == 'duplicate_manifest_key':
        manifest_path.write_text('{"schema_version":"annotation-selection/v1",' +
                                 manifest_path.read_text()[1:], encoding='utf-8')
    elif case in ('scalar_tasks', 'empty_tasks'):
        task_path.write_text('1' if case == 'scalar_tasks' else '[]', encoding='utf-8')
    elif case == 'scalar_manifest':
        manifest_path.write_text('1', encoding='utf-8')
    elif case.startswith('missing_'):
        (task_path if case == 'missing_tasks' else manifest_path).unlink()
    before = {p: p.read_bytes() for p in tmp_path.iterdir()}
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, task_path, manifest_path, expected)
    assert error.value.code == 1
    assert not capsys.readouterr().out
    assert set(tmp_path.iterdir()) == set(before)
    assert all(p.read_bytes() == content for p, content in before.items())


@pytest.mark.parametrize('field', ['tasks', 'manifest'])
def test_repository_paths_are_rejected_before_read(field, tmp_path):
    task_path, manifest_path, _, selection = handoff(tmp_path)
    inside = verify.REPOSITORY_ROOT/'must-not-read-private-material.json'
    with pytest.raises(ValueError, match='outside the repository'):
        verify.verify_handoff(inside if field == 'tasks' else task_path,
                              inside if field == 'manifest' else manifest_path,
                              selection['selection_sha256'])
