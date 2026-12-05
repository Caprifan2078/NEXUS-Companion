# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.37_source.zip` (143 files; SHA-256 `8f78aed4100d2c4f2e3c8fcc976ca1edc9fd22a97bde7d938f731df053b2c861`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.36 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.37 verification: 188 top-level tests, 326 subtests, 73.3% Go statement coverage, full race-detector run, Go vet, 20 Linux HTTP/process smoke scripts, two offline Chromium UI smoke scripts at 1280/390 widths, JavaScript syntax check and Windows amd64 cross-build. Named workspace profiles store up to 20 local project paths, bind their IDs to task history, and reject mismatched roots; they do not grant persistent file access. Each task still requires its own consent. Actual inference, native Windows execution in this environment, third-party project APIs and app-to-app IPC are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
