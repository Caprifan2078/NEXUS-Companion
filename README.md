# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.31_source.zip` (123 files). SHA-256: `ed1855b509aa7d858988ac14f3c5956d7e7aabeae80522a6e2a3cf5c7e5005bc`. Previously approved 0.13–0.30 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.31 verification: 161 top-level tests, 287 subtests, 73.6% Go statement coverage, full race-detector run, Go vet, all eighteen Linux HTTP/process smoke scripts, and Windows cross-build. Repair preserves independently parseable function/method headers, including parameters, return types, receivers and generic constraints. A single Go file without imports in its directory is checked by go/types, without reading sibling source content, resolving imports or running code. Type-invalid model proposals are rejected; other files explicitly report skipped type checking. Source files are not changed. This does not prove semantic equivalence, whole-project build validity or security. Proposal persists in unencrypted history. Actual inference, visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
