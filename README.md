# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.45_source.zip` (165 files; SHA-256 `a96b60f84fd00c7106cbce5114779c334a6aa5c68fd4cb80151a4c27293aa454`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.44 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.45 verification: 213 top-level Go tests, 352 subtests, 74.4% statement coverage, full race-detector run, Go vet, 10 Python SDK unit tests, all 24 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace UI at 1280/390 widths, Linux build and two byte-identical Windows amd64 cross-builds. User-confirmed Link session durations of 2/15/30 minutes retain a two-minute readiness deadline; activity does not extend the absolute session deadline. Explicit revocation preserves the project/app binding and does not terminate the child process. Controlled-clock tests verify expiry; real POSIX SDK child verifies a 15-minute deadline, ping, counts 3 then 4, and revocation without unlink. No actual 30-minute soak, automatic renewal, individual request timeouts, third-party adapters or OS sandbox. Native Windows, real inference and live browser/server integration remain unverified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
