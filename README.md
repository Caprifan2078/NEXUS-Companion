# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.34_source.zip` (132 files). SHA-256: `ab024feb9525d7709665f49031fce2ff500069f3db2f39e6ad9fafe72c420cb8`. Previously approved 0.13–0.33 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.34 verification: 170 top-level tests, 309 subtests, 74.1% Go statement coverage, full race-detector run, Go vet, 18 Linux HTTP/process smoke scripts, extended repair CLI smoke, JS syntax and Windows cross-build. Explicit repair verify performs no writes; optional --package-check requires supported local package type validation and checks snapshot freshness before verification or replacement. Comparative executable test: 0.33 accepted invalid cross-file call; 0.34 strict mode rejects it. Legacy apply remains available without strict package check and reports its validation status. No code execution, sandbox or test-based automatic rollback. Actual inference, visual browser UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
