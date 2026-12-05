# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.30_source.zip` (120 files). SHA-256: `ee3b096ebc1e54953fd2548b4e817da8dfc1e9afb52506c4e98df5bc04b7b75a`. Previously approved 0.13–0.29 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.30 verification: 157 top-level tests, 280 subtests, 73.3% Go statement coverage, one full race-detector run on the final revision, Go vet, JS syntax and Windows cross-build. Seventeen previous Linux HTTP/process smoke scripts passed on a preceding 0.30 revision; static audit and new repair smoke passed on the final revision. Explicit single-file Go repair proposes a replacement without writing or executing it. Valid files use offline gofmt; broken files may be sent to local Ollama. Syntax, package, recognizable declaration names and source freshness are checked, not semantic equivalence, types or security. Proposal persists in unencrypted history. Actual inference, visual browser UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
