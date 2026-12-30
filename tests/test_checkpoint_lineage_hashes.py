import hashlib

import pytest

from agents.checkpoints import validate_checkpoint_payload


def _payload(digest):
    return {
        'interpretation': {
            'constraints': ['Reject after five minutes'], 'quantities': [],
            'unresolved_references': [], 'assumptions': [], 'contradictions': [],
        },
        'plan': {'validation_checks': [], 'planned_tools': [], 'coverage_targets': []},
        'execution': {
            'revisions': 0, 'validation_attempts': 0, 'errors': [], 'retrieval_events': 0,
            'constraint_lineage': [{
                'constraint_id': 'c-delay', 'constraint_sha256': digest,
                'planned_check_ids': ['boundary-check'], 'observation_id': 'obs-1',
                'status': 'covered', 'available_at': 'T3',
            }],
        },
    }


@pytest.mark.parametrize('digest', [
    'g' * 64, 'A' * 64, '0' * 63 + '-', '\uff41' * 64,
    10 ** 63, b'a' * 64, None, True, '', 'a' * 63, 'a' * 65,
])
def test_checkpoint_rejects_malformed_constraint_digest(digest):
    with pytest.raises(ValueError, match='SHA-256'):
        validate_checkpoint_payload(_payload(digest), require_constraint_lineage=True)


def test_checkpoint_preserves_valid_constraint_digest_and_reference():
    digest = hashlib.sha256(b'Reject after five minutes').hexdigest()
    payload = _payload(digest)
    result = validate_checkpoint_payload(payload, require_constraint_lineage=True)
    assert result['execution']['constraint_lineage'] == payload['execution']['constraint_lineage']


def test_checkpoint_retains_legacy_outer_whitespace_normalization():
    result = validate_checkpoint_payload(_payload(' ' + 'a' * 64 + '\n'))
    assert result['execution']['constraint_lineage'][0]['constraint_sha256'] == 'a' * 64
