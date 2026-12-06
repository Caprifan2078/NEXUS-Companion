# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.47_source.zip` (171 files; SHA-256 `0160f68f272706cc1ddae7c16ce4b468a7db203a651713a734ecbaa19fbc6aa0`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.46 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.47 verification: 218 top-level Go tests, 384 subtests, 74.4% statement coverage, full race-detector run, Go vet, 10 Python SDK unit tests, 25 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace mock UI at 1280/390 widths, Linux builds and Windows amd64 cross-builds of both executables. Count responses now allow exactly one bounded integer or fixed source_unavailable error with a nonce. Real InkMind export adapter reports corrupt/missing source errors in 1.02/0.98 seconds and recovers count 2 in the same session. Replay and late responses rejected; no arbitrary error strings, no false zero. Old successful count responses remain supported, Python SDK API unchanged. Synthetic backup fixtures only; no native Windows, actual inference, phone export, live Android, OS sandbox or live browser/server validation. GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
