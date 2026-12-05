# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.36_source.zip` (138 files). SHA-256: `cf6f9024813917ee42184311679989438c9a32560ab59c0e3dab02ff66b2484d`. Previously approved 0.13–0.35 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.36 verification: 174 top-level tests, 316 subtests, 73.8% Go statement coverage, full race-detector run, Go vet, 19 Linux HTTP/process and CLI smoke scripts including extended application update smoke, JS syntax, Chromium mock UI at 1280/390 widths, and Windows cross-build. Explicit hash-bound reapproval updates an existing executable registration while rotating its ID and revoking old launch requests. It does not install updates, verify publisher signatures, provide atomic filesystem isolation or integrate external app data. Actual inference, live browser/server integration for the new UI, third-party executables and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
