# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.40_source.zip` (150 files; SHA-256 `c8cf54f81f7db1bbeb2ea8cfea05ed3b755e170946a1e8d3f519cd1245dbc595`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.39 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.40 verification: 201 top-level tests, 331 subtests, 73.3% Go statement coverage, full race-detector run, Go vet, 21 Linux HTTP/process/CLI smoke scripts, four offline Chromium UI smoke scripts at 1280/390 widths, JavaScript/Python syntax checks, Linux build and Windows amd64 cross-build. Nexus Link v1 allows an explicitly launched child to send one readiness report using a short-lived independent credential. Replay, expiry and unlinked sessions are rejected; readiness is not proof of process liveness. No file or command exchange, PID binding or OS sandbox. Same-user local processes are not isolated from the main API. Actual inference, native Windows execution, third-party adapters and live browser/server integration are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
