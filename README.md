# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.32_source.zip` (126 files). SHA-256: `a847cf4dca98229baecb856bc1add2dc8b8f8c05f10a611bab93cca6672ab1a8`. Previously approved 0.13–0.31 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.32 verification: 164 top-level tests, 298 subtests, 73.9% Go statement coverage, full race-detector run, Go vet, all eighteen Linux HTTP/process smoke scripts, JavaScript syntax and Windows cross-build. Optional explicit package consent enables local go/types validation of up to 16 same-directory Go files, 128 KiB total, without imports or build constraints. Underscore filenames are conservatively excluded. Sibling contents are not sent to the model. Changed package snapshots are rejected; this is not atomic filesystem isolation, semantic equivalence or a full build. No source writes or execution. Actual inference, visual browser UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
