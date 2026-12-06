# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.46_source.zip` (170 files; SHA-256 `a6831efb773656b3ebab80b16513a669578474e65c8249b7860e978a67575217`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.45 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.46 verification: 217 top-level Go tests, 375 subtests, 74.3% statement coverage, full race-detector run, Go vet, 10 Python SDK unit tests, 25 Linux HTTP/process/CLI smoke scripts, offline Chromium workspace UI at 1280/390 widths, Python AST and JS syntax checks, Linux builds and Windows amd64 cross-builds of both executables. Standalone InkMindLink reads only an explicitly selected `InkMind-link.json` v1 library backup, up to 16 MiB, on confirmed count requests. Actual InkMind export schema was checked against source blob 19865c95c222f9b0601eaa0936f0bf21204ca7ae; test fixtures were synthetic. A real separate Go process reports lecture counts 3/0/4. Per-request ping/count timeout is 30 seconds; real corrupt-export test reached timeout in 30.11 seconds without false zero. No source writes or text transfer, partial schema validation only, not atomic filesystem isolation. No live Android integration, native Windows execution, actual inference or live browser/server validation. GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
