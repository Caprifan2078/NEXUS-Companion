# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.25_source.zip` (103 files). SHA-256: `1e4e5cfc0822052023d7a973e3ddff11df85a62678cf64b677ed17e477b49ef7`. Previously approved 0.13–0.24 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.25 verification: 132 top-level tests, 257 subtests, 73.7% Go statement coverage, three race-detector runs, fourteen Linux HTTP/process smoke scripts, Go vet and Windows cross-build. Local and mixed research now select two disjoint UTF-8 passages when their combined weighted lexical term coverage strictly exceeds that of the best contiguous window. Existing text budgets remain unchanged. Separate passage strings prevent fabricated cross-gap quotations; checkpoint ranges and full extracted-text digests support recovery. Legacy checkpoints remain readable. Actual inference, visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
