# Recorded synthetic lab walkthrough

![Terminal transcript showing the six lab checks passing and unchanged original fixture SHA-256 inventory](terminal.png)

[Watch the silent terminal replay (GIF)](terminal-replay.gif) · [Captured run stdout](run-transcript.txt) · [Preparation verification lines](preparation-transcript.txt)

The still and replay were rendered from the actual captured stdout of the lab run, not a recorded GUI or fabricated output. Text is visually wrapped and replay timing is adjusted for reading, not a performance benchmark.

## Reproduce

Verified on Linux x86_64 as a regular user, using Python 3.12.16 and repository input commit `f22a14773304fcdeeae0cdbde5eb3e3f4fae8a9c`. The six pinned release assets were already available locally in the workspace; all six SHA-256 checks were re-run successfully through the actual preparation entry point before installation/extraction. See [the pinned asset list](../../tool-lock.json).

After reviewing the scripts and obtaining those exact assets, use the documented offline preparation route (place files in the repository root's `.downloads/`):

```sh
python prepare.py
.venv/bin/python run_lab.py --output results-demo
```

The preparation transcript presents only the six actual verification lines and completion line; pip's routine installation logs are omitted. The run transcript contains all stdout, with an added shell prompt line. The runner exited with code 0. Ten original fixture hashes matched before and after execution, and six independent checks recorded pass.

Note that the ConfigTally exercise intentionally includes one unallowed modification, so policy review returns its expected nonzero exit code and the lab treats the observation as a pass. The RunbookQuill step is a library test, not a protocol-level MCP test. The independent NoteGhost check uses one previously published synthetic tab export, not a real user's records. Hashes do not prove authenticity. No native Windows, production system, network scanning, complete privacy protection or incident-response performance claims are made.
