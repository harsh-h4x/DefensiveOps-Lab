# Data and verification provenance

The fictional service configuration, support log, runbook, release files and incident timeline were created for this lab. Example domain `.test` and RFC 5737 TEST-NET address `192.0.2.10` are documentation values. No client or production logs were collected.

`fixtures/noteghost-demo.bin` is the public synthetic `examples/demo.bin` fixture from [NoteGhost v1.0.0-rc.1](https://github.com/harsh-h4x/NoteGhost/blob/v1.0.0-rc.1/examples/demo.bin), under the project's MIT license. SHA-256: `7948a9d2548fd6c61983c195e3ea0981c259ee98775584e5fb728744d64692e3`. It is a separate companion demonstration, not evidence about the fictional service change.

The exact six binary/wheel downloads and SHA-256 values in `tool-lock.json` were recorded from public GitHub release asset metadata and verified against downloaded bytes in the local smoke run. This does not make them independently signed or trusted. Do not use this lab to validate untrusted releases whose provenance you have not established independently.

The verified transcript is captured from the actual integrated run in a Linux x86_64 environment on December 26, 2026 (IST). This lab verifies tool behavior with a fixed fixture and cannot prove suitability for production or every operating system.
