# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.39_source.zip` (146 files; SHA-256 `faa3c1782d99e1281fcc2ce9d24e277af649106ee63c3122caef171962a0d7df`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.38 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.39 verification: 196 top-level tests, 327 subtests, 73.5% Go statement coverage, full race-detector run, Go vet, 20 Linux HTTP/process smoke scripts, four offline Chromium UI smoke scripts at 1280/390 widths, JavaScript/Python syntax checks, Linux build and Windows amd64 cross-build. Workspace-linked executables now launch with the validated project root as working directory and receive NEXUS_WORKSPACE_ROOT, NEXUS_WORKSPACE_ID and NEXUS_WORKSPACE_NAME. Launch still requires explicit confirmation and a fresh executable SHA-256 check; no shell or command-line arguments are used. This is one-way startup context, not IPC, sandboxing or file-access authorization. Actual inference, native Windows execution and third-party project APIs are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
