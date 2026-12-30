from copy import deepcopy

import pytest

from agents.checkpoints import (
    AgentExecution, CheckpointObservation, validate_agent_execution,
)


def _time(second):
    return f'2026-12-23T12:00:{second:02d}+00:00'


def _event():
    return {
        'schema_version': 'context-management/v1', 'event_id': 'ctx-1',
        'stage': 'T1', 'operation': 'none', 'trigger': 'policy_disabled',
        'started_at': _time(0), 'ended_at': _time(1),
        'context_size_before': 100, 'context_size_after': 100,
        'context_size_unit': 'utf8_bytes', 'checkpoint_id': 'T1-context-001',
        'checkpoint_sha256': 'a' * 64,
    }


def _execution(events):
    interpretation = {key: [] for key in (
        'constraints', 'quantities', 'unresolved_references', 'assumptions', 'contradictions',
    )}
    plan = {key: [] for key in ('validation_checks', 'planned_tools', 'coverage_targets')}
    execution = {
        'revisions': 0, 'validation_attempts': 0, 'errors': [],
        'retrieval_events': 0, 'context_management': events,
    }
    return AgentExecution((
        CheckpointObservation('interpretation.completed', interpretation, _time(1), _time(2)),
        CheckpointObservation('plan.completed', plan, _time(3), _time(4)),
        CheckpointObservation('execution.started', {}, _time(5), _time(5)),
        CheckpointObservation('tool.completed', execution, _time(6), _time(7)),
    ), {'criterion': 'fixture'}, {})


@pytest.mark.parametrize('stage', ['artifact', 'T4', 'evaluation.completed', 'final'])
def test_rejects_terminal_context_stage_in_prefinal_payload(stage):
    event = _event()
    event['stage'] = stage
    with pytest.raises(ValueError, match='pre-final context'):
        validate_agent_execution(_execution([event]))


@pytest.mark.parametrize('start,end', [(6, 8), (8, 9), (7, 8)])
def test_rejects_context_event_after_observed_t3_cutoff(start, end):
    event = _event()
    event.update(started_at=_time(start), ended_at=_time(end))
    with pytest.raises(ValueError, match='pre-final context'):
        validate_agent_execution(_execution([event]))


def test_rejects_context_event_before_supplied_episode_boundary():
    event = _event()
    event['started_at'] = '2026-12-23T11:59:59+00:00'
    with pytest.raises(ValueError, match='pre-final context'):
        validate_agent_execution(_execution([event]), not_before=_time(0))


@pytest.mark.parametrize('stage', ['T1', 'T2', 'T3'])
def test_preserves_admissible_events_at_inclusive_boundaries(stage):
    event = _event()
    event.update(stage=stage, ended_at=_time(7))
    original = deepcopy(event)
    result = validate_agent_execution(_execution([event]), not_before=_time(0))
    assert result.checkpoints[-1].payload['context_management'] == [original]
    assert event == original


def test_compares_context_cutoff_as_instants_across_timezone_offsets():
    event = _event()
    event.update(started_at='2026-12-23T09:00:00-03:00',
                 ended_at='2026-12-23T09:00:07-03:00')
    validate_agent_execution(_execution([event]), not_before=_time(0))


def test_accepts_legacy_execution_without_context_events():
    validate_agent_execution(_execution([]), not_before=_time(0))
