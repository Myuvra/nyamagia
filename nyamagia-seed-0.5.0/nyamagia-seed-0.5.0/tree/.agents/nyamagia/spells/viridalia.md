---
id: SP-VIRIDALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Viridalia — sync local main with the remote (fetch/merge/push) and get the WHOLE suite green, including the Docker-based integration tests

**Etymology.** `Viridalia` is built on Latin *viridis* (green): bringing the whole suite to green over a synced main. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`viridalia — sync local main with the remote (fetch/merge/push) and get the WHOLE suite green, including the Docker-based integration tests`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Bring local `main` up to date with `origin/main` with a MERGE (not rebase), confirm with the FULL suite
—including the Docker-based integration tests— and only then push. The non-obvious part of this repo is how
to deal with the Docker images the fixtures need and with Docker Hub CDN outages.

## When to use / when NOT
- USE: when the branch diverged from `origin/main` and you must integrate before pushing; when asked to
  "resolve conflicts with main", "merge and push", or "run the whole suite including integration".
- Do NOT use: if you only want a quick unit-test run without Docker (step 4a alone covers that).

## Procedure
1. **Real state.** `run` `git fetch --all --prune`, then `git status`, `git log --oneline origin/main..main`
   and `git log --oneline main..origin/main` to see both sides of the divergence. Compare dates with
   `git log -5 --format="%h | %ci | %an | %s"` over `main` and `origin/main`.
2. **Merge (not rebase).** `run` `git merge origin/main --no-edit`. This repo integrates with **merge commits**
   (see history: "Merge remote-tracking branch 'origin/main'"), it does NOT rewrite history with rebase.
   If there are real conflicts, resolve them by hand and `git commit`; often the i18n changes
   (`copy-en.json` / `copy-es.json`) auto-merge by addition and there is NO conflict.
3. **Do NOT push yet.** Verify first (steps 4-5). Push comes after green.
4. **Run the suite in two passes** (unit tests need no Docker; integration does):
   a. **Unit (no Docker):** `run` `dotnet test` over each of:
      `tests/AngelNaira.Agents.Tests`, `tests/AngelNaira.Domain.Tests`,
      `tests/AngelNaira.Infrastructure.Tests`, `tests/AngelNaira.Pipeline.Tests`.
   b. **Integration (needs Docker):** first `run` `docker info` to confirm the daemon responds.
      Then `run` `dotnet test tests/AngelNaira.IntegrationTests/AngelNaira.IntegrationTests.csproj`.
5. **If integration fails on Docker, classify the cause** (read the `Error Message`):
   - `DockerUnavailableException` / `npipe://./pipe/docker_engine` → Docker is NOT running. Ask the user to
     open Docker Desktop and retry. This is NOT a code failure.
   - `DockerImageNotFoundException: No such image: <img>` → the local image is missing. Pull it (step 6).
   This repo's fixtures use these EXACT images (confirm in
   `tests/AngelNaira.IntegrationTests/Fixtures/` and `.../CodeWorkspace/BrokerFixture.cs`):
   - `postgres:16-alpine`  (`PostgresFixture`, `BrokerFixture`)
   - `qdrant/qdrant:v1.9.0` (`QdrantFixture`)
   - `debian:bookworm-slim` (`BrokerFixture`, sandbox)
6. **Docker Hub CDN workaround (the key bit).** If `docker pull <img>` repeatedly cuts off with
   `failed to copy: httpReadSeeker ... EOF` from `production.cloudfront.docker.com` (flaky CDN), do NOT keep
   retrying the direct pull. Use Google's public mirror and re-tag with the name the fixtures expect
   (Testcontainers looks the image up by local name and, if present, won't pull it):
   ```
   docker pull mirror.gcr.io/<img>
   docker tag  mirror.gcr.io/<img> <img>
   ```
   Real example from this session: `mirror.gcr.io/qdrant/qdrant:v1.9.0` → `docker tag ... qdrant/qdrant:v1.9.0`.
7. **Retry integration** (step 4b) until 147/147 green.
8. **Push.** Only with EVERYTHING green: `run` `git push origin main`. Confirm with `git status`
   (`up to date with 'origin/main'`).

## Verification
- `run` `git status` → `Your branch is up to date with 'origin/main'` and clean tree.
- Every project in `tests/` reports `Failed: 0`. Integration: `Passed: 147, Failed: 0`.
- The image exists locally: `run` `docker image ls qdrant/qdrant:v1.9.0`.

## Anti-patterns
- ❌ Rebasing instead of merging (this repo integrates with merge commits; don't rewrite `main` history).
- ❌ Pushing before the suite is green.
- ❌ Reporting integration failures as a merge bug when they are environmental (Docker off or image missing).
   Read the `Error Message` and classify before raising alarms.
- ❌ Retrying `docker pull` in a loop against Docker Hub when the CDN gives `EOF` — use `mirror.gcr.io` + `docker tag`.
- ❌ Editing the fixtures' `.WithImage(...)` to "fix" the pull. The image is resolved by infra, not by code.

## Limits and closure

Viridalia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `sync-and-verify` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
