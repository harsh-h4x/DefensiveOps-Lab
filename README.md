# DefensiveOps Lab

**[Run the live Defensive Operations Workbench →](https://harsh-h4x.github.io/demos/research/defensiveops/)** — Execute six browser-native checks on the original public fictional fixtures: SHA-256, redaction, configuration drift, UTC timeline, read-only runbook and companion checksum. This is a focused browser reproduction, not execution of the six original native/CLI packages.

<p align="center"><img src="assets/flow.svg" width="800" alt="Six independent offline defensive tools: release integrity, log preparation, config review, timeline, runbook reference and companion artifact verification"></p>

A reproducible training lab that runs six pinned open-source security utilities against supplied synthetic data. It checks release assets, prepares logs, reviews configuration changes and incident timelines, consults runbooks and saves a report. No network scanning, production access or personal data collection.

## What runs

| Tool | Pinned version | Exercise |
| --- | --- | --- |
| [RelicGate](https://github.com/harsh-h4x/RelicGate/releases/tag/v0.2.0) | 0.2.0 | Verify synthetic release manifest and basic SBOM metadata |
| [ShareLog Scrub](https://github.com/harsh-h4x/sharelog-scrub/releases/tag/v0.2.0) | 0.2.0 | Produce a sanitized log copy and preview |
| [ConfigTally](https://github.com/harsh-h4x/ConfigTally/releases/tag/v0.2.0) | 0.2.0 | Detect one approved and one unexpected configuration change |
| [ChronoTriage](https://github.com/harsh-h4x/ChronoTriage/releases/tag/v0.2.0) | 0.2.0 | Normalize four exported events into three unique timeline records |
| [RunbookQuill](https://github.com/harsh-h4x/RunbookQuill/releases/tag/v0.2.0) | 0.2.0 | Retrieve a preselected Markdown checklist through its local Python API |
| [NoteGhost](https://github.com/harsh-h4x/NoteGhost/releases/tag/v1.0.0-rc.1) | 1.0.0-rc.1 | Independent companion exercise: verify the bundled synthetic tab export |

## Quick start

Tested on Linux x86_64 using Python 3.12. Windows users can use WSL; native Windows, ARM and macOS execution are not verified for this *integrated lab*. Do not run as root.

Review `tool-lock.json`, `prepare.py` and `run_lab.py` before running. The preparation step's `--download` is explicit permission to retrieve only the six pinned public assets from GitHub via HTTPS. Each SHA-256 must match the recorded release digest before installation/extraction. There is no remote discovery or network activity in the lab runner. If you already have the assets, put them in `.downloads/` and omit `--download`.

```sh
python3 prepare.py --download
.venv/bin/python run_lab.py
```

The preparation step installs three pinned local wheels with `--no-index --no-deps`, extracts only the named binaries (never whole archives) and refuses unexpected or mismatched files. RunbookQuill's local Catalog API deliberately does not require MCP dependencies here; to use the actual MCP server follow its own installation guide. All outputs go into a new `results/` directory; a second run requires `--output results-second`. Inputs are read-only, and their hashes are compared before and after execution.

## Verified sample result

- release manifest and basic SBOM metadata passed
- only the supplied synthetic log copy was redacted
- config review returned the expected policy failure (one unallowed change)
- timeline: four occurrences, three unique entries, one aggregated duplicate
- local runbook reference returned approved sample content
- NoteGhost export verified three files against an unsigned checksum manifest
- original fixture SHA-256 inventory was unchanged

![Rendered screenshot of the actual captured local smoke run](assets/verified-run.png)

[Actual captured smoke run](docs/verified-transcript.txt) · [Classroom exercises and answer key](docs/EXERCISES.md) · [Fixture provenance and trust boundaries](docs/PROVENANCE.md)

## See a fresh recording

![Captured terminal output showing all six checks passed and the original fixture hashes unchanged](docs/demo/terminal.png)

[Silent terminal replay (GIF)](docs/demo/terminal-replay.gif) · [Reproduce the recorded run](docs/demo/README.md). Both visuals are rendered from a fresh actual local run, not live GUI footage.

## Contribute or reuse the lab

[Contribution guide](CONTRIBUTING.md) · [Project roadmap](ROADMAP.md) · [Reusable starter checklist](docs/STARTER.md) · [Security reporting](SECURITY.md) · [Citation metadata](CITATION.cff)

Start with a documentation or reproducibility task in the roadmap. If your issue is security-sensitive, follow the private reporting instructions rather than opening a public issue.

## Use it responsibly

All data here are fictional or a previously published synthetic fixture. These checks do not prove a system is secure, authorize recovery of someone else's data, guarantee privacy or establish forensic chain of custody. Hash matching is relative to the recorded manifest, not signing or authenticity. The lab is an honest reproducibility exercise, not an enterprise certification or a live security scanner.

MIT-licensed lab code. Independent projects retain their upstream licenses. Development used AI assistance.

**Verification checked 29 December 2026:** [2/2 CI jobs passed](https://github.com/harsh-h4x/DefensiveOps-Lab/actions/runs/52117244017) for unit and integration jobs. This records the tested revision, not a new production-readiness certification.
