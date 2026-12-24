# Security

Do not report vulnerabilities in public issues. Email
`dante.bcbac@gmail.com` with reproduction details and do not include secrets or
customer data. The replay gate is offline and must not require provider keys.

## Third-party agent skills

A `SKILL.md` file is untrusted input that a model will obey. Before any run:

1. Triage the file with `python -m skill_smells.triage PATH`. A finding needs
   human review; no finding is not evidence of safety.
2. Run it in a disposable container with no home directory, provider
   subscription folder, SSH keys or cloud credentials mounted. Allow network
   access to the model endpoint only.
3. Do not commit upstream skill text unless its licence permits it. Commit the
   source path, line and SHA-256 instead.
