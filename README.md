# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.23_source.zip` (98 files). SHA-256: `2d4a1c39d6f51fb11cd7c1e4af7d2ad98466102086968baedbe5d8d814662b8d`. Previously approved 0.13–0.22 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.23 verification: 122 top-level tests, 245 subtests, 72.5% Go statement coverage, three race-detector runs, fourteen Linux HTTP/process smoke scripts, Go vet and Windows cross-build. Local and mixed research now use a single directory traversal for up to four planned phrases and select evidence round-robin across independent rankings. In a synthetic 13-document fixture, evidence represented all four topics instead of just the first. Selection remains filename-based, not semantic; byte and source budgets can still limit coverage. Actual model inference, new visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
