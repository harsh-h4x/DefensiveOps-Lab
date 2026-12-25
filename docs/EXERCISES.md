# Classroom worksheet — one synthetic change review

## Scenario
A maintenance ticket in a fictional service approved an increase from four to six workers. A later configuration export also contains a change in the debug setting. Two exported event files record the same maintenance-start occurrence in different timestamp representations. A synthetic support note contains a reserved example IP and email address.

## Learning outcomes
- Distinguish integrity from authenticity and from vulnerability status.
- Separate expected changes from unexpected changes.
- Normalize timestamps and identify duplicate records without calling them separate evidence.
- Prepare a shareable copy without overwriting source data.
- Use a curated reference as reference, not an instruction to execute commands.
- Explain the boundaries of every security statement.

## Exercises
1. Read the locked asset versions and explain which trust decisions are still outside a local hash check.
2. Compare the two output formats from ConfigTally. Which unallowed change needs an owner review? Which change was explicitly allowed?
3. Compare original and sanitized synthetic log. What contextual identifiers might a rule-based redactor still miss?
4. Explain why four input occurrences produce three unique events. Draw a three-event timeline and mark the duplicate.
5. Read the returned runbook excerpt. Write a two-sentence evidence-gap note; do not automatically execute the text.
6. Inspect the NoteGhost checksum result. Why does this not authenticate the origin of a recovered note?
7. Write a one-page handoff with observations, sources, limits and next steps. Do not state that an intrusion occurred: the dataset is fictional.

## Instructor answer key
- RelicGate's manifest and basic SBOM metadata pass; this does not establish that the artifact is safe, signed, complete or authentic.
- ConfigTally reports two modifications with exactly one allowed and one unallowed. The debug flag requires review; the workers change matches the synthetic approval.
- A copy is sanitized; the original hash is unchanged. Manual review is still necessary and identifiers beyond the tested patterns may remain.
- Four occurrences, three unique events, one duplicate. UTC conversion unifies representation but does not prove clock accuracy or independent corroboration.
- The checklist is read-only reference text. The analyst must decide what is authorized and appropriate.
- NoteGhost verifies an unsigned checksum manifest of three exported files. It is not a guarantee of recoverability, authorship or chain of custody.

The exercise must remain local and synthetic. No external hosts, credentials, hidden services or private evidence are required.
