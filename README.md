# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.33_source.zip` (130 files). SHA-256: `02ebff4e30f0b96afe008750bdd352376b712dc88a2f6083f0f13a336c68acb5`. Previously approved 0.13–0.32 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.33 verification: 168 top-level tests, 304 subtests, 73.9% Go statement coverage, full race-detector run, Go vet, 18 previous Linux HTTP/process smoke scripts, one new executable CLI smoke, JavaScript syntax and Windows cross-build. Explicit user-only repair CLI supports hash-checked apply and rollback with exclusive backups and sibling temporary file replacement. It cannot be invoked by the HTTP API or model. No execution of repaired code. No atomic filesystem CAS, power-loss durability guarantee, preservation of ACL/ownership or automatic test-based rollback. Actual inference, visual browser UI, native Windows execution and crash during replacement are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
