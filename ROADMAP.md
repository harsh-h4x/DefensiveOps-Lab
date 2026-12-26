# Roadmap and contribution board

This Markdown board is versioned with the lab; it is **not** a native GitHub Projects board. The items below are proposed work, not commitments or claimed assignments. Check [open issues](https://github.com/harsh-h4x/DefensiveOps-Lab/issues) before starting.

| Status | Scope | Difficulty | Definition of done |
| --- | --- | --- | --- |
| Ready | Explain offline asset placement | First contribution | Add a concise directory example to the guide; verify it matches the existing lock file and preparation instructions. |
| Ready | Accessibility review of demo | First contribution | Check alt text, image readability and transcript equivalence; identify improvements without changing the recorded results. |
| Ready | Classroom worksheet coverage | First contribution | Add one fictional exercise and answer key for interpreting expected policy failure without conflating it with a lab failure. |
| Ready | Report-reading guide | Small | Explain result versus limitation in the generated report with only synthetic examples. |
| Proposed | Document current dependency constraints | Small | List verified platform requirements and identify unsupported platforms honestly; no claim of validation without evidence. |
| Proposed | Design isolated cross-platform smoke test | Medium | Propose a plan and acceptance checks for supported assets; run only with authorized fixtures once compatible assets exist. |
| Verified | Six-tool Linux x86_64 walkthrough | Complete | [Captured terminal demo](docs/demo/README.md) records six checks and unchanged fixture hashes. |

## Release readiness (future changes)

- Scope and trust boundary reviewed.
- Any asset version change lists exact source URL and matching SHA-256 digest.
- Synthetic fixture inventory unchanged unless a documented fixture-update review explains why.
- Platform-specific execution checks actually run; untested platforms clearly marked.
- Human-readable report, transcript and documentation agree.
- Independent tool license notices preserved.
- A release draft notes changes, checks, known limitations and rollback instructions.

For this board, use an issue link when work is accepted and update status to **In progress**, **In review** or **Verified** only with a real issue, pull request or reproducible result. Do not mark proposed work complete from a plan alone.
