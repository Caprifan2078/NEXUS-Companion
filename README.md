# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.14_source.zip` (68 files). SHA-256: `46f18285ef1d8675f88e15ac41ca5937e3f6a1334193b247aad4ae7ef58b52d8`. The previously approved 0.13 archive remains supported; if both are present the import selects 0.14. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.14 verification: 85 top-level tests, 151 subtests, 70.9% Go statement coverage, ten race-detector runs, eight Linux integration smoke tests, Windows cross-build. The new diagnostics checks local engine APIs without inference or an Internet search. Real Ollama, ComfyUI, SearXNG and native Windows operation are not yet independently verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
