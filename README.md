# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.41_source.zip` (151 files; SHA-256 `cfcd017a4255fb46d0525285ce605bc8add63c7442501b5d603b527f9ae0abb1`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.40 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.41 verification: 203 top-level tests, 331 subtests, 73.6% Go statement coverage, full race-detector run, Go vet, all 21 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace UI smoke at 1280/390 widths with mock API, Python syntax checks for changed scripts, Linux build and Windows amd64 cross-build. Nexus Link accepts a bounded optional capability catalog in its one-time readiness report, while preserving empty-body compatibility. Capabilities are self-reported claims, not grants; there is no command or file exchange. Replay, malformed reports and use of Link credentials as main API credentials are rejected. No PID binding or OS sandbox. Actual inference, native Windows execution, third-party adapters and live browser/server integration are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
