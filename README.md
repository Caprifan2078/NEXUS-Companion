# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.22_source.zip` (96 files). SHA-256: `2304515b05d966bb20ba92e2dc92367a6a9144017b4b4edea665a612fd174ce2`. Previously approved 0.13–0.21 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.22 verification: 119 top-level tests, 245 subtests, 72.1% Go statement coverage, three race-detector runs, fourteen Linux HTTP/process smoke scripts, Chromium mock UI at 1280 and 390 widths, JS syntax check and Windows cross-build. Conservative offline filename typo fallback is enabled only per query without ordinary matches. Numeric and short tokens are not corrected. A synthetic directory of 10,002 files passed a three-query stress test. Actual model inference, opening fuzzy matches on Windows and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
