# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.42_source.zip` (155 files; SHA-256 `7562042d06c18b22e27b5d3b23aefe3b45cdd86151519f4b13dc427c40c5aec3`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.41 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.42 verification: 206 top-level tests, 337 subtests, 74.1% Go statement coverage, full race-detector run, Go vet, all 22 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace UI smoke at 1280/390 widths with mock API, JS and Python syntax checks, Linux build and Windows amd64 cross-build. Optional link.ping negotiates an independent short-lived credential for explicitly confirmed nonce-only ping/pong, with one outstanding challenge per session, retryable polling and replay rejection. Real POSIX child completed two exchanges and observed revocation. No arbitrary commands or file exchange. A past response does not prove current PID liveness or app identity; same-user processes are not sandboxed. Actual inference, native Windows execution, third-party adapters and live browser/server integration are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
