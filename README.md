# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.21_source.zip` (93 files). SHA-256: `b48b61fa596e0372094ab5350ac31b7cc868b2b51c2ecaf8aa8dd5117cbfb499`. Previously approved 0.13–0.20 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.21 verification: 115 top-level tests, 230 subtests, 71.5% Go statement coverage, three race-detector runs, thirteen previous Linux smoke scripts and a separately successful new filename-agent HTTP smoke, JS syntax check and Windows cross-build. Auto routing can select bounded filename lookup in the explicitly chosen directory; no file content sent to the model, opening still requires user action. The combined smoke sweep timed out after starting the final new script. Actual model inference, new visual UI, native Windows operation and opening auto-found files on Windows are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
