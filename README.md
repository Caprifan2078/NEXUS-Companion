# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.16_source.zip` (75 files). SHA-256: `aaa1737af7beb3225ce2ac746aa638935fe7c1eb4d2d8dd9d83a07211623755a`. Previously approved 0.13–0.15 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.16 verification: 98 top-level tests, 170 subtests, 71.5% Go statement coverage, three race-detector runs, nine Linux integration smoke scripts and Chromium mock API tests, Windows cross-build. Mixed research combines local documents with explicitly approved public HTTPS URLs and requires verified quotes from both categories. It is a fixed workflow, not a general-purpose autonomous agent. The composed workflow was tested with an injected model and web fetcher, and permission checks via native HTTP. Real Ollama, ComfyUI, SearXNG, external sites and native Windows operation are not independently verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
