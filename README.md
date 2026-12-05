# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest full source snapshot is `Nexus_Companion_0.18_source.zip` (81 files). SHA-256: `002c8fdddf568f12496cf4a553045441da4fc90124f1fd3f0b216e3edece49f3`. Previously approved 0.13–0.17 archives remain supported; the import selects the newest present archive. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.18 verification: 105 top-level tests, 199 subtests, 71.8% Go statement coverage, three race-detector runs, eleven Linux integration smoke scripts, Chromium mock API tests and Windows cross-build. Local ComfyUI img2img support accepts bounded PNG/JPEG input, strips metadata, and sends a fixed workflow after consent. ComfyUI retains an input copy; pending images are temporarily stored unencrypted in the queue. Actual image quality, Ollama, ComfyUI inference, SearXNG, external sites and native Windows operation are not independently verified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
