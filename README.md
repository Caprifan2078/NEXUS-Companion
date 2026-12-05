# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.29_source.zip` (116 files). SHA-256: `075c72abccaf35863c4e8ce2ce2132903d83beeeb538c671bd34e16383cda9b9`. Previously approved 0.13–0.28 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.29 verification: 151 top-level tests, 275 subtests, 73.7% Go statement coverage, three race-detector runs, seventeen Linux HTTP/process smoke scripts, Go vet, Chromium mock UI at 1280/390 widths, JS syntax and Windows cross-build. Explicit local Go audit uses standard parser and formatter, without subprocesses, model calls, code execution or writes. It checked the project's own 63 Go files with zero syntax and formatting findings. It does not type-check, execute tests or prove security; filesystem checks are not atomic isolation. Live Chromium localhost navigation was blocked; actual model inference and native Windows operation are not verified. GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
