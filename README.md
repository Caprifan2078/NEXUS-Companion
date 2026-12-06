# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.48_source.zip` (174 files; SHA-256 `614881377d85b785c561d6c648d30f4a64a902a24253e5eafe939e1f088265bb`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.47 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.48 verification: 221 top-level Go tests, 384 subtests, 74.3% statement coverage, full race-detector run, Go vet, 10 Python SDK unit tests, 25 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace mock UI at 1280/390 widths, Linux builds and Windows amd64 cross-builds of both executables. InkMind Link supports consent-bound case-insensitive substring matching across lecture titles and individual page text, returns only the number of matching lectures, uses a separate operation token and bounded response, rejects replay/late responses, and recovers after source errors. Real adapter process exercised synthetic exports with results 1/1/0 and source error recovery. No lecture text or query in status, no source changes. No semantic search, title results, cross-page matching, Python SDK search API, live Android, native Windows, actual inference or OS sandbox verification. GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
