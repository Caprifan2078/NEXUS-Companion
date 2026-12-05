# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.24_source.zip` (101 files). SHA-256: `b0b1286d512a0afaf20d92d9fcc3fff07bdb508792ca47f570e6abd6c17c62c5`. Previously approved 0.13–0.23 archives remain supported; the import selects the highest approved version present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.24 verification: 127 top-level tests, 249 subtests, 73.0% Go statement coverage, three race-detector runs, fourteen Linux HTTP/process smoke scripts, Go vet and Windows cross-build. Local and mixed research now read up to 256 KiB of extracted text per file, allocate the existing 36 KiB context budget fairly across up to six documents, and rank contiguous UTF-8 passages using lexical overlap. Full extracted-text digests and byte ranges are checkpointed; old checkpoints remain compatible. Actual inference, new visual UI and native Windows operation are not verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
