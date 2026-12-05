# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.19_source.zip` (85 files). SHA-256: `a79f05a31a342ed5f79216ec6e726c7685edd4b30b348b99c1ca7d677faa89bc`. Previously approved 0.13–0.18 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.19 verification: 109 top-level tests, 213 subtests, 71.6% Go statement coverage, three race-detector runs, twelve Linux integration smoke scripts, Chromium mock API tests and Windows cross-build. Voice input uses a separate local whisper.cpp server, bounded WAV input, explicit consent and review before submission. Actual microphone capture, Whisper recognition quality, Ollama, ComfyUI, SearXNG, external sites and native Windows operation are not independently verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
