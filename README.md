# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.27_source.zip` (108 files). SHA-256: `9fa9dcc8257459971142b7c32731d8042f894231f620c85649895902a0791468`. Previously approved 0.13–0.26 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.27 verification: 140 top-level tests, 269 subtests, 73.8% Go statement coverage, three race-detector runs, fifteen Linux HTTP/process smoke scripts, Go vet and Windows cross-build. Search-then-analysis workflows now consume only the preceding bounded search result set; empty selection fails closed. Comparative regression fails on 0.26 and passes on 0.27, and HTTP smoke verifies unrelated file contents are excluded from the mock model prompt. Path checks are not atomic filesystem isolation. Actual inference, visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
