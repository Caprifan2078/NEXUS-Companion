# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The full 0.13 source snapshot is currently distributed as `Nexus_Companion_0.13_source.zip` (64 files). SHA-256: `cb3549e1e90592f47a1dd7841bab8da96851baac930fc98cf02593274c8d29e8`.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root to use the import workflow if available. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Real Ollama, ComfyUI, SearXNG and native Windows operation are not yet independently verified.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
