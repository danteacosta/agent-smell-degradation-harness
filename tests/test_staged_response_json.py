import json

import pytest

from agents.providers import ReplayProvider
from agents.staged_runtime import StagedProviderRuntime, _json_object


@pytest.mark.parametrize('response', [
    '{"constraints":["keep"],"constraints":["drop"]}',
    '{"constraints":["keep"],"constr\\u0061ints":["drop"]}',
    '{"constraints":["keep"],"constraints":["keep"]}',
    '{"quantity":{"value":5,"value":50}}',
    '{"quantities":[{"unit":"minutes","unit":"hours"}]}',
    '{"criterion":"keep","criterion":"drop"}',
    '```json\n{"criterion":"keep","criterion":"drop"}\n```',
    'Response: {"criterion":"keep","criterion":"drop"} end.',
])
def test_rejects_duplicate_members_before_decoding_information_is_lost(response):
    with pytest.raises(ValueError, match='duplicate JSON object members'):
        _json_object(response)


@pytest.mark.parametrize('wrapper', ['{}', '```json\n{}\n```', 'Response: {} end.'])
def test_preserves_valid_existing_wrappers_and_separate_object_keys(wrapper):
    expected = {'criterion': 'Reject after five minutes — limite',
                'checks': [{'id': 'a'}, {'id': 'b'}]}
    assert _json_object(wrapper.format(json.dumps(expected, ensure_ascii=False))) == expected


def _responses():
    return [
        json.dumps({
            'constraints': ['reject after five minutes'], 'quantities': [],
            'unresolved_references': [], 'assumptions': [], 'contradictions': [],
            'conditional_semantics': [],
            'atomic_obligations': [{'constraint_index': 1, 'atom_type': 'condition',
                                    'status': 'present'}],
        }),
        json.dumps({'validation_checks': ['check boundary'], 'planned_tools': [],
                    'coverage_targets': ['reject after five minutes']}),
        json.dumps({'criterion': 'reject after five minutes'}),
    ]


def _pair():
    return {'clean_requirement': 'Reject after five minutes.',
            'generation_contract': {'acceptance_criteria': {'output_keys': ['criterion']}}}


@pytest.mark.parametrize('stage,key', [(0, 'constraints'), (1, 'validation_checks'), (2, 'criterion')])
def test_runtime_rejects_ambiguous_stage_without_requesting_a_later_stage(stage, key):
    responses = _responses()
    # Both values are individually acceptable: the defect is their ambiguity.
    value = json.loads(responses[stage])[key]
    responses[stage] = responses[stage][:-1] + ',' + json.dumps(key) + ':' + json.dumps(value) + '}'
    provider = ReplayProvider(responses)
    observed = []
    runtime = StagedProviderRuntime(provider, checkpoint_sink=lambda stage, payload: observed.append(stage))
    with pytest.raises(ValueError, match='duplicate JSON object members'):
        runtime.execute(_pair(), 'clean', 'acceptance_criteria')
    assert provider.calls_made == stage + 1
    assert observed == [[], ['T1'], ['T1', 'T2', 'T3']][stage]


def test_existing_explicit_retry_policy_can_recover_from_duplicate_response():
    provider = ReplayProvider(['{"constraints":[],"constraints":[]}'] + _responses())
    result = StagedProviderRuntime(provider, max_stage_attempts=2).execute(
        _pair(), 'clean', 'acceptance_criteria')
    assert provider.calls_made == 4
    assert result.artifact == {'criterion': 'reject after five minutes'}
