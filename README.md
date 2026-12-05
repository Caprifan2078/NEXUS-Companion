# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.35_source.zip` (134 files). SHA-256: `1078c4b17bcd7190a5bbe761e3edb91b89828d075f8ab5754af04fd2aa658e48`. Previously approved 0.13–0.34 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.35 verification: 171 top-level tests, 316 subtests, 74.1% Go statement coverage, full race-detector run, Go vet, all 18 prior Linux HTTP/process smoke scripts, extended repair CLI smoke, JS syntax and Windows cross-build. Repair verify/apply now require supported package validation by default; explicit --allow-unchecked-types permits an unsupported package with warning, but does not bypass a type error in a supported package. Comparative executable test: 0.34 default accepted an invalid cross-file replacement; 0.35 default rejected it without writes. No execution of proposed code, sandbox, atomic filesystem isolation or test-based automatic rollback. Actual inference, visual browser UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
