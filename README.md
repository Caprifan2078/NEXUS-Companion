# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.38_source.zip` (145 files; SHA-256 `bdb31ee70c3ec6412eeaeb8f57356cca478a8d9403bd336159a1a83766da245a`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.37 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.38 verification: 192 top-level tests, 327 subtests, 73.4% Go statement coverage, full race-detector run, Go vet, 20 Linux HTTP/process smoke scripts, four offline Chromium UI smoke scripts at 1280/390 widths, JavaScript syntax and Python syntax checks, Linux build and Windows amd64 cross-build. Workspace profiles can link an explicitly registered executable, open the validated project folder, or launch the linked app after separate confirmation; launch rechecks SHA-256 and passes no command-line arguments. This is not app-to-app IPC or persistent file access. Actual inference, native Windows execution and third-party project APIs are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
