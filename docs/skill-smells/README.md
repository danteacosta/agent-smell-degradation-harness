# Requirement smells in agent skills

Question: when a skill leaves a rule open, does the agent behave differently, and does it say so?

| Read | For |
| --- | --- |
| [protocol.md](protocol.md) | Draft confirmatory design. Not approved or registered |
| `data/skill-smells/followup-51.json` | The 51 exploratory pairs, without upstream skill text |

```bash
python -m skill_smells.followup          # recompute every follow-up number
python -m skill_smells.study verify ZIP   # rebuild every C1 prompt from the archive
python -m skill_smells.triage PATH       # flag skills a person should read before any run
python -m pytest -q tests/test_skill_smells.py
```

| Module | Job |
| --- | --- |
| `identifiability` | Do the examples fix the answer? Which inputs separate the readings? |
| `design` | Power under a run budget; block-randomised order; plan hash |
| `stats` | Paired tests with the skill as the unit |
| `study` | Study C1: edit, lock, run once, score |
| `triage` | Static red flags in untrusted `SKILL.md` files |

Raw answers and upstream skill text are not in this repository, because most of the skills carry no licence.
