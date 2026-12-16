"""Private annotation export must preserve unambiguous source evidence."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import pytest

from scripts import prepare_blinded_annotation as prepare


@pytest.mark.parametrize('format', ['json', 'jsonl'])
@pytest.mark.parametrize('members', [
    '"reference_constraints":["expiry", "role"],"reference_constraints":["role"]',
    '"episode_id":"first","episode_id":"second"',
    '"episode_id":"same","episode_id":"same"',
    '"generated_acceptance_criteria":"expiry","generated_acceptance_criteria":"role"',
    '"artifact":{"condition":"expiry","condition":"role"}',
    r'"reference_constraints":["expiry"],"reference_\u0063onstraints":["role"]',
])
def test_duplicate_source_members_fail_before_export(
    format, members, tmp_path, monkeypatch, capsys,
):
    record = '{' + members + '}'
    source = tmp_path / ('episodes.' + format)
    source.write_text('[' + record + ']' if format == 'json' else record + '\n', encoding='utf-8')
    original = source.read_bytes()
    with pytest.raises(ValueError, match='duplicate JSON object member'):
        prepare._load_records(source)
    tasks, manifest = tmp_path/'tasks.jsonl', tmp_path/'selection.json'
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, source, tasks, manifest)
    assert error.value.code == 1
    assert 'prepared' not in capsys.readouterr().out
    assert not tasks.exists() and not manifest.exists()
    assert source.read_bytes() == original


def test_duplicate_envelope_records_are_rejected(tmp_path):
    source = tmp_path/'episodes.json'
    source.write_text('{"records":[{"episode_id":"first"}],"records":[]}', encoding='utf-8')
    with pytest.raises(ValueError, match='duplicate JSON object member: records'):
        prepare._load_records(source)


@pytest.mark.parametrize('format', ['json', 'jsonl'])
def test_distinct_nested_members_and_repeated_array_values_remain_valid(format, tmp_path):
    records = [{'episode_id': 'café', 'artifact': {'left': {'id': 'same'},
                'right': {'id': 'same'}}, 'reference_constraints': ['expiry', 'expiry']}]
    source = tmp_path/('episodes.' + format)
    source.write_text(json.dumps(records if format == 'json' else records[0], ensure_ascii=False), encoding='utf-8')
    original = source.read_bytes()
    assert prepare._load_records(source) == records
    assert source.read_bytes() == original


@pytest.mark.parametrize('field', ['generated_acceptance_criteria', 'artifact'])
@pytest.mark.parametrize('value', [True, 1, -2.5])
def test_primary_export_rejects_nontext_artifact_without_outputs(
    field, value, tmp_path, monkeypatch, capsys,
):
    source = tmp_path/'episodes.json'
    source.write_text(json.dumps([{'episode_id': 'e-1', field: value,
        'reference_constraints': ['Reject expired requests.']}]), encoding='utf-8')
    original = source.read_bytes()
    tasks, manifest = tmp_path/'tasks.jsonl', tmp_path/'selection.json'
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, source, tasks, manifest)
    assert error.value.code == 1
    assert not tasks.exists() and not manifest.exists()
    assert source.read_bytes() == original
    assert 'prepared' not in capsys.readouterr().out


@pytest.fixture
def private_input(tmp_path):
    path = tmp_path / 'episodes.json'
    records = [{'episode_id': 'item-café', 'presented_text': 'Keep the expiry condition.',
                'generated_acceptance_criteria': 'Reject expired requests.',
                'reference_constraints': ['Reject after five minutes.'],
                'variant': 'defective', 'model_id': 'hidden-provider'}]
    path.write_text(json.dumps(records, ensure_ascii=False), encoding='utf-8')
    return path, records


def invoke(monkeypatch, source, tasks, manifest, kind='primary_outcome'):
    monkeypatch.setattr(sys, 'argv', ['prepare_blinded_annotation', '--input', str(source),
                                    '--tasks', str(tasks), '--manifest', str(manifest),
                                    '--kind', kind])
    return prepare.main()


@pytest.mark.parametrize('case', [
    'existing_tasks', 'existing_manifest', 'tasks_are_input', 'manifest_is_input',
    'shared_output', 'canonical_alias', 'tasks_directory', 'manifest_directory',
    'tasks_symlink', 'manifest_symlink', 'tasks_dangling_symlink', 'manifest_dangling_symlink',
])
def test_export_rejects_collisions_without_changing_existing_bytes(
    case, private_input, tmp_path, monkeypatch, capsys,
):
    source, _ = private_input
    tasks, manifest = tmp_path/'tasks.jsonl', tmp_path/'selection.json'
    retained = {source: source.read_bytes()}
    links = {}
    if case in ('existing_tasks', 'existing_manifest'):
        target = tasks if case == 'existing_tasks' else manifest
        target.write_bytes(b'previous annotation evidence\n')
        retained[target] = target.read_bytes()
    elif case == 'tasks_are_input':
        tasks = source
    elif case == 'manifest_is_input':
        manifest = source
    elif case == 'shared_output':
        manifest = tasks
    elif case == 'canonical_alias':
        (tmp_path/'sub').mkdir()
        manifest = tmp_path/'sub'/'..'/'tasks.jsonl'
    elif case.endswith('_directory'):
        (tasks if case == 'tasks_directory' else manifest).mkdir()
    else:
        target = tasks if case.startswith('tasks_') else manifest
        existing = tmp_path/'retained.json'
        if 'dangling' not in case:
            existing.write_bytes(b'independent retained evidence\n')
            retained[existing] = existing.read_bytes()
        target.symlink_to(existing)
        links[target] = target.readlink()
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, source, tasks, manifest)
    assert error.value.code == 1
    for path, content in retained.items():
        assert path.read_bytes() == content
    for path, target in links.items():
        assert path.is_symlink() and path.readlink() == target
    assert 'prepared' not in capsys.readouterr().out
    # Preflight collisions must not create the other new output.
    for path in (tasks, manifest):
        if path not in retained and path not in links and not path.is_dir():
            assert not path.exists()


@pytest.mark.parametrize('kind', ['primary_outcome', 'requirement'])
@pytest.mark.parametrize('format', ['json', 'jsonl'])
def test_fresh_export_preserves_source_and_existing_packet_contract(
    kind, format, private_input, tmp_path, monkeypatch, capsys,
):
    source, records = private_input
    if format == 'jsonl':
        source = tmp_path/'episodes.jsonl'
        source.write_text(json.dumps(records[0], ensure_ascii=False)+'\n', encoding='utf-8')
    original = source.read_bytes()
    tasks, manifest = tmp_path/'new'/'tasks.jsonl', tmp_path/'new'/'selection.json'
    assert invoke(monkeypatch, source, tasks, manifest, kind) == 0
    packet = json.loads(tasks.read_text(encoding='utf-8'))
    selection = json.loads(manifest.read_text(encoding='utf-8'))
    status = json.loads(capsys.readouterr().out)
    assert status['status'] == 'prepared'
    assert selection['selection_sha256'] == status['selection_sha256']
    prepare.validate_annotation_packet_binding([packet], selection)
    assert selection['item_count'] == 1
    assert packet['item_id'] == 'item-café'
    assert packet['duplicate_subset'] is True
    assert 'variant' not in packet and 'model_id' not in packet
    assert source.read_bytes() == original
    if kind == 'primary_outcome':
        assert packet['generated_acceptance_criteria'] == records[0]['generated_acceptance_criteria']
        assert packet['reference_constraints'] == records[0]['reference_constraints']
    else:
        assert packet['presented_text'] == records[0]['presented_text']


@pytest.mark.parametrize('kind', ['primary_outcome', 'requirement'])
def test_repeated_export_preserves_both_prior_outputs(kind, private_input, tmp_path, monkeypatch):
    source, _ = private_input
    tasks, manifest = tmp_path/'tasks.jsonl', tmp_path/'selection.json'
    assert invoke(monkeypatch, source, tasks, manifest, kind) == 0
    before = {p: p.read_bytes() for p in (source, tasks, manifest)}
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, source, tasks, manifest, kind)
    assert error.value.code == 1
    assert all(p.read_bytes() == content for p, content in before.items())


def test_exclusive_creation_preserves_file_appearing_after_preflight(
    private_input, tmp_path, monkeypatch, capsys,
):
    source, _ = private_input
    tasks, manifest = tmp_path/'tasks.jsonl', tmp_path/'selection.json'
    original_open = Path.open
    sentinel = b'evidence created by a concurrent exporter\n'
    def competing_open(path, mode='r', *args, **kwargs):
        if path == manifest:
            with original_open(path, 'wb') as stream:
                stream.write(sentinel)
        return original_open(path, mode, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', competing_open)
    with pytest.raises(SystemExit) as error:
        invoke(monkeypatch, source, tasks, manifest)
    assert error.value.code == 1
    with original_open(manifest, 'rb') as stream:
        assert stream.read() == sentinel
    assert 'prepared' not in capsys.readouterr().out
