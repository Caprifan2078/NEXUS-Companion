# Nexus Companion

Local-first multimodal AI assistant for Windows, written in Go. Experimental alpha, not a production release.

## Source status
The latest reviewed source snapshot is `Nexus_Companion_0.44_source.zip` (163 files; SHA-256 `1ba7dcab8aee8e4b5eb471e2b8cb91305830a1a8fa67e302062bdd5a5c066dab`). It has been built and tested locally, but the ZIP itself has not yet been uploaded to this repository. Previously approved 0.13–0.43 archives remain supported; the import selects the highest approved archive present. Source code is not yet imported.

This repository is public. Do not upload personal documents, configuration directories, job history, model weights, secrets or private logs. To initialize the full source, extract the reviewed source-only ZIP into the repository root and commit it on a separate branch, then open a pull request. Alternatively upload the exact approved ZIP to the root. The import workflow verifies its hash, tests and builds on Windows/Linux and attempts to publish a review branch. The archive is not the Windows distribution.

## Development
Go 1.23 baseline. Run `go vet ./...`, `go test ./...`, `go test -race ./...`, and `go build ./...` once the full source is present. The snapshot contains a CI workflow and mock API smoke tests. Local 0.44 verification: 208 top-level Go tests, 350 subtests, 74.2% Go statement coverage, full race-detector run, Go vet, 10 Python SDK unit tests on Python 3.13, all 24 Linux HTTP/process/CLI smoke scripts, Python AST checks, Linux build and Windows amd64 cross-build. The reusable standard-library Python SDK supports readiness, ping and document count with exact loopback URL, no redirects/proxies, separate credentials, bounded responses and strict validation. Real POSIX SDK child completes ping and counts 3 then 4 before unlink revokes access. Server authorization and two-minute TTL are unchanged. No actual third-party app adapter, OS sandbox, arbitrary command channel or long-lived session. Native Windows, Python 3.9 runtime, new browser UI run and actual model inference are unverified; GitHub Actions results are pending source import.

Keep development separate from the NEXUS application repository. Never claim a successful test or integration without evidence.
