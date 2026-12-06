# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.43_source.zip` (159 files; SHA-256 `ef3066d7487a484ce747446608ada4a81fef5885180a46bb6eea350d8cdd618c`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.42 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.43 verification: 208 top-level tests, 350 subtests, 74.2% Go statement coverage, full race-detector run, Go vet, all 23 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace UI smoke at 1280/390 widths with mock API, JS and Python syntax checks, Linux build and Windows amd64 cross-build. Optional documents.count negotiates a separate short-lived credential for explicitly confirmed aggregate count requests, accepts only bounded integer results and validates the nonce. A real POSIX child reports 3 then 4 after a file is added; the reported count is not independently verified. No names or contents in the count protocol, no arbitrary command channel, PID binding, OS sandbox or long-lived sessions. Actual inference, native Windows execution, third-party adapters and live browser/server integration are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
