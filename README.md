# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.28_source.zip` (111 files). SHA-256: `61d4c53f6b3d7ae600c37d76406abbfad4f110848c102fca002d97d5f778cf5a`. Previously approved 0.13–0.27 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.28 verification: 146 top-level tests, 275 subtests, 74.0% Go statement coverage, sixteen Linux HTTP/process smoke scripts, Go vet and Windows cross-build. Three full race runs on the initial 144-test revision, plus three targeted workflow race runs after the final additions. The local workflow persists its plan, selected paths and document checkpoint, with bounded crash recovery and attempt counts. The real process kill test uses mock Ollama. Metadata checks are not atomic isolation; extracted-text hashes apply after evidence collection. Actual inference, visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
