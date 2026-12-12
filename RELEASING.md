# Releasing

Releases are **automated** with [release-please](https://github.com/googleapis/release-please).
The `superheroes` plugin versions as a single package. release-please keeps three version
files in lockstep: the plugin's `version.txt` (the `simple` strategy's canonical file) and
both manifest copies — `.claude-plugin/plugin.json` (the version Claude Code reads for
auto-update) and `.codex-plugin/plugin.json` — via the `extra-files` map in
[`release-please-config.json`](release-please-config.json).

## The normal flow

1. Merge ordinary work to `main` with Conventional-Commit messages scoped to `superheroes`
   (e.g. `feat(superheroes): …`). A required CI check rejects a non-Conventional-Commit PR
   title before merge. Every such PR has already been **vetted by the advisor and reviewed by
   the review crew** on its way in (see [below](#pre-release-verification--the-advisor-vet)).
2. release-please maintains an **open release PR** that proposes the next version
   (`chore`→patch, `fix`→patch, `feat`→minor, `!`/`BREAKING CHANGE`→major) and regenerates
   `plugins/superheroes/CHANGELOG.md`. It bumps `version.txt` and both `plugin.json` files.
   (`chore` is a releasing type via the `changelog-sections` config — a `chore` touching plugin
   files cuts a patch and shows under a "Chores" heading.)
3. **Review the release PR — confirm it ships only already-vetted work — then merge it.** The
   owner merges (e.g. the 0.15.0 cut, PR #456); merging is the owner's act, never the advisor's
   (covenant). Merging makes the workflow create the `superheroes-vX.Y.Z` tag and publish the
   matching GitHub Release. No hand-cut release.

A change that touches **no** plugin files (repo-root `ci:`, `docs:`, `chore:`) triggers no
release, whatever its type.

### Release day

- **Land a pre-release doc pass before the release PR is clickable.** The doc-pass PR is open and
  reviewed before anyone asks the owner for the release word, and its sheet goes to the owner
  together with the release ask. Assemble the upgrade notes
  into the version being cut: from the repository root, run
  `scripts/pinned-python -B plugins/superheroes/lib/transition_notes.py assemble --plugin-root plugins/superheroes --version <X.Y.Z>`.
  It moves every note file in `plugins/superheroes/transition-notes/` (all but its README) into
  `TRANSITION.md` under `## <X.Y.Z>`: the bullets into one `### Before you upgrade` list, each
  keeping its before- or after-switching marker (per `TRANSITION.md`'s header), then each note's own
  sections. A hand-written `## Unreleased` section, if one is left, becomes that version's section.
  It then removes the files it assembled. Correct the assembled bullets' and sections' wording in
  the same PR if they need it, and add the cut row to [`ROADMAP.md`](ROADMAP.md) § The cut record.
  A `###` heading reaches `TRANSITION.md` only through a note file's assembly: to change a note's
  heading, edit its note file in a PR before the doc pass; a released section's heading cannot be
  renamed without CI failing. The pass also cannot drop, merge or add a `Before you upgrade`
  bullet, nor add a note: a note a change missed lands as its own note file in a PR before the doc
  pass. CI fails the release PR while any note file is still in the folder, and fails a doc pass
  that deletes a note file without its sections reaching `TRANSITION.md`.
- **After any docs-only merge, freshen the open release PR with `gh pr update-branch`.** The
  release PR is not a stack layer, so the stacked-PR bar on that command
  (`plugins/superheroes/rubric/native-stacks.md` § How a stack stays current) does not apply to
  it. A release PR left behind `main` runs CI on a tree that will not ship.
- **Post-merge green means both the `CI` and the `Release Please` workflows passed on `main`,
  read per commit.**
- **A workflow re-run does not pick up a moved base.** Re-running a pull request's workflow
  replays the event it first ran on, so it tests the same stale merge ref (and the same title). To
  test the PR against the current `main`, bring the branch current (update the branch, or push a
  new commit), which fires a new event.
- **A PR body or title edit re-runs only the title check.** `ci.yml` leaves out the `edited`
  event, so a body edit starts no code checks; only `pr-title.yml` runs again. A body edit never
  stands in for a CI run on a new head.
- **After the release is installed on the owner's machine, move each project's cloud builds to
  it.** A project with cloud builds and the plugin pin hook commits a new pin
  (`cloud_plugin_pin.py write`) instead of pasting setup text, unless its cloud check or readiness
  reports the setup text out of date. A project without the hook pastes new setup text.

## Pre-release verification — the advisor vet

**There is no release-time harness, benchmark, or `release-evidence` check to discharge.** The
v1 spine — and the acceptance-run / release-eval machinery that guarded it — was retired in the
v2 pivot (PR #478/#479). No live model runs in CI, and none needs to at the cut, because the
verification already happened upstream, one PR at a time.

The pre-release evidence **is the advisor's per-PR vet, accumulated**. In the v2 loop every PR
that lands on `main` has passed two independent checks before it merged:

- **Review crew** — the cross-vendor `review-code` build review, composed to complement the
  builder's vendor.
- **Advisor vet** — the Showrunner vets every PR from its artifacts against the issue/spec and
  the build brief, and posts a **durable vet receipt** on the PR (verdict plus what it probed).

So by the time release-please's PR is ready, the queue since the last `superheroes-v*` tag is
work that was *already* verified as it went in. Merging the release PR ships exactly that queue
and nothing new — the version bumps and regenerated CHANGELOG are the only diff. The release
review is therefore a **confirmation, not a re-verification**: skim the CHANGELOG against the
merged PRs, confirm each carries its vet receipt, and confirm nothing unvetted slipped in. Then
merge.

If a queued change ever looks under-vetted, the fix is upstream: vet or re-review *that PR* (or
revert it) before cutting — not a special release-time instrument.

## Adding or removing a plugin (catalog version)

When you add or remove a plugin from `.claude-plugin/marketplace.json`, bump
`metadata.version` in the **same** change — CI fails closed if the plugin set changed without
it.

## One-time owner setup (already in place once configured)

These are owner actions, performed once via GitHub settings (not by the automation):

- **GitHub App** with `contents: write` + `pull-requests: write`, installed on this repo;
  store its app-id and private key as the repo secrets `RELEASE_APP_ID` and
  `RELEASE_APP_PRIVATE_KEY`. The release workflow uses this App token (so release PRs run CI
  and the App's authority is bounded to releases).
- **Merge method: squash-only** (disable merge-commit and rebase), with the squash subject set
  to the PR title — so the validated PR title is the message release-please reads.
- **The `main protection` ruleset** (Settings → Rules → Rulesets; classic branch protection is
  retired — the ruleset is the single home for these rules) requires a pull request and the
  status checks `validate` and `pr-title` (both pinned to the GitHub Actions app), with
  branches required to be **up to date** before merging, plus no-force-push and no-deletion.
  **Repository admins are the ruleset's bypass actors** — the owner may bypass when genuinely
  needed (prefer a PR anyway). The release App is *not* a bypass actor, so every rule applies to
  it.
- **Tag-protection rules for `*-v*`** so published tags can't be moved.

## Before the first release (one-time verification)

Before merging the first real release PR, run release-please in **dry-run** with the App
token and confirm two things against an existing release:

- the tag it proposes matches the retained scheme **`superheroes-vX.Y.Z`** (e.g.
  `superheroes-v0.7.1`, not `v0.7.1` or `superheroes/0.7.1`) — if it renders differently,
  set `include-component-in-tag` / `include-v-in-tag` / `tag-separator` explicitly in
  `release-please-config.json` before the first release; and
- the regenerated `CHANGELOG.md` renders cleanly when prepended to the existing
  hand-written entries.

Verify the tag + GitHub Release appear as expected before relying on the automation.

## Troubleshooting — a commit silently excluded from the release

Release-please's conventional-commit parser can crash on a squash-commit **body**. Since
2026-10-02 this repo merges title-only (the squash commit message default is blank and merges
pass `--body ""`, owner-ruled), so new commits carry no body; older commits baked PR bodies in. The affected commit is then
silently dropped from both version calculation and the changelog while the workflow still reports
success — a known upstream bug ([googleapis/release-please#2564](https://github.com/googleapis/release-please/issues/2564),
cited, not filed by us).

**How you find out:** the release workflow's tripwire step fails within minutes of the merge,
naming the excluded commit(s). The check lives at `.github/scripts/check_release_bump.py`.

**Remediation — the recorded pattern:** land an **empty commit** whose subject re-states the
dropped commit's clean conventional title (`git commit --allow-empty`), through a normal PR —
**one PR per re-statement**, because squash-merge here replaces commit titles with the PR title
(the conventional-commit payload release-please reads). Bundling several re-statements into one PR
([#739](https://github.com/rosebits-dot-studio/superheroes/pull/739)) collapsed them into a single scope-less
squash commit. Worked examples: PR [#673](https://github.com/rosebits-dot-studio/superheroes/pull/673) (first
incident); PRs [#740](https://github.com/rosebits-dot-studio/superheroes/pull/740) and
[#741](https://github.com/rosebits-dot-studio/superheroes/pull/741) (second incident — the correct shape, one
PR per re-statement). release-please then regenerates the release PR correctly. **Never hand-edit
a version** in `version.txt`, either `plugin.json`, or `.release-please-manifest.json` — the
release PR is the only thing that moves versions.

The re-statement is a *new* commit, so the originally-dropped SHA never appears in the
changelog (the shipped 0.23.0 changelog carries `4fe4d89` / `6743317`, never the originals).
Record the pair — original SHA **and** replacement SHA — in `.github/release-exclusions.txt`
so the tripwire stays green on the remediated state and the incident stays on the record. A row
**only** suppresses the alarm once the **replacement commit is actually in the release**; the
ledger is a record of completed remediation, never a way to wave one off.

**One limit:** the expected bump is derived from commit **titles** only. A `BREAKING CHANGE:`
footer that lives in a commit **body** does not raise the floor — bodies are both the upstream
crash surface and, for commits from before the 2026-10-02 title-only rule, a false-alarm surface.
Such a commit is reported as a notice instead, so the case is visible rather than silently
absorbed.

The same check is runnable locally (`scripts/pinned-python .github/scripts/check_release_bump.py`) for a
pre-cut audit — that manual run is how the second incident was caught.

## Recovery

A failed release run is visible in the Actions tab and is safely re-runnable; re-running
completes the Release for an already-created tag (the tag is the idempotency anchor, so a
re-run never double-releases). If the Action cannot finish, cut the missing Release by hand
for the existing tag with `gh release create superheroes-vX.Y.Z`.
