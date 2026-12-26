# Reuse this lab as a defensive software starter

You can copy or fork this MIT-licensed repository as a reference for a small offline-first verification project. A fork is preferable if you plan to contribute improvements back. This is a copy-ready reference repository, not a claimed GitHub template-repository setting.

## Checklist

1. Define a narrow defensive question and a clear non-goal. Use generated or authorized supplied data only; choose fictional names, example domains and addresses.
2. Keep the starter's [MIT license](../LICENSE) and notices. Independent upstream projects keep their own licenses.
3. Replace the lab-specific tool lock and fixtures with your own reviewed, licensed examples. Record each independent dependency source, pinned version and integrity digest if you distribute assets. Do not trust a hash as a signature.
4. Separate preparation from processing. Make any optional download explicit, use only documented assets, verify integrity before use, and avoid network access during processing.
5. Preserve originals. Write results to a new directory, compute fixture hashes before and after and compare them. Explain what a matching hash can and cannot prove.
6. Define expected results independently of the renderer. Include both normal and expected rejection cases. Retain actual command, version, platform, exit status and unaltered observations; label visualizations of transcripts.
7. Copy the issue/PR templates and adapt [CONTRIBUTING.md](../CONTRIBUTING.md), [SECURITY.md](../SECURITY.md), [ROADMAP.md](../ROADMAP.md) and citation metadata. In a derivative work, retain applicable attribution and identify the new work's authors and repository accurately.
8. Before a release, ask someone to reproduce the synthetic workflow and report the tested platforms and limitations. Never claim certification or deployment status from this smoke test alone.

## Minimal repository anatomy

| Path | Purpose |
| --- | --- |
| `README.md` | Intended use, non-goals, exact setup commands and verified result |
| `tool-lock.json` | Independent public assets, pinned versions and checksums |
| `fixtures/` | Small authorized, fictional inputs |
| `prepare.py` | Explicit reviewed preparation for pinned assets |
| `run_lab.py` | Bounded offline processing with fixture-integrity checks |
| `docs/PROVENANCE.md` | Input origin, assumptions and trust boundary |
| `docs/demo/` | Captured execution, labeled replay, reproduction details |
| `CONTRIBUTING.md`, `SECURITY.md` | Review and reporting directions |
| `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | Contributor intake |
| `ROADMAP.md`, `CITATION.cff` | Transparent next steps and scholarly software reference |

The current worked example is explained in [the lab walkthrough](demo/README.md), including the actual preparation and execution inputs. No paid service or production credential is required for its local processing.
