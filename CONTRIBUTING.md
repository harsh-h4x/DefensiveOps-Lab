# Contributing to DefensiveOps Lab

Thanks for helping make defensive software easier to verify. The lab welcomes documentation, accessibility, tests of synthetic inputs, packaging and reproducibility improvements. Read [the trust boundaries](docs/PROVENANCE.md) and [current roadmap](ROADMAP.md) before proposing substantive changes.

## First contribution

1. Pick a scoped task from the roadmap or the repository's open issues. If another contributor is working on it, coordinate rather than duplicating the work.
2. Use a fork or a branch. Describe the problem and acceptance evidence; a small, reviewable change is preferable to an unrelated batch.
3. For execution-related changes use only the synthetic fixtures and the published pinned release assets. Review the scripts and lock file first; never use production credentials or user records.
4. Run the documented checks from the repository root:

   ```sh
   python3 prepare.py
   .venv/bin/python run_lab.py --output results-contribution
   ```

   This assumes the exact pinned assets are already in the local `.downloads/` directory. The README describes the optional explicit download route. Use a fresh output path on every run. If a platform or dependency prevents a check, state that instead of marking it as passed.
5. Record the command, platform, Python version, exit status and observed fixture-integrity result in the pull request. For docs-only changes, check links and rendered Markdown. Do not paste raw logs containing secrets or personal data.
6. Open a pull request using the provided template. Explain why the change matters, note limitations, and link supporting evidence. Credit collaborators accurately.

## Review criteria

- The workflow remains bounded to authorized offline or synthetic inputs.
- All reported results distinguish observations from expectations.
- Version or dependency changes include lock-file updates, upstream source links, digests and retested fixtures.
- The change is small enough for a reviewer to understand and reproduce.
- No fabricated benchmarks, adoption claims, screenshots or test outcomes.
- Contributions must be compatible with the repository's [MIT license](LICENSE); upstream tool assets retain their own licenses.

For sensitive security issues use [SECURITY.md](SECURITY.md), not a public issue. Treat other contributors respectfully and disagree with evidence rather than personal attacks. There is no guaranteed review turnaround; roadmap items are proposals, not promises of release dates.
