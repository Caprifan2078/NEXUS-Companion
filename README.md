# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.15_source.zip` (71 files). SHA-256: `0dd969fd08206fa568bbfe17fdbf6f3bfcbd98666afae6ac3ce5a2878454a08b`. Previously approved 0.13 and 0.14 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.15 verification: 91 top-level tests, 164 subtests, 71.7% Go statement coverage, ten race-detector runs, eight Linux integration smoke tests, Chromium mock API tests and Windows cross-build. Expanded web research includes one bounded local citation-coverage revision, preserving previous verified quotes and falling back when no improvement occurs. Citation coverage is not semantic accuracy. Real Ollama, ComfyUI, SearXNG and native Windows operation are not independently verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
