# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.26_source.zip` (107 files). SHA-256: `0fe9d035edafb19ea553e34d6db6b1fff8f64f2e5f4371402feac1526be3c776`. Previously approved 0.13–0.25 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.26 verification: 136 top-level tests, 269 subtests, 73.6% Go statement coverage, three race-detector runs, fifteen Linux HTTP/process smoke scripts, Go vet, JavaScript syntax check and Windows cross-build. Explicit local workflow mode validates one or two model-selected read-only steps (filename lookup and document analysis), requires user consent and a chosen directory, and preserves quote verification. No arbitrary paths, web access, launch, writes, data-dependent replanning or multi-step recovery. Actual inference, visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
