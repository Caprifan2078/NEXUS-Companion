# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.17_source.zip` (78 files). SHA-256: `a65261ce17599bcdbc5f536736cb105fd055297fd39c568d126f401f1d1d7578`. Previously approved 0.13–0.16 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.17 verification: 102 top-level tests, 182 subtests, 71.7% Go statement coverage, three race-detector runs, ten Linux integration smoke scripts, Chromium mock API tests and Windows cross-build. Mixed research now supports bounded recovery of a saved plan, document hashes and temporary plaintext snapshots of approved web pages. Process recovery was tested with a synthetic web checkpoint and mock Ollama. Real Ollama, ComfyUI, SearXNG, external sites and native Windows operation are not independently verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
