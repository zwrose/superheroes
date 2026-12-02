# Transition notes

This file records consumer-visible shape changes across superheroes releases. Read it before you
upgrade a caller that invokes dispatch CLIs, reads dispatch results, or depends on a result key.

A change owes a note when it drops, renames, or newly requires an argument, a result key, or a
result shape a consumer depends on. The newest release comes first; each release section names the
release it belongs to and lists every change with its replacement.

A change never writes its note into this file. It writes the note as its own file in
`transition-notes/`, named for its issue number (`<issue>.md`, or `<issue>-<slug>.md` for a second
note from the same issue): a `### Before you upgrade` list of its bullets, each opening with its
marker as the next paragraph says, then its own `###` section or sections. No two changes touch the
same file, so their notes never conflict. The release doc pass assembles every note file into the
version being cut with `lib/transition_notes.py assemble`, which removes the files it assembled.
Until then a note lives only in its file, and a reader that needs the unreleased notes calls
`transition_notes.transition_text`, which shows them as `## Unreleased`. CI fails a note file of the
wrong shape, a change that adds a note to this file directly, and the release pull request while any
note file is still unassembled.

Open each bullet of a section's `### Before you upgrade` list with a marker: `**Before switching.**`
when the adopting seat must finish it before it switches to the new version, or
`**After switching.**` when it is owed once the seat runs the new version. adopt-version holds the
switch only on before-switching steps, and a bullet with no marker counts as before switching.

Switching is the advisor seat moving to the new plugin root. A local lane runs the plugin root its
advisor launched it on until handback, whatever installs meanwhile, so a running lane never
switches: it moves to a new version only when the advisor relaunches it after adopting. A
before-switching step therefore binds the advisor's seat and every lane it launches after
switching, never a lane already running.

## 0.52.2

### Before you upgrade

Check these in a consuming project when it adopts 0.52.2. Each step names the note it comes from.

- **After switching.** **Paste new setup text into each cloud environment, then run the cloud check, so cloud sessions start with the hook that no longer grows the environment file; a pin commit alone does not load it, and a project with the plugin pin hook still makes its pin commit first, before the paste and the check.** A session whose environment file has already grown is reduced to one copy of each line at its next start or resume from a 0.52.2 plugin root, and a session stuck with every shell command failing recovers when it is resumed after its environment runs the new hook. See [Start hook: the environment file holds one copy of each line](#start-hook-the-environment-file-holds-one-copy-of-each-line).

### Start hook: the environment file holds one copy of each line

- **The change.** The plugin's SessionStart hook (the start hook in `hooks/`) used to append its lines to the session's environment file (`CLAUDE_ENV_FILE`) on every start, about 1 KB each time, and never removed old ones. The host runs that file ahead of every shell command. A session started or resumed many times (about 130 starts) grew the file past the operating system's limit for one argument, and every shell command in that session and its subagents then failed with an argument-list-too-long error. The hook now replaces the lines it wrote before: after any number of starts the file holds one current copy of each, with the newest value. Lines the hook did not write are kept unchanged and in order. The new file is written beside the old one and renamed over it, so the host never runs a half-written file. When that write fails, the old file is left as it was.
- **What did not change.** The lines are `SUPERHEROES_HOST_MODEL`, `SUPERHEROES_SESSION_TRANSCRIPT`, `SUPERHEROES_SESSION_TRANSCRIPT_FROM`, `unset SUPERHEROES_REVIEWER_PASS`, `SUPERHEROES_REVIEWER_PASS_SHA256` and `SUPERHEROES_START_COPY`. No name, value or line form changed, so nothing that reads them changes. Nothing is owed by a caller: no argument, result key or result shape changed.
- **Recovery.** A session whose file has already grown is reduced to one copy of each line at its next start or resume, once the new hook is what runs at start. A session already stuck, with every shell command failing, recovers when it is resumed after its environment runs the new hook. The host runs the start hook on resume even with an oversized file, and the next shell works after the rewrite. This was measured with a disposable session whose file was grown to about 270 KB.
- **Cloud environments.** The start hook's own file is one of the files a cloud session's start reads from the copy the setup text installed (`START_HOOK_READS` in `lib/cloud_setup_text.py`), so the changed hook reaches a cloud environment only through new setup text. Paste new setup text into each cloud environment and run the cloud check. A pin commit alone does not load it, but a project with the plugin pin hook still makes its pin commit first (write, commit, push), then pastes, then runs the check: the check fails while the pin names the older release. A project with the plugin pin hook sees its cloud check report the setup text out of date until it pastes. A project without the hook pastes for every release as before.
- **Local sessions.** Nothing is owed: a local session runs the hook from the plugin root it starts with, so it runs the new hook at its next start from a 0.52.2 root. A lane resumed with its recorded `--plugin-dir` keeps that root's hook: a lane recorded on an older root keeps the old hook, and its file keeps growing, until it is adopted (a fresh launch) from the 0.52.2 root.

## 0.52.1

### Before you upgrade

Check these in a consuming project when it adopts 0.52.1. Each step names the note it comes from.

- **After switching.** Nothing is owed by a caller: a review that hands back only for the owner's choices now writes a record that reads `awaits-owner` with no withheld-certificate line when every finding has an outcome and the owner's choices are the only lines left open, so the merge sheet asks no separate go-ahead for it; the record account's `uncertified` entry and the driver's certification gain optional keys. See [Review record: an owner-choice-only hand-back keeps its certificate](#review-record-an-owner-choice-only-hand-back-keeps-its-certificate).
- **After switching.** Nothing is owed by a caller: a review record for an owner-choice-only hand-back whose waiting findings the owner has all ruled on now reads `reviewed` when it is written again with those rulings, every finding has an outcome, every other finding keeps the outcome the session gave it, and nothing else is open, so the merge sheet asks no separate go-ahead over the withheld certificate. See [Review record: a fully ruled owner-choice hand-back reads reviewed](#review-record-a-fully-ruled-owner-choice-hand-back-reads-reviewed).
- **After switching.** **A caller that shows why a decision a finding cites is not on record reads the finding's new optional `decisionNotOnRecord` key, and reads both that key and any such warning in `reason` as a pointer to check the source the finding's `decidedBy` names, never as the decision's current state.** The writer no longer adds that warning to the finding's `reason`. See [Review record: the not-on-record warning moves to its own field](#review-record-the-not-on-record-warning-moves-to-its-own-field).

### Review record: an owner-choice-only hand-back keeps its certificate

- **The change.** A review session that hands back `handed-back` / `owner-choice-open` and has nothing left but findings only the owner's choice can settle no longer withholds its certificate, provided every finding has an outcome. Its record reads `awaits-owner` (or `not-reviewed` when some other line, such as a missing review, still stands), and the owner's answers on the waiting findings' cards plus the saved Merge verdict are the go-ahead. Every other hand-back kind and every other non-converged terminal still withholds the certificate as before.
- **New optional keys.** The round driver writes `certification.ownerChoiceOnly: true` when no owner ruling is left unsent to a fixer, no panel is incomplete, and the break-it kept check finds nothing to park on; otherwise it writes `certification.ownerChoiceGap`, one string naming why. The session writer copies the stamp into the record account's `uncertified` entry as `"ownerChoiceOnly": true`, which the account validator accepts only as exactly `true` and only on a `handed-back` entry. A hand-written account's entry never lifts the certificate.
- Nothing is removed or renamed. A saved session from an earlier driver version is never stamped, so it reads as it did before.

### Review record: a fully ruled owner-choice hand-back reads reviewed

- **The change.** A record whose session handed back `handed-back` / `owner-choice-open` with the driver's `ownerChoiceOnly` stamp, written again after the owner's rulings were recorded in `ownerRulings`, leaves the withheld-certificate line out when every finding the session left for the owner now reads `ruling` through a resolving owner-ruling citation and every other finding keeps the outcome the session gave it. A Minor or Nit listed for the merge verdict and left as `left-for-owner` needs no ruling; one with no outcome still keeps the line. It reads `reviewed` when nothing else is open. Before, the line came back once nothing waited.
- **Still withheld.** Always: a finding with no outcome, every other hand-back kind and terminal, and a hand-written account's entry. Once no finding still waits for the owner: a finding the session left for the owner that the record settles another way (a carried check, a scope ruling, the advisor's bound), and any other outcome that changed when the record was written; while a finding still waits, the line stays out, and the record reads `awaits-owner` when the waiting findings are its only open items, as before.
- Nothing is added, removed or renamed in the account, the extras or the record.

### Review record: the not-on-record warning moves to its own field

- **The change.** When the record writer finds that a decision a finding cites is not on record, the finding stays or becomes `left-for-owner`, keeps its reason as it was, and carries the failure in a new optional key, `findings[].decisionNotOnRecord`, a non-blank string. Before, the warning that the cited decision, ruling or bound is not on record was added to the finding's reason, and a ruling that later resolved kept those stale words. The writer now adds no such words, and drops the key from any finding whose outcome is no longer `left-for-owner`.
- **How to read it.** The key records what the writer found when it wrote that record, and reading a stored record never checks the decision again. A record does not say which version wrote it (every record reads `review-record/1`): an earlier writer keeps old warning words in `reason`, and one still running during an upgrade can carry the key onto a finding whose ruling has since resolved, on a record that can stay a PR's latest. So on any record, read the key and any old warning words in `reason` as a pointer to check the decision at the source the finding's `decidedBy` names (an owner-ruling comment, which can sit on another issue, a Canon entry, or another registry), never as the decision's current state.
- **Who reads it.** The PR sheet shows the key's text after the reason only for a finding listed for the merge verdict; the author of an owner card reads the key when writing the card's context. The account validator refuses the key when it is not a non-blank string.
- **Earlier records.** A finding stamped by an earlier version keeps its words in `reason`, including when a later session carries it into a new record, whatever its outcome there (a resolved `ruling`, `fixed`, or still `left-for-owner`); nothing rewrites them.
- Nothing is removed or renamed.

## 0.52.0

### Before you upgrade

Check these in a consuming project when it adopts 0.52.0. Each step names the note it comes from.

- **Before switching.** **Upgrade the Codex CLI to 0.166.0 or later on every machine and cloud environment that runs codex seats.** The codex default is `gpt-6.2-sol` (GPT-6.2 Sol), and an older CLI is refused at preflight with `codex-cli-too-old`, before any codex seat runs. See [Codex: GPT-6.2 Sol default, GPT-6.2 Astra top rung, Codex CLI 0.166.0](#codex-gpt-62-sol-default-gpt-62-astra-top-rung-codex-cli-01660).
- **After switching.** **Nothing is owed by a caller: a seat map with a seat in a maker's family other than the author's (one the map's `makerFamilies` or the session's makers name) now carries a `maker-family` violation for that seat, so its certificate reads `-constraint-violated` where it read the plain shape or `-degraded` before. A map whose `makerFamilies` is malformed never has its `critical-diversity` excused by liveness, so some such maps that read clean now read `-constraint-violated` too.** No key, token or result shape changes. See [Seat map: a seat in any maker's family is a maker seat](#seat-map-a-seat-in-any-makers-family-is-a-maker-seat).
- **After switching.** **Nothing is owed: `review_record.py` gains the verb `read-all --pr <n>`, and `read` answers as before.** The advisor's gardening pass now gathers every review record of a PR with it. See [Review record: read-all returns every review record of a PR](#review-record-read-all-returns-every-review-record-of-a-pr).
- **After switching.** **Nothing is owed: a PR that conflicts with its base now goes back to its builder, and the advisor no longer commits a conflict resolution.** No command, argument or result changes. See [Merge train: a conflicting PR goes back to its builder](#merge-train-a-conflicting-pr-goes-back-to-its-builder).
- **After switching.** **Nothing is owed by a caller: `head_coverage.py check` gains `--union-proof FILE`, and every answer without it is unchanged.** A vet that merged a PR with its base to test the union may record a proof so a later bring-current identical to that merge keeps the owner's word. See [Head coverage: a bring-current identical to the vet's tested union keeps the owner's word](#head-coverage-a-bring-current-identical-to-the-vets-tested-union-keeps-the-owners-word).
- **After switching.** **A caller that passes `--commit` to `cloud_plugin_pin.py write` or `remove` is now refused `commit-not-used` and nothing changes; `status` reads `--commit` as before.** See [Cloud plugin pin: write and remove refuse a commit they would not use](#cloud-plugin-pin-write-and-remove-refuse-a-commit-they-would-not-use).
- **After switching.** **Nothing is owed by a consuming project: in the superheroes source repository an upgrade note is its own file in `plugins/superheroes/transition-notes/`, assembled into TRANSITION.md at the release doc pass.** No command, argument, result key or shape a consumer reads changes, and adopt-version reads the installed release's TRANSITION.md as before. See [Upgrade notes: one file per change, assembled at release](#upgrade-notes-one-file-per-change-assembled-at-release).
- **After switching.** **Nothing is owed: a storage-mode flip also moves the review decisions file and sets superseded legacy profiles aside, and `mode_migrate.py preview` gains `setAside`, `leftInPlace` and `overwrites`.** A caller that reads only the existing keys reads them as before. See [Storage move: the decisions file and legacy profiles](#storage-move-the-decisions-file-and-legacy-profiles).
- **After switching.** **Nothing is owed: a project with leftover settings copies sees one short notice at the start of every session, and configure routes it to the fix path; retiring them is optional and asks first.** A project with none sees no change. See [Leftover settings copies: named at session start, retired by configure](#leftover-settings-copies-named-at-session-start-retired-by-configure).
- **After switching.** **Nothing is owed by a caller: `head_coverage.py check` answers `judgement` (`conflict-fix`) for a builder's merge that hand-fixed a code conflict, where it answered `needs-review`, and the sheet input's `carriedForward` gains the optional `conflictFix`.** Every other answer is unchanged. See [Head coverage: a builder's code-conflict fix is judged by the vet](#head-coverage-a-builders-code-conflict-fix-is-judged-by-the-vet).
- **After switching.** **Paste the new setup text into each cloud environment once, then run the cloud check: the check gains a `start` part, which fails while the environment's setup text predates this release, because the older start hook leaves no record of the plugin copy it ran.** This is the same one paste the cloud setup stamp step asks for (this release changes both the stamp's definition and files the start hook reads); a pin commit alone does not clear it. See [Cloud check: the start hook's plugin copy is read back](#cloud-check-the-start-hooks-plugin-copy-is-read-back).
- **After switching.** **Nothing is owed by a caller that does not read the new keys: a verifier, second-test or test-correction answer that names none of the items it was given is recorded as silent.** The round gains `silentSeats`, the decisions gain `verifiers-silent`, `second-test-silent` or `break-it-correction-silent`, and the review's degradations gain a `silent-seat` line; the items fold as before. A verifier is not asked again; a second-test or test-correction seat is first asked once more (see "Second test: a silent seat is asked once more"). See [Review loop: a seat that answers none of its items is recorded as silent](#review-loop-a-seat-that-answers-none-of-its-items-is-recorded-as-silent).
- **After switching.** **An advisor marking an issue build-ready passes `--issue <n> --repo <owner/name>` to `issue_contract.py check-build-ready`; nothing else is owed by a caller.** See [Build-ready check: native blocker edges](#build-ready-check-native-blocker-edges).
- **After switching.** **Nothing is owed by a caller: a build that starts at a head another lane produced re-runs every bite-proof record its branch carries and posts the tally in its build record.** No command, argument or result changes. See [Recovery: inherited bite-proofs are re-run on the new head](#recovery-inherited-bite-proofs-are-re-run-on-the-new-head).
- **After switching.** **Nothing is owed: in auto mode the timeout hook refuses a Bash call that names no `timeout`, with a reason naming `timeout: 600000`, so no owner approval prompt appears, and the model re-issues the call once; in every other mode the hook rewrites the call as before.** An owner who wants the hook off sets `BASH_DEFAULT_TIMEOUT_MS=600000` in the settings `env` (the host then defaults Bash calls to 600 s itself). See [Bash timeout hook: auto mode refuses instead of rewriting, and a setting switches it off](#bash-timeout-hook-auto-mode-refuses-instead-of-rewriting-and-a-setting-switches-it-off).
- **After switching.** **Nothing is owed by a caller that does not pass the new flag: `head_coverage.py check` takes a repeatable `--base-at-review SHA`, and the check's `why` gains the tokens `base-at-review` and `base-at-review-ignored`.** An advisor that straightens a stack now passes the flag once for each head the layer below had before a rewrite, on the coverage check and the carry check of every layer above the bottom (merge-train.md item 4(g) and item 6). See [Head coverage: a stack layer whose layer below was rewritten](#head-coverage-a-stack-layer-whose-layer-below-was-rewritten).
- **After switching.** **Nothing is owed: a project that keeps both an in-repo and a global core.md now reviews against the one its storage mode selects, so review setup's `$CORE` and the calibration-read stamp name the same file the verify read already used.** A project with one core.md reads exactly as before. See [Review dispatch core: the core.md the storage mode selects](#review-dispatch-core-the-coremd-the-storage-mode-selects).
- **After switching.** **Nothing is owed: a project that kept an old in-repo review-crew layer, core.md or legacy profile after moving to global storage now reviews on the global settings, and cloud setup for a global project that holds a hero layer records the storage mode before it places the calibration, or refuses `storage-mode-unrecorded`.** A project with one layer and one core.md reviews exactly as before. See [Calibration: the layer and core.md the storage mode picks](#calibration-the-layer-and-coremd-the-storage-mode-picks).
- **After switching.** **Nothing is owed: five field gotchas are now doctrine lines, and no command, argument or result changes.** Builders, review orchestrators, the pilot and the advisor follow them from their next read. See [Field gotchas: five doctrine lines move into the plugin](#field-gotchas-five-doctrine-lines-move-into-the-plugin).
- **After switching.** **A project with the plugin pin hook pastes new setup text once: the setup stamp now counts only what a cloud session reads before the pin hook switches the plugin, so the stored stamp, computed the old way, reads out of date.** No recompute is possible: the stored stamp is an opaque digest, and the setup record's `pluginVersion` names the last checked (pinned) release, not the release the setup text installed, so nothing stored names the installed release well enough to compute the stamp for it. The cloud check reports the setup text out of date once, and `adopt_version.py plan --project` says so through `stampDefinitionChanged`. After that paste, a release asks for a paste only when it changes the setup text's own steps, the plugin's SessionStart registrations or a file the start hook reads, or when an out-of-repo calibration or the setup commands change. The start hook reads lib modules that most releases change, so that is still most releases: replayed over 0.46.0 to 0.51.0, six of nine. A project without the hook is unaffected. See [Cloud setup stamp: only what a session reads before the pin swap](#cloud-setup-stamp-only-what-a-session-reads-before-the-pin-swap).
- **After switching.** **Nothing is owed: configure's view, the review-crew doctor and adopt-version's plan now name a core.md seat pin for a seat no roster has; remove such a pin with /superheroes:configure.** See [Stale seat pins are named](#stale-seat-pins-are-named).
- **After switching.** **Nothing is owed by a caller that does not use the new edge or the new flag: a Guardian ledger record that is `declined` or `triaged-out` may now advance to `filed` when it carries a non-empty `issue`, and `guardian_sweep.py commit-ledger` takes an optional `--recoveries <file>`.** Every other move off a `triaged-out`, `declined`, `accepted` or `verified-fixed` record is still refused. The `commit-ledger` result gains the keys `recoveries` and `recoveriesSkipped`, both `[]` when no file is given. See [Guardian: a declined or triaged-out finding advances to filed when an issue is filed for it](#guardian-a-declined-or-triaged-out-finding-advances-to-filed-when-an-issue-is-filed-for-it).
- **After switching.** **Nothing is owed by a caller that writes no new kind: a finding's `decidedBy` may now be of kind `scope-ruling` or `advisor-bound`, the vet receipt gains the marker lines `<!-- superheroes:scope-ruling key=<findingKey> -->` and `<!-- superheroes:advisor-bound rounds=<n> -->`, and the decision sources the record writer hands `finding_outcomes.on_record` gain the keys `reviewPr`, `reviewRounds`, `findingKey` and `findingSeverity`.** See [Review record: an out-of-scope ruling and the advisor's bound are recorded decisions](#review-record-an-out-of-scope-ruling-and-the-advisors-bound-are-recorded-decisions).
- **After switching.** **Nothing is owed: a cloud build now makes its build worktree under the session's working directory and never moves the session into it.** See [Cloud builds: the build worktree sits under the working directory, and the session never enters it](#cloud-builds-the-build-worktree-sits-under-the-working-directory-and-the-session-never-enters-it).
- **After switching.** **Nothing is owed by a caller: a second-test or test-correction seat whose answer names none of its items is now asked once more, once per round for each of the two logical phases, before its findings fold.** No argument is dropped, renamed or newly required. See [Second test: a silent seat is asked once more](#second-test-a-silent-seat-is-asked-once-more).

### Merge train: a conflicting PR goes back to its builder

- **What changes in the advisor's practice.** When an open PR, a single PR or a layer of a stack, conflicts with its base, or bringing it current meets a conflict, the advisor sends it back to its builder (a cloud lane by a send-back order in the issue's STATE line plus the relay, a local lane by its own session, a lane whose session is gone by an adoption, except a stack layer above the bottom, which cannot be adopted before it holds the layer below's head and so is parked to the owner). The builder makes the merge commit, pushes it and hands back; the vet judges the builder's conflict fix first, and a scoped returning review of the merge runs only when the vet calls the fix material or the head-coverage check answers `needs-review` for another reason (see [Head coverage: a builder's code-conflict fix is judged by the vet](#head-coverage-a-builders-code-conflict-fix-is-judged-by-the-vet)). Before, duty 6 listed conflict resolution under an advisor-authored recipe among the mechanical duties a subagent could do, and the merge-train guide sent only a conflicting stack layer back.
- **Why.** The vet must be independent of whoever made the fix. A resolution the advisor commits has no independent judge, and the head-coverage check read it `needs-review`, which put the PR outside the owner's merge word and sent its sheet back unsigned though nothing material changed. A builder's resolution has one: the check answers `judgement` (`conflict-fix`) for the vet to clear or call material.
- **Unchanged.** The red train's craft fix and a union fix riding the last open PR.
- Homes: `skills/showrunner/SKILL.md` duty 6, `skills/showrunner/reference/merge-train.md` § A PR that conflicts with its base goes back to its builder, `skills/showrunner/reference/excuses.md`, `rubric/review-discipline.md` (post-handback merges).
- Replacement. None: no key, token, argument or result shape changes.

### Seat map: a seat in any maker's family is a maker seat

- **The rule.** `verify()` (and so a receipt's stored `violations`, `derived_violations`, `classify_violations` and the driver's projections) raises `maker-family` for a filled seat whose family is any maker family other than the author's that the map's `makerFamilies` or the session's makers (`extra_makers`) name, whatever the liveness evidence says, because the composer never seats one. A non-string or empty member names no maker. The author's own family keeps its rule: a breach only when an alternative family was live, otherwise the `same-family` degradation.
- **What a reader sees differently.** A panel seated in another maker's family read `full-panel-confirmed` (unpinned seats, a submitted `critical-diversity` excused by liveness) or `-degraded` (pinned seats, excused by pin), independent. It now reads `full-panel-confirmed-constraint-violated` (or `audited-chain-constraint-violated`) with driver `seat-map-violation`, and the degraded prose names `maker-family (seat …)`. The review record already demoted such reviewers, so no merge path opens or closes; only the certificate label changes. A panel with every seat outside every maker's family and a well-formed `makerFamilies` (or none) reads as before.
- **The liveness excusal.** `classify_violations` now counts the session's makers, as well as the map's, as makers when it asks whether a second critical family was reachable, so a maker's family is never counted as a live alternative (registry row V953-a). With a seat in any maker's family already a breach, this cannot clear a panel seated in a maker's family.
- **A malformed maker list.** When a map carries `makerFamilies` that is not a list of non-empty strings (a string, say, or a list with a number in it), its `critical-diversity` is never excused by liveness: the record stays unexcused with evidence `unproven-liveness`, as for an unknown author. The pin excusal is unchanged. This is stricter than before: an all-cursor panel whose `makerFamilies` is a string, with only claude and cursor live, read `full-panel-confirmed` (its `critical-diversity` excused by liveness) and now reads `full-panel-confirmed-constraint-violated`.
- Replacement. None: no key, token, argument or result shape changes.

### Review record: read-all returns every review record of a PR

- **The verb.** `python3 -B lib/review_record.py read-all --pr <n>` answers `{"ok", "pr", "records", "unreadable"}`. `records` lists every record of the PR that parses, oldest first, each with its `url`. `unreadable` lists each record comment that does not, as `{"id", "url", "detail"}`. It refuses `review-record-missing` when the PR has no record comment and `review-record-gh-failed` when the comments cannot be listed. Exit 0 when `ok`, else 1.
- **The reading.** A record comment that does not parse, or raises while parsing, is named in `unreadable` and never costs another record. A record changed in transit that still parses is in `records` with its `transitDamage`.
- **The gardening pass.** Duty 3 feeds `records` plus every `unreadable` entry to the tally and to the measures row, so a PR with an unreadable record reads as incomplete evidence, never as a short list.
- Replacement. None: no existing key, token or shape changes; `read` is unchanged.

### Head coverage: a bring-current identical to the vet's tested union keeps the owner's word

- **The proof.** `lib/head_coverage.py check` takes `--union-proof FILE` beside `--proof FILE`: `{"schema": "union-probe/1", "probe": <full commit sha>, "tree": <full tree sha>, "base": <full commit sha>, "receipt": {"command": <non-blank string>, "exitCode": 0, "tree": <full tree sha>}}`. The vet writes it when it merged the PR with its base, or with a PR about to land in it, and ran the tests on that merge in a clean detached worktree. An unreadable file is a usage error (exit 2); a readable file of the wrong shape is ignored with reason `malformed`.
- **The rule.** The proof is consulted only when the check without it does not answer `proven` and the review record is an ok, unabandoned record with a full final commit sha (otherwise `not-consulted`). Git then checks, in order: the shape (`malformed`); the receipt, with exactly the keys `command`, `exitCode` and `tree`, a non-blank command, exit code 0 and the proof's tree (`no-receipt`); that the check's `--base` is exactly the proof's `base` commit, an equal tree not being enough (`other-base`); that the probe reads as a commit (`probe-unreadable`); that git's tree of the probe is the proof's `tree` (`tree-unconfirmed`); that the probe has exactly two parents, the base and one other commit that is the commit the record certifies or one the check, with no union proof, answers `proven` from that commit (`other-commit`); that the base is an ancestor of the head (`head-not-current`); and that the head's tree is git's tree of the probe, every file identical byte for byte and mode for mode (`other-tree`).
- **What a reader sees differently.** A code bring-current whose head tree is the vet's tested union probe on the same base now answers `proven` with why token `proven-union`, so the carry check covers it and the sheet is republished carried, with the owner's word kept. Before, it answered `needs-review` and the owner re-signed. Anything else, one byte or one mode different included, is unchanged, and a failing test adds only the why line `union-probe-ignored: <probe> <reason>`. The result gains `unionProbe` (with `covers`, the files the check had left) only when a proof was given. Two why tokens are new: `proven-union` and `union-probe-ignored`. The vet passes the same proof on the coverage check and on the carry check.
- Replacement. None: no key, token, argument or result shape changes without the new argument.

### Cloud plugin pin: write and remove refuse a commit they would not use

- **The change.** `cloud_plugin_pin.py write` and `remove` given `--commit` answer `{"action": "refused", "reason": "commit-not-used", "detail": …, "changed": []}` and change nothing. Before, they ignored it, so `write --commit <sha>` pinned the release installed on this machine, not the commit asked for.
- Replacement. Drop `--commit` from `write` and `remove`; pass it to `status` only.

### Upgrade notes: one file per change, assembled at release

- **Where a note goes.** A builder writing an upgrade note writes it as its own file in `transition-notes/`, named for the issue (`<issue>.md`, or `<issue>-<slug>.md`), never into TRANSITION.md. Two changes never touch the same file, so their notes do not conflict at merge.
- **The shape.** A `### Before you upgrade` list of the change's bullets, each opening with `**Before switching.**` or `**After switching.**`, then the change's own `###` section or sections, with no `#` or `##` heading.
- **When it is assembled.** At the release doc pass, `scripts/pinned-python -B plugins/superheroes/lib/transition_notes.py assemble --plugin-root plugins/superheroes --version <X.Y.Z>`, run from the repository root, moves every note file into that version's section and removes the files. A hand-written `## Unreleased` section left in the file becomes that version's section.
- **What CI checks.** On every pull request, each note file must have that shape. A pull request that adds a `###` note heading or a Before-you-upgrade bullet straight into TRANSITION.md fails, unless the sections are those of note files it removes. A `###` heading reaches TRANSITION.md only through a note file's assembly: to change a note's heading, edit its note file before the doc pass; a released section's heading cannot be renamed without CI failing. The release pull request fails while any note file is still unassembled.
- **Readers.** A test or tool that reads TRANSITION.md's unreleased wording reads `transition_notes.transition_text(<plugin root>)`, which renders the unassembled notes as `## Unreleased`. adopt-version is unchanged.
- Replacement. None for a consumer.

### Storage move: the decisions file and legacy profiles

- **The change.** A flip carries the decisions copy reviews read now to the target side's slot: `<repo>/.claude/review-decisions.json` in the repo, `<project store>/config/review-decisions.json` out of it. When the review calibration file read now stays where it is, the original is kept as well, so the decisions are found whichever side is read after the flip. No copy is ever carried over the one read now. When a review calibration is read but no decisions file is, the flip carries nothing. When there is no review calibration at all (no review layer and no legacy profile), the flip carries the first regular decisions file on the moving side, replacing any copy at its target. It sets aside a second decisions copy, and each legacy review or test-pilot profile whose hero's layer moves in the same flip while a populated `core.md` supplies its facts, into one dated folder, `leftover-backups/<UTC stamp>-storage-move/` under the out-of-repo project store, with a `retired.json` manifest written before any copy. Every moved or set-aside file is copied byte for byte.
- **Files other sessions write stay behind.** The decisions copy read now and the legacy test-pilot profiles are files a review or a test-pilot run in another session may write while the move runs. So the move copies them and never deletes the originals: each original stays where it was and is named in `undeleted`. `python3 -B <plugin root>/lib/leftover_settings.py list --cwd .` lists them as leftover settings copies until they are retired: `retire --cwd . --owner-authorized true --list-digest <the listing's digest>` moves exactly that list to a dated backup folder. The session-start notice and configure's fix step offer this to you (see [Leftover settings copies: named at session start, retired by configure](#leftover-settings-copies-named-at-session-start-retired-by-configure)). This narrows the "no leftovers" promise for those files only. Until a legacy test-pilot profile left in place is retired, test-pilot keeps reading it, and the blocks beside it. A write landing on one of them during the move is never lost: it is at the original, at the copy, or both. Each one is copied a last time just before the switch, and once the switch makes the copy the one read, the move never copies over it again.
- **What the preview reports.** `mode_migrate.py preview` gains `setAside` (`[{"from", "to"}]`), `leftInPlace` (`[{"path", "why"}]`, `why` one of `only-copy`, `not-a-regular-file`, `shared-path`, `retained` (a decisions copy the flip neither carries nor sets aside), `has-artifacts` (a legacy test-pilot profile with blocks or manifests beside it, which stays so they are still found) and `kept-with-sibling` (a legacy test-pilot profile that stays because another one does, so the flip never changes which one is read)) and `overwrites` (each target path of a moved file that already exists and that the flip replaces).
- **What `execute` can now answer.** `{"status": "blocked", "reason": "recover-first"}` when an earlier move was interrupted and its journal is still at the store: nothing is changed; run `mode_migrate.py recover` first, then the move again. `{"status": "blocked", "reason": "plan-changed: …"}` when the tree changed between the plan `execute` was handed and the moment it takes the lock, inside one `execute` run, or when the dated set-aside folder the plan named has appeared since (nothing is changed, and an earlier backup in that folder is never written over; run the move again). A separate `preview` run is not bound to it: `mode_migrate.py execute` plans afresh, so a change made after the preview command is moved on the new plan. `{"status": "done-with-leftovers", "undeleted": [<path>, …]}` when the move finished but left a source in place: a file other sessions write (above), one that could not be deleted, or one whose bytes changed after its copy and still differ after a few fresh copies (a source whose bytes are not at its copy is never deleted). Any finished move, `recover`'s included, adds `overwritten` (`[{"path", "backup"}]`) when it replaced a file already at a target path; that file's prior bytes are kept in a dated `leftover-backups/<UTC stamp>/` folder, never dropped.
- **Undo.** `python3 -B <plugin root>/lib/leftover_settings.py restore --cwd . --backup <folder>` puts a set-aside folder back; it never overwrites a present path and is refused in a cloud session. It returns set-aside files only: a carried decisions file stays where the flip put it.
- **What did not change.** The calibration files, definition documents and work-item records move exactly as before, and `calibration`, `definitionDocs`, `workItemRecords` and `disclosure` keep their meaning (a carried decisions file is listed under `calibration`).
- Replacement. None: no key or argument is removed.

### Leftover settings copies: named at session start, retired by configure

- **The change.** A leftover settings copy is an old copy of a settings file that sits beside the one the project's storage setting reads first: a core, pattern, guardian or hero layer file, a review or test-pilot legacy profile, or a review decisions file. Only a project with a recorded storage mode has any, and a file that is the only copy is never one.
- **What a project with leftovers sees.** The session-start context gains a short "Leftover settings copies" notice that names each copy (up to ten, then a count of the rest) and says how to retire them; an old test-pilot profile a storage move left in place is marked as the one test-pilot still reads until it is retired, and the notice then adds: "A kept test-pilot profile leaves this list once test-pilot saves a block beside it, so retire it before the next test-pilot run." `/superheroes:configure` shows the same wording under a `## Leftover settings copies` heading in its one-screen view, and its route sends the project to the fix path with the reason "old settings copies sit where the storage setting does not keep them". A project with none sees the same session start, view and route as before.
- **Retiring them.** The fix path's "Retire leftover settings copies" step lists the copies and moves them only after the owner says yes in that turn. It moves them into a dated folder, `leftover-backups/<UTC stamp>/`, under the out-of-repo project store, with a `retired.json` manifest written before any move. Nothing is deleted. To undo it, run `python3 -B <plugin root>/lib/leftover_settings.py restore --cwd . --backup <folder>`, which never overwrites a present path. The step is refused in a cloud session and runs on the owner's machine.
- Replacement. None: no key or argument is removed; configure_view's collect gains a key.

### Head coverage: a builder's code-conflict fix is judged by the vet

- **What a reader sees differently.** A builder's merge of the base into the PR that hand-fixed a code conflict answers `judgement` with why token `conflict-fix`; it answered `needs-review` with `behaviour-change`. Each hunk carries the keys `file`, `header`, `merge`, `parents`, `mergeBase`, `kind` (`conflict-fix`) and `text`: git's own automatic merge of the file, conflict blocks and their markers included, as `-` lines against the builder's merge as `+` lines. A code conflict fix now keeps the owner's merge word when the vet clears it (`head_coverage.py outcome --judged-clear`) and the carry check, `check` run from the sheet's commit, covers it: it answers `proven`, or a judgement the vet clears with `outcome --carry-judged-clear`. The check lists every line of the merge that git's automatic merge did not make, and may list a line git's real merge made, never fewer than the builder typed. The builder for the author test is `--builder-author` when given, else the author email of the commit the record certifies; the vet passes the same value on both checks.
- **What stays `needs-review`.** A non-merge commit; a merge whose second parent is not on the base; a merge whose first parent is neither the certified commit nor another such merge; a commit by anyone but the builder; a rename or copy; a mode change; a `merge` or `conflict-marker-size` attribute on the file; a NUL byte; more than one merge base; a hand edit in a file git merged without a conflict (a file neither parent changed included); a conflict block left with its markers; any git read that fails. A clean merge stays `proven`, and a head identical to a tested union probe stays `proven` (`proven-union`).
- **The sheet line.** The sheet input's `carriedForward` takes an optional `conflictFix`, a non-empty string, the vet's one-line reason. A sheet built with it shows one line on the page and in the chat prose: "A code conflict was fixed when the base was brought in, and it was judged immaterial: <conflictFix>". A carry without it still shows no note.
- **What the builder does on a conflict.** The builder makes the merge commit, pushes it and hands back; the vet judges the conflict fix first, and a scoped returning review of the merge runs only when the vet calls the fix material or the check answers `needs-review` for another reason. The note "Merge train: a conflicting PR goes back to its builder" states the same rule.
- Replacement. None: no key, token, argument or result shape changes on any other answer.

### Cloud check: the start hook's plugin copy is read back

- **What a reader sees differently.** The cloud session's start hook now records, in a cloud session only, each plugin file it opens at start and the plugin folder that file came from, and writes one `SUPERHEROES_START_COPY` export to the session's environment file, bound to the session's id. The check's `report` carries it as the optional field `startParts`: for each part the hook opened, a list of the copies it came from, each `{version, commit, sha256}`, or `null` when the session left no usable record. `startParts` is not in `REPORT_FIELDS`, so an older report stays readable.
- **The new part.** `judge` adds the result key `startPartsMatch` (`true`, `false` or `null`), right after `calibrationMatches`, and the failed-check marker records the part `start`. The check fails on `start` when any part the hook opened that this machine's start read set lists has other bytes than this machine's copy of it, the hook's own part is missing from the record, the record is `null` or malformed, or this machine's own start parts cannot be read. A copy of an older plugin version with identical bytes passes: the comparison is of bytes, not versions.
- **The three new sentences.** When the bytes differ: "The cloud session's start hook ran start code that differs from mine: `lib/core_md.py` from plugin 0.50.0 at commit 0123456789ab, and mine is 0.51.0." (one item for each differing part and copy). To fix it, paste the new setup text into the environment. When the record is missing or malformed: "The cloud session did not report which plugin copy its start hook ran, so I could not check its start code." with the same fix. When this machine's parts cannot be read: "I could not read my own plugin's start code, so I could not compare the cloud's start hook with it." To fix it, tell me so I can look at this machine's plugin copy. A passing check adds the bullet "Its start hook ran the same start code as mine."
- **The older-report paragraph.** A report from an older session with no `startParts` key is judged as before, with `startPartsMatch` `null`, and the message (pass or fail) adds the paragraph "The start parts were not read back: the cloud session's plugin is older than the one that reports them, so its start code was not checked."
- **What is not judged.** The SessionStart registration in `hooks/hooks.json` is read by the host, not by the hook, so it is not read back; an older registration that launches an older hook still fails the check, because that hook leaves no record.
- Replacement. None: no key, token, argument or result shape is renamed or removed.

### Review loop: a seat that answers none of its items is recorded as silent

- **The rule.** An answer that names none of the ids its order gave is silent. The round's `silentSeats` gains a row: `{"phase", "grain": "answer", "items": <count>}`, or, for verifier verdicts assembled from each cluster's own seat, `{"phase": "verifiers", "grain": "seat", "items": <count>, "seats": [...]}`. One decision is recorded (`verifiers-silent`, `second-test-silent` or `break-it-correction-silent`), and the degradations gain "silent-seat (round <n>): <who> answered none of its <n> item(s); they are recorded as unanswered (unverified or no new test) and nothing was re-asked" (for a second-test or test-correction seat the line ends "after the seat was asked once more" instead; see "Second test: a silent seat is asked once more"). A seat that never ran is not judged silent; it stays in `unverifiedClusters`.
- **The verifier assembly.** The assembled verifier artifact gains `verifierSilentClusters` (seat names) and `verifierSilentItems`, and the disclosures gain `silentClusters`; a submitted artifact's own copies of the two keys are dropped before the fold.
- **The second-test order.** Its delivery text now asks the seat to return every finding it was given exactly once, with its staged id, and never an empty findings list.
- **What did not change.** An unanswered verifier item stays unverified, a held finding goes to the second pass with its first test, and a verifier is not asked again. A second-test or test-correction seat is asked once more before its items fold (see "Second test: a silent seat is asked once more").
- Replacement. None: every key, kind and line is additive.

### Build-ready check: native blocker edges

- **What a reader sees differently.** With `--issue` and `--repo`, `check-build-ready` reads the issue's native `blocked_by` edges in full. An open blocker refuses with `blocker-open` and names each one: `owner/name#n`, its title and its URL. A read that fails or comes back malformed refuses with `blockers-unreadable`, and so does `--issue` or `--repo` given alone or malformed; none of these is read as "no blockers". When the body check itself refuses, its own reason stays the reported one. Every result gains a `blockers` object with the keys `checked`, `open` and `detail`. A body-only call, with neither `--issue` nor `--repo`, reports `checked: false` and keeps its old verdict.
- **The new verb.** `issue_contract.py check-blockers --issue <n> --repo <owner/name>` reads the edges alone. Its result carries `ok`, `reason`, `blockers` and `advisory`. It always exits 0, so a caller reads the JSON result, never the exit status.
- **The doctrine.** Routing (marking an issue build-ready, sizing it, recommending it) and the launch's base-state check read the issue's native edges and name any open blocker. A sub-issue and each layer of a stack is read on its own issue. The body's prose about edges is never the source.
- Replacement. None: no key, token, argument or result shape is renamed or removed.

### Recovery: inherited bite-proofs are re-run on the new head

- **The change.** A build whose worktree starts at a head another lane produced (a resumption after a death, an adoption, or a stack layer built on a sibling's head) re-runs every bite-proof record the branch carries on its own head before new work, posts the tally (reproduced / could-not-bite / stale receipt) in the build record, and fixes in-lane whatever no longer bites. `rubric/launch-doctrine.md` § Recovery and the workhorse charter's intake carry the item in the same words.
- **Where the tally goes.** The build record carries the inherited bite-proof tally directly after the bite-proof records, one entry per inherited record with its outcome and, for each that no longer bites, the in-lane fix; a build that inherited no record writes `Inherited bite-proofs: none`.
- Replacement. None: no key, token, argument or result shape changes.

### Field gotchas: five doctrine lines move into the plugin

- **A lapsed sign-in can read alive.** A session probe reads the body, not only the status: a 200 whose session body is empty or `null` is `no-session`, and a pilot relaunch, a lane adopted in a fresh session, or a mid-run browser-tool fallback is a lapse event. Home: `reference/pilot-contract.md` § Mid-wave lapse.
- **Name the worktree in every git call.** Every mutating git call in a worktree build names the worktree with `git -C`, and a `cd` holds only within its own call. Home: `skills/workhorse/reference/dispatch-mechanics.md` § Name the worktree in every git call.
- **A native panel seat reviews whatever tree your working folder holds.** Every native panel order names the branch-head worktree's path, and the orchestrator checks that path's head and one seat's anchor before trusting the rest; for audit and verifier seats the same head check runs on the verification root their order already names. Home: `skills/review-code/reference/auto-fix-loop.md` (Settled dispatch contract).
- **An app exit or restart kills every watcher silently.** The wait is written into the session ledger before a watcher is armed, and every resume re-checks the waits directly. Homes: `skills/showrunner/reference/wave-watch.md` § The boundary the owner accepted and `skills/showrunner-resume/SKILL.md` Step 6.
- **A worktree's directory name is not evidence.** A wrong tree is reported only on the git checks, never on the name. Home: `rubric/launch-doctrine.md` § Check for a sibling build at a clean-base intake.
- Replacement. None: the lines are additive.

### Cloud builds: the build worktree sits under the working directory, and the session never enters it

- **The change.** The workhorse charter (§2) and `skills/workhorse/reference/cloud.md` § Workspace say a cloud build makes its build worktree under the session's working directory (`<root>/.claude/worktrees/<name>`), never switches the session's directory into it, and names the worktree by absolute path in every command, the review included (`git -C`, `--repo-root`, `--cwd`). The charter no longer tells a builder to switch to the worktree it creates.
- **Why.** Moving a headless session into a worktree outside its working directory waits on an approval prompt nobody can answer, so a cloud lane stalled until a message woke it.
- Replacement. None: no CLI, flag or result key changes.

### Bash timeout hook: auto mode refuses instead of rewriting, and a setting switches it off

- **The change.** The Bash timeout hook has three outcomes. It is off when `BASH_DEFAULT_TIMEOUT_MS` parses to at least 600000. Otherwise, in `auto` mode it refuses a Bash call that names no `timeout`, with a reason naming `timeout: 600000`, so the call is not held for an owner approval prompt and the model re-issues it once. In every other mode it rewrites the call to add `timeout: 600000`, as before. A call that names its own `timeout` is never touched. The hook is still fail-open: a fault in it lets the call through.
- **The off switch.** An owner who wants the hook off sets `"env": {"BASH_DEFAULT_TIMEOUT_MS": "600000"}` in their Claude Code settings. The host then defaults every Bash call to 600 s itself, so the hook has nothing to add.
- **The rule.** `PLAIN_COMMAND_RULE` and the four shell-running agents (`implementer`, `check-runner`, `pilot`, `vet-drafter`) now ask for an explicit `timeout` on every Bash call, so the hook seldom has anything to refuse or rewrite. A check-runner may take the hook's named re-issue once (the same command with `timeout: 600000`); a second refusal, or any other refusal, stays a stop for it.
- **The firing record.** Each line the hook writes to its firing record gains a `branch` field, `rewrite` or `refuse`.
- Replacement. None: a caller that names a `timeout` on every Bash call sees no change, and one that does not is refused once in auto mode, or rewritten in any other mode, as the first bullet above says.

### Head coverage: a stack layer whose layer below was rewritten

- **The check.** `head_coverage.py check` (and `head_coverage.check(..., base_at_review=[...])`) takes the heads the layer below had before it was rewritten. With one given, the check reads the certified commit's own change against it, in place of the base, and answers `proven` when that change equals the layer's own change at the head. The result keeps its ten keys; a proof by a second base adds the why line `base-at-review`.
- **The rule.** A well-formed value never makes the answer worse than the check without it. A second base is tried only when git shows its tree equals the base's tree and finds a merge base of it and the certified commit; a full-sha value git cannot read, whose tree differs, or that shares no merge base is ignored, and the answer is the check's own without it, with a `base-at-review-ignored` why line (the first 8 characters of the value and the reason: `unreadable`, `other-tree` or `no-merge-base`). A value that is not a full sha reads `needs-review` with `input-invalid`. With no value given the check reads exactly as before.
- **What an advisor does differently.** A layer whose layer below was straightened, rebased or rebuilt read `needs-review` for every file both layers edit. The advisor now passes `--base-at-review` for each earlier head of the layer below, so a rewrite that kept the tree reads `proven` and the sheet is republished carried. A head that no longer fits is ignored, so passing the layer below's earlier heads never costs anything.
- Replacement. None: the flag is additive.

### Cloud setup stamp: only what a session reads before the pin swap

- **The change.** The setup stamp entry `setup-plugin-inventory` keeps its key. It now counts the `SessionStart` value of `hooks/hooks.json` plus each file in `START_HOOK_READS`, and nothing else. It no longer counts each skill's frontmatter, each agent file, the rest of the hooks file or the hook modules. A cloud session reads those after the pin hook switches the plugin, so they come from the pinned release, and a change to them needs only the pin commit. Only the plugin's `SessionStart` registrations and the plugin's start hook with the files it reads come from the copy the setup text installed.
- **The read set.** `lib/cloud_setup_text.py` `START_HOOK_READS` lists the files the plugin's SessionStart hook reads: the hook's own file, its lib imports and `rubric/covenant.md`. The census test module `test_start_hook_read_set` keeps the list true in both directions: a file the hook reads that the list lacks fails it, and so does a listed file the hook does not read.
- **The result keys.** `adopt_version.py plan --project` `cloudStart` entries change their meaning, not their shape. `startLoaded` names the changed paths among `hooks/hooks.json#SessionStart` and the read-set files, under the current definition for every release in range. `setupSteps` compares each release's stamp with the project's pin hook read as valid for that release, and an older release's inventory re-read under the current definition. The new key `stampDefinitionChanged` is true when the two releases' stamp definitions differ and null when either cannot be computed; `setupSteps` is true whenever it is true. `cloudStartChanged` sums the entries as before.
- **`cloud_setup_text` additions and removals.** `START_HOOK_READS`, `start_read_parts(root)` and `STAMP_DEFINITION = 2` are added (a release without the constant used definition 1). `_hook_modules` is removed, and the module's internal helpers for the old inventory are removed.
- **What changed for a project with the pin hook.** It pastes new setup text once when it adopts 0.52.0. The stored stamp is computed the old way and the setup record names the last checked release, not the installed one, so the stamp cannot be recomputed. Its cloud check reports the setup text out of date once, and `adopt_version.py plan --project` says so through `stampDefinitionChanged`. After that paste, a release asks for a paste only when it changes the setup text's own steps, the plugin's SessionStart registrations or a file the start hook reads, or when an out-of-repo calibration or the setup commands change.
- **What did not change.** A project without the hook is unaffected: it pastes new setup text for every release, as before.
- Replacement. None for callers that read only `cloudStartChanged`.

### Stale seat pins are named

- `configure view` gains a block, *Seat pins for seats no roster has*, after the rejected seat pins; pins for live seats read as before.
- The review-crew doctor (`lib/repo_doctor.py`) result gains `staleSeatPins` (a list of seat keys) and a `review-crew calibration note:` part in `message`. A stale pin is never `drift`; it joins `signal_hash`, so dismissing the note works as before and a changed set of stale pins shows once more. With no stale pin, `signal_hash` is unchanged.
- `adopt_version.py plan` gains `retiredSeats` (each `{seat, version, since}` an installed release in the span dropped, read by each release's own code; `null` when a release's seats cannot be read), `pinsProject` (the project whose pins were checked: `--project`, else the current directory) and `retiredSeatPins` (the pinned seats among them; `null` when unreadable). adopt-version's brief names each one.
- The grounding seat's earlier note said a saved `grounding-seat` pin "is reported as a pin for an unknown seat": that report was only the seat map's `pin` degradation in a review receipt. These three surfaces now name it too.
- Replacement. None: every key and block is additive.

### Guardian: a declined or triaged-out finding advances to filed when an issue is filed for it

- **The change.** A ledger record whose disposition is `declined` or `triaged-out` may advance to `filed`, and only when that move carries a non-empty `issue` (a missing, `null`, empty or whitespace-only issue is refused and the record stays as it was). From `filed` the record follows the existing `filed` → `verified-fixed` / `reopened` edges. Every other move off `triaged-out`, `declined`, `accepted` or `verified-fixed` is still refused. A triage decision `filed` on a surfaced finding whose record is `declined` or `triaged-out` takes the edge; the refusal text for any other decision on a `declined` or `triaged-out` record changes to "<state> is terminal except an advance to filed when an issue is filed for it — …" and still contains `is terminal`. The text for `accepted` is unchanged.
- **The recovery input.** A `declined` or `triaged-out` record that no longer surfaces, so no disposition can name it, is recovered with `guardian_sweep.py commit-ledger --recoveries <file>`, or `commit_ledger(..., recoveries=[...])`. The file is a JSON list of objects with exactly the keys `id` and `issue`, both non-blank strings; no id may repeat, and no id may also be a surfaced finding of the bundle. A malformed input returns `{"ok": false, "reason": "invalid-recoveries", "errors": [...]}` before the lock, and the ledger is untouched. The result gains `recoveries` (each `{"id", "from", "to": "filed", "issue"}`) and `recoveriesSkipped` (each `{"id", "from", "to", "reason"}`, for an id with no record or a record that is not `declined` or `triaged-out`); both are `[]` when no recoveries are given.
- **The report card.** A recovered record is `filed`, so it is scored `for` its lens. A record that was `deferredByPolicy: true` while declined is written with `deferredByPolicy: false` and leaves the lens's `deferred` count, so its `adjudicatedIn` stamp now counts toward the lens's sweep count. `adjudicatedIn` itself stays as first written.
- **The ledger file.** The preamble written atop a project's ledger file now says that a `declined` or `triaged-out` finding advances to `filed` when an issue is filed for it. A ledger file written before keeps its old preamble until the file is next created.
- Replacement. None: a caller that passes no `--recoveries` and makes no decision on a `declined` or `triaged-out` record sees only the two empty result keys.

### Review record: an out-of-scope ruling and the advisor's bound are recorded decisions

- **The kinds.** `finding_outcomes.DECISION_KINDS` is now `("canon", "residual", "sheet-answer", "owner-ruling", "scope-ruling", "advisor-bound")`. The new tuple `finding_outcomes.LINKED_KINDS` is `("owner-ruling", "scope-ruling", "advisor-bound")`, the kinds whose `decidedBy.ref` is `{"url": <non-blank string>, "words": <non-blank string>}`. `finding_outcomes.decided_by_well_formed` takes that shape for all three, so the `rule` command of the round driver accepts the two new kinds with no other change. The `ownerRulings` list of an account still sets an `owner-ruling` citation only.
- **The receipt marker lines.** A vet receipt may carry, each on a line of its own and each with the words on the nearest non-blank line above: `<!-- superheroes:scope-ruling key=<findingKey> -->` (the key runs to the closing ` -->`) and `<!-- superheroes:advisor-bound rounds=<n> -->` (`n` is a whole number from 1, no leading zero). The constant `finding_outcomes.VET_RECEIPT_MARKER` is `<!-- superheroes:vet-receipt -->`, equal to `vet_slot.RECEIPT_MARKER`.
- **The decision sources.** `finding_outcomes.on_record` reads four more keys of its `sources` dict, for a scope ruling and an advisor's bound only: `reviewPr` (the pull request number, an integer), `reviewRounds` (the review's round count, an integer), `findingKey` (the finding's stored key) and `findingSeverity`. The record writer sets the first two from the account's `pr` and `rounds.count` and the last two from the finding it checks. The `ownerRulings` sources map keeps its name and now holds the comment of every linked kind, one read per distinct link.
- **The reading.** A scope ruling or an advisor's bound reads `ruling` in the written record exactly when all of these hold at write time, in this order: the finding is not a Critical (`a Critical finding is never settled by a scope ruling or the advisor's bound`); the link is a comment permalink in the pull request's own repository, in its `/issues/<n>#issuecomment-<id>` form or the `/pull/<n>#issuecomment-<id>` form, and the comment read is that comment on that issue (the owner ruling's reasons, unchanged); then either the comment is a standard chat-ruling record whose quoted block holds the words (for a bound, the words also state a number of rounds, `the bound's words state no number of rounds`), or its first line is the receipt marker, it is on the pull request under review (`the vet receipt is not on this pull request`), and it holds a marker line of the cited kind with the words, at least 12 visible characters, on the nearest non-blank line above (`the vet receipt records no scope ruling for this finding with these words`, or `the vet receipt records no advisor's bound with these words`); any other body is refused (`the ruling's comment is neither a chat-ruling record nor a vet receipt`). A bound also needs `rounds.count` to be an integer at least the stated number (`the review's round count is unknown`, or `the review ran <count> rounds, fewer than the bound's <n>`). When any leg fails, the finding is or becomes `left-for-owner` with the reason `the scope ruling it cites is not on record (<why>)` or `the advisor's bound it cites is not on record (<why>)`, and it withholds as any leftover does. A finding that names its ruling only in its reason, with no `decidedBy`, keeps its outcome: a leftover stays a card, and a finding already `ruling` stays `ruling`. A finding already `ruling` whose citation fails is demoted with a `decisionRechecks` row, as for the other kinds. A kept repeat, and each finding merged into it, that would follow its earlier finding's ruling is checked with its own `findingKey` and `findingSeverity`: a Critical one, or one no receipt line names, keeps its own outcome.
- **The link form, for every linked kind.** `finding_outcomes.comment_permalink` now reads a pull request comment's `/pull/<n>#issuecomment-<id>` link as well as the `/issues/<n>#issuecomment-<id>` form, for an owner ruling too: both name the same comment, and the leg that the comment read is that comment on that issue number is unchanged. An owner ruling recorded on a pull request, cited by the link GitHub shows for it, was refused `the ruling's link is not a comment permalink` and now resolves.
- **What a consumer does differently.** A caller that writes no `decidedBy` of the new kinds sees no change beyond the link form above. A caller that can now settle an Important finding by an out-of-scope ruling or the advisor's bound cites the comment that records it, instead of naming it in the reason.
- Replacement. None: nothing is removed.

### Codex: GPT-6.2 Sol default, GPT-6.2 Astra top rung, Codex CLI 0.166.0

- **The default.** Every codex seat that ran `gpt-6.1-sol` (GPT-6.1 Sol) runs `gpt-6.2-sol` (GPT-6.2 Sol) at the same effort: every role's codex cell, the two codex ladder rungs below Astra, and every Claude tier's codex peer. The refusal of a retired `gpt-5.6-terra` pin names `gpt-6.2-sol` as the replacement.
- **The pins.** A `gpt-6.1-sol` pin keeps working: `gpt-6.1-sol` is pin-only, like `gpt-6-sol` and `gpt-5.6-sol`, and runs at the pinned role's own effort. `gpt-6-astra` (GPT-6 Astra) is pin-only too, for `reviewer-deep` only, at effort `high`.
- **The top rung.** `gpt-6.2-astra` (GPT-6.2 Astra) is the codex ladder's top rung for every role, in place of `gpt-6-astra`, so every codex escalation from `gpt-6.2-sol` at `xhigh` runs GPT-6.2 Astra at `high`. Escalations cost less: they run at GPT-6.2 Astra's price, $8 / $40 per 1M input / output tokens, below GPT-6 Astra's $10 / $50. A project that wants its deep reviewer to keep GPT-6 Astra pins `gpt-6-astra` on `reviewer-deep` under `enginePreferences.codexModels`. `gpt-6.2-astra` can also be pinned on `reviewer-deep` only.
- **The Codex CLI floor.** `gpt-6.2-sol` and `gpt-6.2-astra` need Codex CLI 0.166.0 or later under a ChatGPT account; 0.165.0 refuses both (`model is not supported when using Codex with a ChatGPT account`). The preflight and the composition-liveness check refuse an older CLI with `codex-cli-too-old`, naming the installed version and 0.166.0.
- **Cloud environments.** A cloud environment installs the newest Codex CLI when its image is built, so an image built before Codex CLI 0.166.0 was published carries an older CLI and fails the preflight with `codex-cli-too-old` in the same way. To tell, read the version the refusal names, or run `codex --version` in a session there. To fix it, rebuild the environment's image so it installs the current CLI.
- Replacement. A `gpt-6.1-sol` pin under `enginePreferences.codexModels` keeps that role (`reviewer`, `reviewer-deep` or `implementer`) on GPT-6.1 Sol. The verifier, synthesis, brief-check and doc-reviser seats take no such pin and run `gpt-6.2-sol`, and the Codex CLI floor of 0.166.0 applies whatever is pinned.

### Review dispatch core: the core.md the storage mode selects

- **The change.** `calibration_resolve.py resolve` keeps every key. Its `dispatch_core` value now names the core.md the storage mode selects whenever both the in-repo and the global core.md are regular files, whichever calibration branch won; before, an in-repo core.md beside an in-repo review-crew layer, or a leftover in-repo legacy profile, won even on a project in global storage. In every other case the value is unchanged, and a failure to read the mode leaves it unchanged.
- **Who reads it.** Review setup's `$CORE`, the round driver's unpinned calibration paths, and `calibration_read.stamp`, which records the stamped core's path and hash, now name the mode-selected core in that case. The session pin and the verify read already took it, so the files a review seat is shown and the settings the review reads now agree.
- **What did not change.** `core_path`, `legacy_path` and `layout` are unchanged. `layer_path`, `dispatch_layer` and `location` change in this same release by [Calibration: the layer and core.md the storage mode picks](#calibration-the-layer-and-coremd-the-storage-mode-picks), so a stale in-repo review-crew layer no longer wins over a global layer the storage mode picks. A dangling symlink at either core.md path does not count as a core.md. Nothing is written: the mode is read without recording it.
- Replacement. None: the key and its shape are unchanged.

### Calibration: the layer and core.md the storage mode picks

- **The change.** `calibration_resolve.py resolve` keeps every key. When both an in-repo and a global review-crew layer exist, `layer_path`, `dispatch_layer` and `location` name the one the storage mode picks (the registry's mode; with no registry, the mode inferred as today), the same file `core_md.layer_path` gives configure to write. `dispatch_core` names the core.md present on disk that the mode selects (the only one, when only one is present), whichever layer or legacy profile also exists, and only when it is a regular file; a selected core.md that is a directory or a dangling link is never picked in its peer's place by that rule, but when the review-crew layer sits only beside the peer, `dispatch_core` still falls back to the core.md beside that layer, as before this release (the session pin records the selected core.md unreadable, so the security seat stays on). `core_md.layer_path` picks by mode when both copies of the review-crew layer exist (`core_md.MODE_PICKED_LAYERS`); every other hero's layer stays beside core.md, as before.
- **Who reads it.** Review setup's `$LAYER` and `$CORE`, the calibration-read stamp, the round driver's unpinned paths, configure's view and its set-up route, and the model-tier gate: `candidate_profile_paths` lists the picked layer first, after any present candidate that is not a regular file and that the old order ranked ahead of it, so the gate still refuses that candidate as unreadable. The session pin reads the core.md the storage mode selects, as before, and records it unreadable when it is not a regular file.
- **Cloud setup.** `cloud_setup_text.py` composes a global project's setup only with a valid registry when the store holds a hero layer: it records a mode inferred from agreeing evidence first, and refuses `storage-mode-unrecorded` when the mode cannot be recorded or is only provisional. A store with no hero layer is placed as before.
- **What a project with old in-repo files sees.** A project in global storage that kept an old in-repo `.claude/superheroes/review-crew.md`, `.claude/superheroes/core.md` or `.claude/review-profile.md` now reviews on the global settings, and a configure change to the layer reaches the next review. The old in-repo files are not removed; delete them when they are no longer wanted.
- Replacement. None: the keys and their shapes are unchanged, and the refusal is additive.

### Review loop: a transit-redacted break-it test is never restored

- **The change.** The audit fold, the correction fold, intake and the final kept check read a transit redaction placeholder in a break-it test's text, as well as the stamp, and record the test not run, `transit-redacted`. A mismatched target whose test is damaged takes no restore-only step: the round records `breakItTransitRedacted` and the driver decides `break-it-restore-transit-redacted`, and the kept check answers `unresolved` with reason `transit-redacted` without running it. Replacement. None: no argument or result key a caller passes changes.

### Second test: a silent seat is asked once more

- **The change.** When a second-test seat answers none of the items its order gave, the review driver no longer folds that answer at once. Once per round for each logical phase (`second-test`, and `second-test-correction` for a test-correction order), it sends the same order again with one added line naming the ids not answered. A second silence folds exactly as an empty answer did before, so every review still reaches its end. The verifiers are not asked again.
- **What a reader sees differently.** The re-sent order's payload gains `askedAgain`, the list of ids the earlier answer left out. The decisions gain two kinds, `second-test-asked-again` and `break-it-correction-asked-again`. The round record gains `askedAgain`, the list of logical phases whose one re-ask is spent; it is carried in `state.json`, so a resumed session never asks again. A `silentSeats` row recorded after the re-ask carries `askedAgain: true`, and its decision and its `silent-seat` degradation line end "after the seat was asked once more" instead of "and nothing was re-asked".
- Replacement. None: the change is additive, and no key, token, argument or result shape is renamed or removed.

## 0.51.0

### Before you upgrade

Check these in a consuming project when it adopts 0.51.0. Each step names the note it comes from.

- **After switching.** **Nothing is owed by a caller that never ordered the extra audit round: the `extra-audit` verb refuses `extra-audit-retired`, the reservation comment on the PR is no longer posted, and the vet's cap choices are two, `leftover` and `rethink`.** A caller that did order the round orders nothing now, since the bounded pass runs on its own. See [Review loop: the extra audit round is retired](#review-loop-the-extra-audit-round-is-retired).
- **After switching.** **Nothing is owed by a caller that does not read the new keys: a cap round that queued a fix batch and applied work (reported fixes, fix commits, a changed PR-body fix or a head diff that changed in the cap round) has its fixes audited automatically in the review loop's bounded pass, the certification shape is new (`bounded-pass`, with `-degraded` and `-constraint-violated`), the new decision kinds are `bounded-pass-begun`, `bounded-pass-settled` and the handed-back kind `bounded-pass-open`, and the review record gains `rounds.boundedPass`.** The advisor no longer orders the extra audit round for a new session at such a cap. A stall that persists after its recovery begins the same pass, and the pass makes one bounded fix; a reader of `terminal == "converged"` reads the certification's `boundedPass.leftForOwner` and the record's findings too, since a bounded-pass converge can hold `left-for-owner` findings. See [Review loop: the bounded pass audits the cap round's fixes and makes one bounded fix](#review-loop-the-bounded-pass-audits-the-cap-rounds-fixes-and-makes-one-bounded-fix).
- **After switching.** **Nothing is owed by a caller that does not read the minutes figures: a review whose reviewer was retried after a silence now counts in the measures row's minutes figures.** `reviewerCostPerPr.minutes` and `seats.<s>.minutes` now include a session whose only shortfall is partial runs; `prsLeftOut.minutes` no longer counts such a PR (its `partial` counts only left-out PRs whose partial session sits beside a run without a figure, or a malformed cost). The tokens figures, `prsLeftOut.tokens` and the `cost-partial` reason read as before. See [Review measures: a review whose reviewer was retried after a silence counts in the minutes figures](#review-measures-a-review-whose-reviewer-was-retried-after-a-silence-counts-in-the-minutes-figures).
- **After switching.** **An advisor vet now reads every fixed finding whose review-record reason says "listed for the vet" and records one call on its extra change in the receipt's new `**Scope notes.**` field: accepted as craft, held, or put to the owner.** A vet of a record with no such reason writes no field and nothing else changes. See [Vet: every scope note on a fixed finding gets one call](#vet-every-scope-note-on-a-fixed-finding-gets-one-call).
- **After switching.** **Nothing is owed by a caller that does not read the new keys: a fix-audit entry gains `reasonKind` (values `wrong`, `unanswered`, `scope-only`, `reopened-merged`) and `scopeNote`, the fold outcome gains the list `scopeHeld`, a round gains `auditScopeHeld`, the new decision kind is `audit-scope-held`, and a fixed disposition receipt gains `scopeNote`.** A scope-only hold (a fix the audit ruled right whose only fault is a change its finding does not name) now reads fixed, so expect fewer fix rounds and fewer `fix-keeps-failing` handbacks. An audit that never answered no longer ends the session, but it still leaves the finding open. See [Review loop: only a wrong fix counts toward the two-strike audit stop](#review-loop-only-a-wrong-fix-counts-toward-the-two-strike-audit-stop).
- **After switching.** **`pr_sheet.py build` refuses a pr or stack sheet input with no `headNow`, and a review record's `finalCommit.source` has a third value.** Rebuild an open PR's sheet that was built without `headNow` with it before you republish it. A caller that read `laneBasis.headMoved` or the two removed `whatIsMissing` lines runs the head-coverage check instead. See [Head coverage: one check decides whether a review covers the PR's head](#head-coverage-one-check-decides-whether-a-review-covers-the-prs-head).
- **After switching.** **A review record no longer reads CI, and a Minor or Nit finding outside every declared risk area is listed for the merge verdict instead of waiting for the owner.** A caller that read `whatIsMissing` for CI, or `checked[0]` as the CI entry, reads the record's `ci` field instead; a caller that counted `leftForOwner` as every left-for-owner finding reads `listedForMerge` beside it. See [Review record: a certified review lists Minor and Nit findings outside risk areas, and reads no CI](#review-record-a-certified-review-lists-minor-and-nit-findings-outside-risk-areas-and-reads-no-ci).
- **After switching.** **Nothing is owed.** The gardening pass's `ownerCardsPerMergedPr` counts only findings that reach the owner as cards (a listed Minor or Nit is no longer counted; a no-outcome Minor or Nit card now is), a no-outcome Minor or Nit card that repeats another card is held like a left-for-owner repeat, and a listed finding no longer spoils a clean loop. Expect a lower owner-card figure for windows on this release. See [Owner cards: the gardening count and repeat suppression read the waiting set](#owner-cards-the-gardening-count-and-repeat-suppression-read-the-waiting-set).
- **After switching.** **A review orchestrator must dispatch the synthesis seat with `dispatch-review --nothing-to-group` whenever the synthesis payload carries `nothingToGroup`; without the flag, a seat's empty grouping on that order still forfeits vacuous.** The flag is new, the payload key `nothingToGroup`, the `run-opened` journal key `nothingToGroup` and the execution record's `nothingToGroup` are new, and `record-result` gains the refusal token `evidence-nothing-to-group-mismatch`. A caller that matches the refusal `missing-seat-refuse-fold:<seat>:unauthenticated-vendor:...` for a landing with no runner evidence now sees `missing-seat-refuse-fold:<seat>:no-runner-evidence:recorded=<vendor>`. See [Synthesis: an empty grouping is a valid answer when there was nothing to group](#synthesis-an-empty-grouping-is-a-valid-answer-when-there-was-nothing-to-group).
- **After switching.** **Nothing is owed for a review that starts on this release: it keeps the calibration it read at its start, so `review_learning.py apply` and any other calibration change can run while it is in flight. A review session opened by an earlier release has no capture and reads calibration live until it ends, so a change applied while one runs reaches it mid-run.** See [Review sessions keep the calibration they started with](#review-sessions-keep-the-calibration-they-started-with).
- **After switching.** **`review_record.py write` (and the session writer, which passes its result through) now refuses `review-record-unreadable-after-write` when the record it just posted does not read back, and a review record's text now posts with visible stand-ins in place of control characters (ESC becomes U+241B; C1 codes become `[U+00XX]`).** A caller that matches `write` refusals adds the token `review-record-unreadable-after-write`. A reader that compares posted record text with its source sees stand-ins where control characters were. See [Review record: control characters post as visible stand-ins, and a write that does not read back refuses](#review-record-control-characters-post-as-visible-stand-ins-and-a-write-that-does-not-read-back-refuses).
- **After switching.** **Nothing is owed by a caller that does not read the new keys and tokens: a fix-audit target gains `mergedMembers`, an auditor result may carry `members`, an audit entry gains `members` and `membersIgnored`, a fixed disposition gains `memberResults`, a round gains `membersReopened`, and the new decision kind is `merged-member-reopened`.** A merged finding no longer reads `fixed` without its own fix-audit ruling, so expect more fix rounds and more owner cards. See [Review record: a merged finding reads fixed only on its own fix-audit ruling](#review-record-a-merged-finding-reads-fixed-only-on-its-own-fix-audit-ruling).
- **After switching.** **The review-loop measures row gains four measures counted by plugin release, and its schema is now `review-loop-measures/2`.** At the gardening pass, add two keys to the `review_measures.py row` input: `releases`, one `{"version", "since"}` item per release the project ran (`since` is the day, or UTC time, it adopted that release), and `mergedPrs`, the window PRs that merged. Without them the new measures read unmeasured with their reason, never zero. The measures are `ownerCardsPerMergedPr`, `sessionsPerPrByRelease`, `firstSessionCertification` and `silentReviewerVoids`, each `{"byRelease": {<version>: <figure or unmeasured>}, "unplaced": <count>}`; a release's `silentReviewerVoids` figure is `{"voided", "unresolved", "sessions"}`, where `unresolved` counts sessions whose silence end names no reviewer row beside a row that did not run, and a release before 0.48.0 reads unmeasured, since its records list no silence-watchdog ends. Rows already in the table keep their `/1` schema and still render. See [The gardening pass](skills/showrunner/reference/owner-decisions.md#the-gardening-pass).
- **After switching.** **The bounded pass is gone: every gardening pass is a full pass.** A sitting that ends before the pass is done leaves it owed, with what is unfinished listed in its record as pending items, and the "gardening pass owed" item stays on the collector until they are done. Prep a pass leaves owed is checked at the start of the next pass, and the gardening record gains two lines: the pending items, and whether the last record's owed prep was done. A project that moved to the bounded pass runs its next pass in full. See [The gardening pass](skills/showrunner/reference/owner-decisions.md#the-gardening-pass).
- **After switching.** **Nothing is owed.** An audit-stall line (the loop's `detail`, carried into a receipt's certification reason and a decision) counts distinct findings, by audit target id, where the earlier count took every alias a finding carries, and names each finding by its target id; an audit-round outcome gains `id`; and an attested receipt's roster reads a slot `superseded` only for a superseded row of that same slot (phase, round, attempt, seat, occurrence). See [Review loop: a stalled finding and a superseded slot are matched by their full identity](#review-loop-a-stalled-finding-and-a-superseded-slot-are-matched-by-their-full-identity).
- **After switching.** **Nothing is owed.** A review record may carry the new top-level key `unboundRuns`, naming each reviewer run in `sessionCost` that has a runner nonce and no single run folder in the extras' `runDirs` claiming it, with one of two case tokens, `not-in-extras` or `unmatched`, and the record summary gains an `Unbound runs:` line. No existing key, token or reading changed. See [Review record: a reviewer run with no bound run folder is named](#review-record-a-reviewer-run-with-no-bound-run-folder-is-named).
- **After switching.** **Nothing is owed by a caller that does not read the new keys and token: a review run's `attemptsCost` gains `tokensUnmeasured` on a partial run, a review record's `sessionCost` gains `runsPartial` (written only when one or more runs are partial) and its `complete` is now false when any run is partial, the measures row's `prsLeftOut.<k>` gains `partial`, and a seat's cost reads the new reason `cost-partial` when only partial sessions blank it.** A run whose attempts all measured reads exactly as before. A caller that matches `sessionCost` keys, `prsLeftOut` keys or seat cost reasons adds the new ones; a record with a partial run was a run without a figure before, so a session that read `complete: false` for it still does. See [Review record: a run the silence watchdog ended still counts the cost it measured](#review-record-a-run-the-silence-watchdog-ended-still-counts-the-cost-it-measured).
- **After switching.** **A project can now name its collector and inboxes in configure item 21 (`advisorIssues`).** Until it does, the advisor resolves the collector from memory as before and reads no inbox. See [Configure: the collector and the inboxes are named in calibration](#configure-the-collector-and-the-inboxes-are-named-in-calibration).
- **After switching.** **Nothing is owed by a caller that does not read the new key.** A hand-written review record now names a finding's raiser when one reviewer ran (and the finding is new); the measures row's `reviewerCostPerPr.prsLeftOut.<tokens|minutes>` gains `handWritten` `{"count", "why": "cost not measured (hand-written)"}`, and `count` no longer includes those PRs. See [Review record and measures: a hand-written account names its raiser, and its missing cost reads hand-written](#review-record-and-measures-a-hand-written-account-names-its-raiser-and-its-missing-cost-reads-hand-written).
- **After switching.** **Nothing is owed.** A Guardian sweep now shows a lizard function row whose span no single brace block could hold as unmeasured (reason `span-misread`, kind `span-misread`) instead of scoring it, and a source that cannot be read for that check as `source-unreadable`. See [Guardian: a misread lizard span reads unmeasured](#guardian-a-misread-lizard-span-reads-unmeasured).
- **After switching.** **`review_learning.py tally` now takes every review record of each PR (the records the measures row reads), credits a catch to its raiser seat when any record of the PR shows that seat ran, and counts a seat's `reviews` for a PR when it ran in any record of it.** It reads a PR's catches and date from its latest record, reads two records at the latest time and a damaged earlier record of a counted PR as `incomplete-evidence`, and leaves an out-of-range PR's records out together. A caller that still passes one latest record per PR gets the same result as before; no key or token changes. See [Seating tally: a seat's runs are read across every review record of a PR](#seating-tally-a-seats-runs-are-read-across-every-review-record-of-a-pr).
- **After switching.** **Nothing is owed by a caller: a certificate that read `audited-chain-degraded` (driver `seat-pin`) only because every panel seat was pinned to one vendor outside the makers' families now reads its normal shape (`audited-chain` or `full-panel-confirmed`), and a seat map whose seats are all outside the makers' families no longer carries a `critical-diversity` violation or relaxation degradation.** A pinned strong-tier seat below `reviewer-deep` still yields `seat-pin` and `-degraded` as before. See [Seat map: a single-vendor panel outside every maker's family is not degraded](#seat-map-a-single-vendor-panel-outside-every-makers-family-is-not-degraded).
- **After switching.** **Nothing is owed.** Configuration item 20, `duplicationSkip`, holds a list of repository-relative path globs (Python `fnmatch`, matched against the path from the repository root) for frozen or generated trees the guardian duplication lens skips. It is unset by default and nothing changes until a project sets it with `project_config.py set --item duplicationSkip`; `set` refuses `malformed-value` for a value that is not a list of non-empty, non-absolute strings, and `[]` stores an empty list. Once set, every sweep report names each skipped glob and the number of files it covered; a stored value that cannot be used skips nothing and the report says why. Every sweep report now carries a `## Skipped trees` section, which reads `_None._` until the item is set. See [Guardian: a project names the trees the duplication lens skips](#guardian-a-project-names-the-trees-the-duplication-lens-skips).
- **After switching.** **Nothing is owed.** A guardian triage entry's `ledger` object, and a dispositions ledger record, may now carry `deferredByPolicy: true` on an `accepted`, `declined` or `triaged-out` decision, for a real finding the project has decided under its own policy not to act on now; such a finding counts neither for nor against its lens's usefulness ratio, nor toward `minAdjudicated` or the lens's sweep count. Each report-card lens entry gains a `deferred` count, the ledger's report-card table gains a `deferred by policy` column, and the sweep report's lens line adds `, N deferred by policy` when N is above zero. A ledger written before reads unchanged. A reader that parses the ledger's report-card table reads the new column. See [Guardian: a finding deferred by policy is outside its lens's usefulness ratio](#guardian-a-finding-deferred-by-policy-is-outside-its-lenss-usefulness-ratio).
- **After switching.** **Nothing is owed.** A gardening record longer than GitHub's comment limit (65,536 characters) now lands on the collector as numbered parts, one comment each, posted in order: part 1 holds the batched words, the "what I decided for you" recap and every block the next pass reads by machine, the later parts hold the duty detail, and every part carries the record marker and `part N of M`. Every read of an earlier record reads all its parts, a record's date is its part 1's, and a part that cannot be found leaves the read incomplete, never empty. See [The gardening record](skills/showrunner/reference/owner-decisions.md#the-gardening-record).

### Review loop: the bounded pass audits the cap round's fixes and makes one bounded fix

- **The rule.** The bounded pass has two triggers. `round-cap`: the cap round queued a fix batch and applied work (reported fixes, fix commits, a changed PR-body fix or a head diff that changed in the cap round), so the session does not hand back at once; a cap round that applied none of the four hands back `round-cap`. `fix-keeps-failing`: a fix keeps failing its audit after its one self-recovery, below the cap, so the session begins the pass where it used to hand back `fix-keeps-failing`; a stall found in the cap round still hands back `round-cap` with no recovery and no pass. The pass has no advisor order. B1, the audit step, is round `cap + 1`: it dispatches only `dispatch-audits` over the cap round's unaudited fixes, and only a `round-cap` pass has one. B2 is the one fix step: it runs after B1 when B1 left open an undischarged audit, an in-PR new issue the severity rule holds open, or an owner ruling no fixer received, and at a stall it runs at once as round `r`'s fix leg. B2's fix folds, the verify gate runs, and B2's audits run in round `cap + 2` (or `r + 1` for a stall pass). A `round-cap` pass therefore has at most two audit rounds past the cap, and a `fix-keeps-failing` pass has one, below the cap. It never runs a panel, a scoped finder, a seams check, a verifier, a synthesis, a second fix, a separate restore step or a second-test reviewer. The pass has three ends. `converged` with the shape `bounded-pass`: discharged targets read fixed, and each target still open after B2's audit whose severity is not exactly `Minor` or `Nit` (or that an owner ruling names, or that is the stuck finding), and each in-PR new issue of any other severity that B2's final audit raised, settles `left-for-owner` with its evidence before the break-it kept check; `Minor` and `Nit` leftovers settle by the terminal rule. `handed-back` / `owner-choice-open`: a held owner choice. `handed-back` / `bounded-pass-open`: a fault of the pass itself (below). A cap round whose fixes were all audited and that ends with something open still hands back `round-cap` with no pass. A pass that cannot do its work hands back `bounded-pass-open`: in B1, no audit target, a fix surface the driver cannot derive, a lane that needs a panel, an unreadable audit outcome, a new-issue entry that is not a record, or a state holding both an ordered extra round and a bounded pass; in B2, an open audit id with no audit target, a new issue that carries no finding, a break-it test that cannot be restored in the fix step, a test mismatch in B2's own audit, or a stall pass whose round `r` already holds a fix record. A stall that persists after the recovery still hands back `fix-keeps-failing` when the pass cannot begin (the session holds a bounded pass or an extra audit round, or the pass's batch cannot be composed) or queues no fix.
- **The state.** The session state gains `boundedPass`: `{"trigger": "round-cap" | "fix-keeps-failing", "step": "audit" | "fix" | "final-audit" | "done", "rounds": [<int>, ...]}`, with `rounds` empty at the start of a stall pass and gaining B2's round when its audit round begins. It adds `stuck` (a stall pass: the stuck finding keys), `contextOnly` (`[{"findingKey", "title"}]`), `restores` (B1's break-it test restores waiting for B2's step), `fixed` and `leftForOwner` (finding keys). The decision kinds the pass writes are `bounded-pass-begun` (written when B1 begins and again when B2 begins) and `bounded-pass-settled`, and the existing `fix-batch-excluded` and `break-it-test-restored`; the handed-back kind is `bounded-pass-open`.
- **The fix batch and the payload.** The queue policy runs inside B2's batch: a `Minor` or `Nit` that joins only as a fix-group sibling is context only, so it leaves the batch, is listed in `boundedPass.contextOnly` and in the guidance file, and no audit targets it. A `Minor` or `Nit` stays a target when an owner ruling names it, when it is the stall's stuck finding, or when a B1 mismatch restore rides on it; any other severity, a missing or unknown one included, stays a target. When the policy leaves no target, no fix step runs: a `round-cap` pass converges through the one chokepoint with B1's discharges standing, and a stall pass is dropped and the stall's own ending stands. The stuck finding's batch row gains `auditFailures` (`[{"round", "ruling", "reasonKind", "reason"}]`, every failed audit of it, oldest first). The `apply-fixes` payload gains `restores` (`[{"findingKey", "path", "content", "sha256"}]`), B1's test mismatches carried in B2's one fix step; a mismatch found in B2's own audit hands back `bounded-pass-open`.
- **The certification.** The certification shape is `bounded-pass` (`bounded-pass-degraded`, `bounded-pass-constraint-violated`), and the certification gains `boundedPass`: `{"trigger", "rounds"}` after a B1-only convergence, and `{"trigger", "rounds", "fixed", "leftForOwner"}` once the pass ran its B2 step or found no target for it. A reader of `terminal == "converged"` now meets a converged session that can hold open `left-for-owner` findings, some of them Important; read `leftForOwner` and the record's findings, not the terminal alone.
- **The finding field.** A ledger row and a review-record finding gain `boundedPassEvidence`, on a `left-for-owner` finding the pass settled, in one of two shapes: `{"fixCommit": <string or null>, "audit": {"ruling", "reasonKind", "reason"}}` (the pass's one bounded fix and the last audit's answer, each audit field a string or null) or `{"fixCommit": null, "raisedByFinalAudit": true}`. The record writer drops it from a finding the owner later decides. The record's validator refuses any other value, or the field on a finding with another outcome, as `review-account-invalid` naming `findings[i].boundedPassEvidence`.
- **The record.** The review record's `rounds` gains `boundedPass`: `{"trigger", "rounds", "auditedRounds"}`, `trigger` one of `round-cap` and `fix-keeps-failing`, `rounds` a list of integers (empty only for a `fix-keeps-failing` pass that handed back before its audit round began, which the record then still reads), `auditedRounds` the listed rounds whose audits folded, in ascending order. Any other shape, or an empty `rounds` for a `round-cap` pass, is refused `review-account-invalid` naming `rounds.boundedPass`. The count rule: `rounds.count` leaves out only the listed rounds above the cap, so a stall pass's round, below the cap, counts. `stoppedAtCap` is true for a converged `round-cap` pass and for a `round-cap` pass's `bounded-pass-open`; it is false for a `fix-keeps-failing` pass, and for a `bounded-pass-open` whose state holds no readable pass. The summary line names an audit only for an audited round, and says a stall pass that handed back before its audit round "began after a fix kept failing, and handed back before its audit round began".
- **The sheet card.** A leftover card for a finding that carries `boundedPassEvidence` gains the section **What the loop tried** after **What happened**, read from the record alone. Its words are in `theme/sheet-words.json`: `loopTriedTitle`, `loopTriedAtSaid`, `loopTriedSaid`, `loopTriedAt`, `loopTried` and `loopRaised`. A card with no evidence reads as before.
- **The severity rule.** An auditor's new issue cited outside the lines the PR touched goes to the "Outside this PR" list and never holds the pass open. An in-PR new issue holds it open unless its `severity` is exactly `Minor` or `Nit`; a missing, non-string, unknown, `Important` or `Critical` severity holds it open.
- **The stall.** A stall that persists after the one self-recovery begins the bounded pass instead of handing back `fix-keeps-failing`. Expect fewer `fix-keeps-failing` handbacks; a session that used to end there can now end `converged` with the stuck finding settled `left-for-owner`.
- **The `extra-audit` verb.** The verb is retired in this release: see [Review loop: the extra audit round is retired](#review-loop-the-extra-audit-round-is-retired). A session an earlier release saved inside an ordered extra audit round is not handed back on load; it emits its audits and settles on the extra round's own settle.
- Replacement. None: the keys, kinds and shape are additive. A reader of the certification shape string adds `bounded-pass` and its two suffixed forms; a reader of the handed-back kinds adds `bounded-pass-open`; a reader of the record adds `rounds.boundedPass` with `auditedRounds`, the finding field `boundedPassEvidence` and the `stoppedAtCap` rule above.

### Review loop: the extra audit round is retired

- **The rule.** The advisor no longer orders an extra audit round. The bounded pass, which a cap round with unaudited fixes enters on its own, audits those fixes in round `cap + 1`. The `extra-audit` verb stays on the command line so an old order fails loudly: the command line applies the upgrade gate first, as for every command, and then the verb refuses `extra-audit-retired` at once, naming the bounded pass, before it takes the session lock or reads any state, receipt or order file. Its one write is the refusal's journal row, and only when the session folder exists. It posts no reservation comment on the PR, and it no longer copies the receipt to `round-receipt.superseded-1.json`.
- **What stays readable.** A session an earlier release saved inside an ordered extra round, whose state holds `extraAudit`, finishes that round on its own settle and ends `converged` or `handed-back` / `extra-audit-open`; its record carries `rounds.extraAudit`. A session that holds no `extraAudit` never writes it. `review-record-extra-audit-repeated`, the `extra-audit-open` and `extra-audit-ordered` decision kinds and the `extra-audit-round` cap-choice spelling in an old vet receipt are still read. The refusals `extra-audit-state-unreadable`, `extra-audit-order-invalid`, `extra-audit-not-at-cap`, `extra-audit-already-run`, `extra-audit-nothing-to-audit`, `extra-audit-head-unresolvable`, `extra-audit-head-moved`, `extra-audit-receipt-faulted`, `extra-audit-pr-history-unreadable`, `extra-audit-already-run-on-pr` and `extra-audit-reservation-failed` are gone, and so are the PR comments that began `<!-- superheroes:extra-audit-reserved -->`; an old one on a PR is ignored.
- **The vet.** The cap choices a vet records are two, `leftover` and `rethink`. An open Critical is never a leftover; it goes to a rethink. A new vet receipt writes no `extra-audit-round` choice.
- **The gardening measure.** The review-loop measures row keeps reading `extra-audit-round` cap-choice markers from receipts that carry them, and follows each to a later record showing `rounds.extraAudit`, as before. No new receipt writes that choice, so the measure has no new data. The bounded pass is not counted as an extra-audit-round choice, since it is no vet choice; a record's own `rounds.boundedPass` says when one ran. Nothing is owed by a caller of `review_measures.py row`.
- Replacement. The bounded pass. A caller that never ordered the round owes nothing. A caller that ordered it orders nothing now, since the bounded pass runs on its own; one that matched the refusal tokens above matches `extra-audit-retired` instead.

### Review measures: a review whose reviewer was retried after a silence counts in the minutes figures

- **The reading.** A session's tokens are read only when its `sessionCost` is complete, as before. Its minutes are read when its well-formed `sessionCost` has `runsWithoutFigure` of 0, so when it is complete or its only shortfall is partial runs. Why: a partial run's minutes are every attempt's wall time; only its tokens are short. The one reading governs the per-PR reviewer cost and the per-seat cost.
- **`prsLeftOut.minutes`.** Its `count` drops by the PRs whose only shortfall is partial runs, since their minutes now count. Its `why` text is unchanged and still true. Its `partial` counts only the left-out PRs whose partial session sits beside a run without a figure, or beside another session whose `sessionCost` is present but not well-formed (a partial `sessionCost` that is itself malformed is unreadable and never counts as partial; a PR left out of the minutes only by sessions with no `sessionCost` key counts under `handWritten`, not `partial`). `prsLeftOut.tokens` reads as before.
- **The seat figures.** `seats.<s>.minutes` reads a number for a seat that only partial-only sessions blanked, and no longer reads `cost-partial`; the reason is now in practice a tokens reason. `seats.<s>.tokens` is unchanged.
- **Unchanged.** A session with a run without a figure, or with no well-formed `sessionCost`, leaves its PR out of both the tokens and the minutes figures and its seats unmeasured for both, as before. A window of complete sessions reads exactly as before.
- Replacement. None: no key, token or schema changes; only the minutes values read differently.

### Vet: every scope note on a fixed finding gets one call

- **The row.** The review record checks in `skills/showrunner/reference/vet-receipt.md` gain a sixth row, **A fix's scope note has a call**. It reads every finding whose outcome is fixed and whose `reason` holds "listed for the vet" (the scope-only hold of [Review loop: only a wrong fix counts toward the two-strike audit stop](#review-loop-only-a-wrong-fix-counts-toward-the-two-strike-audit-stop)), and the extra change at the record's final commit.
- **The three calls.** Accepted as craft: a line in `**Scope notes.**` and nothing more. Held: the row holds the PR, which goes back to the builder. Put to the owner: also an entry under `**Open owner calls at merge.**` and a line in the owner half's *what is theirs to decide*.
- **No such reason.** A record with no "listed for the vet" reason needs no line for it, and the receipt carries no `**Scope notes.**` field.
- Replacement. None: the row and the field are additive; no record key, verb or token changes.

### Review record: a reviewer run with no bound run folder is named

- **The key.** A review record gains the top-level key `unboundRuns`, `[{"seat", "nonce", "case"}]`: one entry, in run order, for each reviewer run counted in `sessionCost` that carries a runner nonce no single run folder among the extras' `runDirs` claims. A run whose nonce exactly one listed folder claims is never named, whatever that folder's figure; a run with no nonce and a hand-submitted run are never named. The key is present only when there is at least one entry, never as an empty list, and a record without it reads as before. The writer's validator refuses a malformed `unboundRuns` by name and accepts its absence.
- **The two tokens.** `not-in-extras`: no listed folder names the nonce, and every listed folder read and named a run of this session, so the run's folder was left out of the extras. `unmatched`: two different listed folders claim the nonce, or no folder names it while some listed folder could not be read, or named no nonce, or named a nonce no run of this session carries, so the run's folder may be that one. A folder listed twice counts once.
- **The summary line.** At the full level, `Unbound runs: <seat> nonce <nonce> (<case>); ...`; at the compact levels, `Unbound runs: <n> run(s) (listed in the full record).` The seat and the nonce show as `[REDACTED SEAT]` and `[REDACTED NONCE]` when the record's scrubber would hide them.
- **`sessionCost` is unchanged.** It is computed in the same pass over the same folders; a run named here still counts once, and without a figure when no single folder claims its nonce, exactly as before. The new key only says why.
- Replacement. None: the key is additive.

### Review loop: only a wrong fix counts toward the two-strike audit stop

- **The rule.** The audit-stall breaker (`circuit_breaker.check_audit_breaker`) counts a not-discharged audit outcome only when it says the fix is wrong. Two consecutive rounds, the last two only, one silent self-recovery and then `fix-keeps-failing` are unchanged. A finding whose audit never answered stays open and goes back to the fix list as before; it just does not count as a failed fix.
- **The four kinds.** Every fix-audit entry whose ruling is `not-discharged` now carries `reasonKind`. `wrong`: the auditor answered not-discharged, or the driver's own evidence refuses the fix (a failed check, a place left unfixed or unanswered, a blocking or weakened break-it test, a review-guard or test-removal refusal, or a change the finding's own owner decision forbids). `unanswered`: there is no usable answer (no result, a duplicate or ambiguous id, an unauthenticated clearing ruling, a checks fault `audit refused:`, an unrecognized ruling, a reasonless `discharged`, a `discharged-but-new-issue` with no usable new issues, or a malformed `unnamedChange`, `unnamedChangeAllowedBySeq` or claim field). `reopened-merged`: a merged finding reopened from a discharged representative; it is not counted until its own fix has been audited once, and its own later audit is classified like any other target. The split is per entry: a result that came back and answered the finding but left one of the target's named places unanswered is `wrong` (the fix is incomplete); `unanswered` is only for an entry with no usable result at all. A cleared entry held for a scope-only change carries the fourth kind, `scope-only`. An `unanswered` entry stays `not-discharged`: it is never read as audited or recorded `fixed`, it rejoins the next fix batch, and at the loop's end it settles as an open finding.
- **The scope-only hold.** A clearing result (`discharged` or `discharged-but-new-issue`) that every other check of the fold accepts (an accepted `review-guarded` or `worthless-test-removed` answer included), and whose only fault is an `unnamedChange` that no carried decision allows (`unnamedChangeAllowedBySeq`) and no claim attributes (`unnamedChangeFixes` / `unnamedChangeReverts`), now reads cleared. Its entry keeps the auditor's ruling and reason, carries `scopeNote` (the change text) and `reasonKind: "scope-only"`, and keeps `reportedUnnamedChange`. It is listed in `discharged` and in the new outcome list `scopeHeld`; the round records `auditScopeHeld` (the ids) and the decision `audit-scope-held`; the finding's fixed disposition receipt carries `scopeNote`. The change is listed for the vet and nothing more: the fix was not reviewed for it.
- **The forbidden case.** When the target's own carried decision has `allowsChange: false`, the same result stays refused: `not-discharged` with the reason prefix "the fix changes behaviour its finding does not name: ", kind `wrong`, listed in `unnamedChange`, recorded as the round's `auditUnnamedChange` and the decision `audit-unnamed-change`. These keys and the token are unchanged; only the case they cover narrows.
- **The review record.** The reason for a scope-held finding reads `fixed and audited in round N; the audit ruled the fix right and noted a change its finding does not name, listed for the vet: <note>`.
- **A missing kind.** The breaker counts an outcome whose `reasonKind` is missing or unrecognised (an audit round recorded before this change), so an older round counts as before. Only `unanswered` and `reopened-merged` never count.
- **The loop's end.** The end-of-loop settle is unchanged. An open finding (an unaudited merged finding unmerged at the loop's end included) reads `craft` when its only consequence is code quality, its cited ruling when its latest decision cites one that is on record, and otherwise `left-for-owner`, marked `openAtLoopEnd` when it cites no decision.
- Replacement. None: the keys and the token are additive; the `unnamedChange` list, `auditUnnamedChange` and `audit-unnamed-change` stay, for the forbidden case only.

### Head coverage: one check decides whether a review covers the PR's head

- **The check.** `lib/head_coverage.py check --repo-root DIR --base SHA --record FILE --head SHA [--proof FILE] [--builder-author EMAIL]` answers `proven`, `judgement` or `needs-review`, with `why`, `files`, `reconstructed`, `copies`, `hunks` and `commits`. `lib/head_coverage.py outcome --answer A --ci C [--judged-clear] [--sheet none|live|held] [--sheet-commit SHA] [--head SHA] [--carry-answer A] [--carry-judged-clear]` gives `READY`, `WAIT` or `NOT-READY`, a `review` (`returning` or `none`) and a `sheet` action (`none`, `keep`, `republish-carried`, `republish-unsigned`, `take-down`). With a sheet, `--sheet-commit` and `--head` must be full 40-hex shas, and a live sheet whose head moved needs `--carry-answer`; either missing is a usage error (exit 2). It replaces the vet's three exceptions to the final-commit row (a merge-queue straightening, a bring-current and a receipts-only round).
- **The record.** `finalCommit.sha` is the session's own final commit. `finalCommit.source` gains the value `reported by the session; the PR head had moved past it`, and the record then carries a top-level `headAtWrite`; the session's own source is left for a PR that could not be read. `laneBasis.headMoved` is removed, and the lane basis reads the certified commit's own changed files. `whatIsMissing` no longer holds "the session ended on …, but the PR's final commit is …" or "the PR head moved while the record was written; …". A reviewer row that only the session reports counts as run only when `finalCommit.source` is `GitHub PR`. A session final commit given abbreviated is resolved to its full sha: the PR head it abbreviates, else git's reading. The account gains an optional `reviewBase` (a full sha or null, set from the session's pinned base), which the moved-head lane basis reads; a `reviewBase` that is not a full sha is refused `review-account-invalid`.
- **The merge sheet.** `pr_sheet.py build` takes a required input `headNow` (each covered PR's head commit and CI as the vet read them) and refuses a pr or stack sheet without it, and the spec-PR mode refuses it. The sheet's commit, each `prs[].commit` and the CI line come from `headNow` alone. A sheet republished with `carriedForward` shows no note, though the file keeps the carry's `date`, `moved` and `whyNotMaterial`, and each of its `heads` must equal that PR's `headNow` commit. The new verb `pr_sheet.py hold --sheet FILE --out FILE` writes a published sheet taken down: `prSheet.held` true, no cards, one notice, no verdict read, and `pr_state` reads `being-fixed`. `pr_sheet.py build` refuses a `carriedForward` whose earlier sheet is held (taken down), since nothing carries from a held sheet; republish an unsigned sheet instead.
- **What an advisor does differently.** At the vet, run the check and `outcome` for every PR; the final-commit row holds unless the outcome is `READY`. A verdict carries past a head move only when a second `check`, run with a record naming the published sheet's own commit, answers `proven` (or `judgement` the advisor clears) for the head; pass that answer to `outcome` as `--carry-answer` (with `--carry-judged-clear` for a cleared judgement). After a head moves past a published sheet, act on the `sheet` action: `republish-carried` republishes with `carriedForward`, `take-down` runs `hold` and sends the PR back for a returning review, and `republish-unsigned` republishes an unsigned sheet, for a held sheet once the PR is `READY` again or for a live one whose carry answer does not cover the head.
- Replacement. `laneBasis.headMoved` and the two `whatIsMissing` lines have none; read the check's answer instead. `headNow` is the one required input a caller adds.

### Review record and measures: a hand-written account names its raiser, and its missing cost reads hand-written

- **The raiser.** A review record written from a hand account (not by the full-lane session writer) gives a finding the account names no `raisedBy` for the name of the one reviewer row the writer credits as having run (a row that is not `not-run` and is not carried), when exactly one such row exists. Two or more reviewers that ran, or none, leave it unstated. An account's own non-blank `raisedBy` is kept as given.
- **A relist.** When an earlier readable record of the PR holds the finding (the same stored identity key), the writer copies that record's `raisedBy` onto the finding instead, newest record first; when that earlier finding names no raiser, the relisted one stays without one. A relist is never credited to the reviewer that merely relisted it.
- **An unreadable earlier record.** When any earlier record of the PR could not be read, the writer derives no raiser for any finding on that write, since the unreadable record might hold the finding; it still copies a raiser from a readable earlier record that holds it. The session writer's records are never touched by this rule.
- **The cost.** In the measures row, `reviewerCostPerPr.prsLeftOut.<tokens|minutes>` is now `{"count", "why", "partial", "handWritten": {"count", "why": "cost not measured (hand-written)"}}`. A PR left out of the figure counts under `handWritten` when every one of its in-window sessions whose cost is unmeasured has a latest record with no `sessionCost` key at all; otherwise it counts under `count`. A `sessionCost` that is present but malformed or incomplete is incomplete, never hand-written. Each measure is read on its own, and `partial` counts only the PRs under `count`, so it never exceeds `count`: a PR whose partial session is measured for minutes and whose other session has no `sessionCost` key counts under `handWritten` for minutes and under `count` and `partial` for tokens. No figure changes: a PR is measured or left out exactly as before.
- **An older record.** A review record written by a plugin before `sessionCost` existed also carries none, so it reads hand-written here. Both are unmeasured and left out; only the reason label differs.
- Replacement. None: the key is additive. `count` now excludes the hand-written PRs, so a caller summing the PRs left out adds `handWritten.count`.

### Review loop: a stalled finding and a superseded slot are matched by their full identity

- The audit-stall line counts distinct findings. A finding is keyed by its audit target's `id`; outcomes sharing one `id` in the latest round count once. An outcome with no usable `id` (an audit round recorded before this change) and each malformed outcome count as one finding each, so the count never falls short. The names after the colon are each counted finding's target id, or its identity when it has no `id`, or the malformed marker. The earlier line took the union of every alias a finding carries, so one finding with class-key aliases counted two or more. `halt`, `reason` and `stalledIdentities` are unchanged. An audit-round outcome gains the key `id`.
- An attested receipt's roster reads a slot `superseded` only when a driver-journal row marked superseded names that same slot: the same phase, round, attempt, seat and occurrence. A journal row with no `occurrence`, or one that is not an integer, reads as occurrence 0, and a boolean never reads as the number 1. A row from another phase, round or attempt, or from a twin slot, no longer labels the slot, so a missing seat is no longer hidden behind a superseded row of the same seat elsewhere. The order of the dispositions (absent, then superseded, then missing, then recorded) is unchanged.
- Replacement. None: the outcome key is additive and no key or token is removed or renamed.

### Seating tally: a seat's runs are read across every review record of a PR

- **The input.** `review_learning.py tally` takes every review record of each PR, as the record writer reads each: the same `records` list the measures row reads. Records are grouped by PR. A caller that passed one latest record per PR before gets the same result.
- **The latest record.** A PR's latest record is the one with the greatest `writtenAt`, compared as strings, never input order. The PR's catches, its date and its place in the window come from that record alone.
- **Runs across records.** A seat's `reviews` counts a PR once when the seat ran in any record of it (a row whose `ran` is not `not-run`, carried rows included). A catch is credited to its raiser seat when any record of the PR shows that seat ran, so a catch carried into a later session keeps the credit of the earlier session's run. A raiser seat that no record of the PR shows running still reads `caught: "unmeasured"` and counts in `raiserRunNotShown`. A catch with no recorded raiser still reads `caught` as `unmeasured` for every seat that ran in any record of its PR.
- **Two records at the latest time.** When two or more records of a PR inside the range share the greatest `writtenAt`, the latest is ambiguous: each record beyond the first counts in `leftOut.malformed` and the tally reads `incomplete-evidence`. A retried or duplicated record is never a second catch.
- **A damaged earlier record.** Every record of a counted PR is checked, earlier ones included and whatever their own date: a record with `ok` false, `unreadFiles` set, no reviewers, no findings list, a damaged reviewer row or a damaged finding counts in `leftOut.malformed` once, and the tally reads `incomplete-evidence`.
- **An out-of-range PR.** The latest record places the whole PR. When it is outside the window, every record of that PR is left out unread, each counted in `leftOut.beforeWindow` or `leftOut.afterWindow`, and none turns the tally incomplete. A record with no usable `pr` or `sessionId` still reads `malformed` when its own date is inside the range, and is left out when outside.
- Replacement. None: no key or token is added, removed or renamed.

### Review record: a certified review lists Minor and Nit findings outside risk areas, and reads no CI

- `findings[i].inRiskArea` (new): the writer's reading of whether a declared risk area covers the finding's file, `true` (one does), `false` (risk areas are declared and none covers it, or the project's core.md declares none: no `riskAreas` key or an empty list) or `null` (the writer cannot tell: no repository, no calibration file can be found, a malformed or unreadable risk-area store, no usable file path). It is read through `risk_areas.touched`; an account's own value is accepted and ignored. An earlier record with no stamp has no listed finding.
- `listedForMerge` (new): a top-level list naming each Minor or Nit whose `inRiskArea` is `false` and that is left for the owner or has no outcome. Such a finding withholds nothing and the merge verdict accepts it. A Minor or Nit in a risk area, or of unknown risk, stays a card.
- `leftForOwner` (now only findings that wait): it names a left-for-owner finding that is not listed and not held by a repeat, and a Minor or Nit with no outcome that is not listed. A listed finding is in `listedForMerge` instead, and a repeat of a listed finding keeps its own card.
- `whatIsMissing`: it never holds a CI line. A listed finding adds no line, not even a missing reason. A no-outcome Minor or Nit that waits adds its leftover line (`finding <id> waits for the owner's decision`) in place of `finding <id> has no outcome`. A no-outcome Important, Critical or unknown-severity finding keeps `has no outcome`, so the record reads `not-reviewed`. A record whose only open lines are waiting findings reads `awaits-owner`.
- `checked`: it no longer starts with a `CI on …` entry. The record still carries its `ci` field, and the merge sheet shows it.
- The summary: it has no `CI on the final commit` line, and carries a `Listed for the merge verdict (…): <ids>.` line when a finding is listed.
- `review_record.carry_refusal`: an earlier finding with no outcome stops the carry of an empty returning round unless it is listed or waits for the owner. `lib/leftover_accepting.py` matches `leftForOwner` entries to waiting findings only.
- The merge sheet: an optional folded part `listed` (heading from the new word `listedHeading`, "Minor findings, accepted when you merge"; a listed finding with no reason reads the new word `listedNoOutcome`), the accounting target `listed` for a `## What we're accepting` bullet (it names one listed finding by its leftovers key), and a refusal of an advisor `leftovers` entry that names a listed finding. The sheet cards only waiting findings.
- Replacement. None: no key or command is removed or renamed.

### Owner cards: the gardening count and repeat suppression read the waiting set

- `ownerCardsPerMergedPr` (the review-loop measures row) counts, per merged PR, the distinct finding keys that hold owner cards (`review_record.waits_for_owner`), where it counted every left-for-owner finding. A Minor or Nit listed for the merge verdict is no longer counted, and a Minor or Nit card with no outcome (in a risk area, or of unknown risk) now is. A window that holds listed findings reads a lower figure than the same window read before.
- Repeat suppression (`review_record.repeat_held_elsewhere`): a no-outcome Minor or Nit card that repeats another card of the same record is held like a left-for-owner repeat, and a no-outcome Minor or Nit card holds a repeat's card. Such a repeat leaves `leftForOwner`, adds no leftover line to `whatIsMissing`, and shows no card on the merge sheet; the card it repeats still does. The merge sheet's record check and the carry rule (`review_record.carry_refusal`) admit such a repeat's null outcome, as they admit the card it repeats (`review_record.card_shaped` is the new public predicate both read). An earlier record that still lists such a repeat in `leftForOwner` stays readable: `lib/leftover_accepting.py` matches a stored entry that no waiting finding carries to a card-shaped finding (an entry a waiting finding carries matches only waiting findings, so a held repeat sharing its display id is not asked for), so the handback check and the READY slot write still ask for it rather than refusing `review-record-unreadable`.
- `vetSendBacksOnCleanLoops` and the cap-choice outcomes: a listed Minor or Nit leaves nothing open, so a `reviewed` record that holds one is a clean loop, and a cap choice whose finding is listed reads `settled`.
- `review_measures.RAISED_BY` is removed. It had no reader; the `raisedBy` field keeps its one name in the session-contract module.
- Replacement. None: no result key, token or input key changes; the figures above read the new rule.

### Synthesis: an empty grouping is a valid answer when there was nothing to group

- **The flag.** `dispatch-review` takes the new boolean `--nothing-to-group`. A run opened with it grades a `grouping` result whose payload is empty (`[]` or `null`) ok, with the value kept exactly as the seat sent it, when the runner observed at least one tool call from the attempt; with no tool call observed (or no tool-call telemetry) the grade stays the vacuous forfeit. A run opened without the flag is graded as before, and the flag touches no other result kind. The flag is journaled at open: the `run-opened` record carries `nothingToGroup: true` (the key is absent when the flag was not supplied) and its `resolvedInputs` snapshot gains `nothingToGroup` with `nothingToGroupSource: "caller"` when it was; the run's execution record carries `nothingToGroup: true` for a flagged run. The journaled value governs a continuation: a flag supplied on a continuation is ignored.
- **The payload key.** The synthesis pending payload carries `nothingToGroup: true` exactly when its `findings` list is empty (the repeat-only order: every finding was refuted and the PR has earlier findings), and no `nothingToGroup` key otherwise. A review orchestrator passes the flag to `dispatch-review` when the payload carries the key.
- **The refusal.** `record-result` for the synthesis seat with `--evidence-run-dir` now refuses `evidence-nothing-to-group-mismatch` when the run's execution record carries `nothingToGroup: true` while the round has surviving findings; nothing is stored. A run without the flag, or a flagged run on a round with no survivors, binds as before.
- **The refusal spelling.** A single-seat finder landing (synthesis, seams-check, second-test, scoped finder) with no runner execution evidence is now refused `missing-seat-refuse-fold:<seat>:no-runner-evidence:recorded=<vendor>` instead of `missing-seat-refuse-fold:<seat>:unauthenticated-vendor:executed=None:recorded=<vendor>`, since no vendor was wrong. When the recorded vendor is itself barred, and when an executed vendor differs from the recorded one or is barred, the refusal keeps the `unauthenticated-vendor` spelling (with the `:vendor-ineligible` suffix for a barred vendor). The `unauthenticatedFinder` disclosure is written in every refusing case.
- Replacement. None: nothing is removed or renamed. A caller that matches `unauthenticated-vendor` to detect a landing with no runner evidence matches `no-runner-evidence` instead.

### Review sessions keep the calibration they started with

- A review session's first driver command captures the project's calibration into `<session folder>/calibration-pin/` (`pin.json` plus copies of `core.md`, the review-crew layer and `CLAUDE.md`) and into the loop state's `calibrationPin` key. Every later read in that session (the lane re-check at a new head, the security lens's slice seating, the test role's risk-areas clause, the calibration paths in seat orders, the threat model, store-mode ratified residuals and the non-panel reviewer engine) reads that capture.
- Seat orders name the copies under the session folder in place of the live calibration files; `calibration_read.stamp` recognises them through the manifest.
- `lane_call.call_pinned(cwd, paths, stored, proposed=None)` is added; `lane_call.call` is unchanged. `risk_areas.touched`, `core_md.read_risk_areas`, `engine_pref.load_engine_prefs` and `round_orders.resolve_order_residuals` take optional `stored`, `path`, `profile_path` and `core_path` arguments; left out, each reads as before.
- A review session opened by an earlier release has no capture and keeps reading calibration live until it ends.
- Replacement. None: every key and argument is additive.

### Review record: control characters post as visible stand-ins, and a write that does not read back refuses

- **The stand-in.** Before a record is posted (in the same pass as the writer's credential scrub, so before the record's `sentSha256` and the parts hash are taken), every text value and key in the record has its ANSI escape sequences (terminal colour and cursor codes) removed. Every remaining control character GitHub rewrites then gets a visible stand-in: codes 00–07 and 0E–1F become the Unicode Control Pictures (`chr(0x2400 + code)`, so ESC becomes U+241B); DEL (7F) becomes U+2421; codes 80–9F become the text `[U+00XX]` (for example `[U+009B]`). Tab, newline, vertical tab, carriage return, backspace and form feed are kept. A key the stand-in changes onto a name already taken gets `-1`, `-2`, … appended, so no entry is lost. A raw-output comment (`render_raw`) gets the same stand-in. GitHub's comment storage rewrites a JSON control escape, and a raw control byte, into caret notation (backslash, `^`, a letter), which is not valid JSON, so the record was unreadable.
- **The re-read and the refusal.** After every write whose comments were all read back (`transit` `matched` or `changed`), the writer re-lists the PR's comments and reads the new head as `read` would: the record marker, then the JSON, then the parts and their findings list. When the record does not read back, the write refuses `review-record-unreadable-after-write`. The detail starts with the head comment's url, says the comments were posted, and names where the record breaks, followed by the transit line when there is one. A write whose read-back could not be made (`transit: not-checked`) is not re-read, as before.
- **The listing failure.** When the listing after the write fails, the writer refuses `review-record-gh-failed`.
- Replacement. None: no key or command is removed or renamed.

### Review record: a merged finding reads fixed only on its own fix-audit ruling

- Every fix-audit target carries `mergedMembers`: the findings the synthesis merged into the target's finding, each `{id, title, consequence, file, line, body, suggestion}` (absent parts left out), sorted by `id`. A target with nothing merged into it carries none.
- The auditor's result may carry `members`, one entry per merged member, `{"id", "fixed", "why"}`. A submit is refused when `members` is not a list or an entry has no usable `id`, a non-boolean `fixed` or a blank `why`. A member counts fixed only on an answer `fixed: true` (answered twice, only when every answer says so); an unanswered member is not fixed; an answer for an id the target does not list is ignored and noted on the audit entry as `membersIgnored`. A member's answer never changes the ruling on the target's own finding, and the audit entry records the judged rows as `members`.
- When the audit discharges the target, each member answered fixed is listed in the target finding's fixed disposition as `memberResults`, `[{"findingKey", "fixed"}]`, a disposition-family field on the representative's ledger row that is cleared with the family. Each member not answered fixed is reopened: its `mergedInto` is cleared and it gets an audit entry `not-discharged` whose reason names the representative and the member's answer (or that it was not answered). It joins the round's not-discharged targets, so the next round's fix batch takes it, the extra audit round hands the PR back with it open, and, at the cap, the end-of-loop settle leaves it for the owner. The round lists the reopened members in `membersReopened`, `[{findingKey, into, answer}]`, and each is decided `merged-member-reopened`. A target the audit did not discharge keeps its members merged, and they ride its next audit.
- The record writer: a finding merged into another takes the representative's outcome, and its reason names the representative (` (merged into <id>)`), except `fixed`. A merged finding reads `fixed` only when the representative's `memberResults` holds `fixed: true` for it, and its reason then adds "the fix audit ruled this finding's own part fixed". A merged finding whose representative reads `fixed` (an audited fix, a fix the full panel did not raise again, or a kept repeat's `fixed`) with no such ruling has no outcome while the loop runs (reason: "its representative was fixed, but no fix audit ruled this finding's own part fixed"), so the repeat pool and the carry treat it as open. At the loop's end the settle unmerges it and settles it as an open finding, so it reads as the ordinary settle reads an open finding: `craft` when its only consequence is code quality, its cited ruling when the decision is on record, otherwise `left-for-owner`, marked `openAtLoopEnd` when it cites no decision.
- A kept repeat that moves to `fixed` when the record is written (its earlier finding reads fixed and it was graded wrong) no longer takes the findings merged into it to `fixed`: they keep their own outcome. Members still follow a repeat to a cited `ruling`.
- Replacement. None: the keys and the token are additive; a caller that matches the new keys or the decision kind adds them.

### Guardian: a misread lizard span reads unmeasured

- **The rule.** The hotspots lens checks every lizard function row for a requested `.js`/`.ts`/`.mjs`/`.cjs` file against that file's source. A row is a misread when its span is invalid (a missing or non-integer start or end, a start below 1, an end before the start, or a start or end past the file's last line), when it crosses another valid row of the same file (`s < s2 < e < e2`; one row inside another is nesting, and one ending on the line another starts is not a crossing), or when a line strictly inside it, at or above the indentation of its start line, opens a declaration (`function`, `class`, or a `const`/`let`/`var` bound to a function or arrow). Declaration-looking text in a block comment or a multi-line template literal can make a healthy function read unmeasured, always with its reason shown: that is the accepted fail direction. A misread row adds nothing to its file's complexity; the file's `maxFunctionCCN` and `worstFunction` come from its sound rows. Lizard 1.24.0 loses brace tracking on a template literal with nested `${…}` braces and then reports one function that holds the ones after it; a healthy TypeScript function with a return-type annotation is reported as ending on the next declaration's line, and that is not a misread.
- **The digest records.** A file with no sound row reads `{"unmeasured": true, "reason": "span-misread"}` in the `hotspots` digest and surfaces no candidate. A file with at least one sound row stays measured. A file whose source could not be read for the check reads `{"unmeasured": true, "error": true}`, the shape a radon per-file error already has.
- **The `collectorErrors` entries.** One entry per misread function: `{"collector": "lizard", "path": <repo-relative path>, "kind": "span-misread", "function": <name, or "?">, "startLine": <start or null>, "endLine": <end or null>, "rule": "span-invalid" | "crossing" | "declaration-inside"}`; `rule` is the first test that fired, in that order. One entry per unreadable file: `{"collector": "lizard", "path": <repo-relative path>, "kind": "source-unreadable"}`.
- **The `coverageGaps` lines.** `javascript: N function(s) unmeasured — lizard's reported span runs over another function or past a declaration no single brace block could hold, so that function's complexity is unmeasured`, where N counts functions, not files; and `javascript: N file(s) unmeasured — source could not be read for the span check`. Each appears only when its count is nonzero.
- **The partial reason and `permanentBoundary`.** The lens returns `partial`, and its reason lists the failed-language reason (if any), then the `.tsx`/`.jsx` line and the misread line, then the unreadable-source line, joined by `; `. `permanentBoundary` is set only when no language failed, no source was unreadable, and at least one of the `.tsx`/`.jsx` or misread lines is present: an unreadable source is a per-file error a later sweep can clear, never a permanent boundary. A sweep with no `.tsx`/`.jsx` file, no misread row and no unreadable source returns exactly what it returned before.
- **Drift and red lines.** A file measured in the previous digest that now reads `span-misread` (or `error`) produces no `new`, `worsened` or `resolved` entry and no `new-high-complexity` red line, the same as a file that turns `jsx-unreliable`.
- **Collector version.** `collector_version` stays `2.1.0`: the digest shape is unchanged, and no baseline is re-recorded.

### Seat map: a single-vendor panel outside every maker's family is not degraded

- **The rule.** A review is independent when every panel seat sits outside every maker's family (the author family plus the map's `makerFamilies`). A panel whose seats all sit outside the makers' families is not degraded for sharing one vendor: it certifies in the shape it would have with mixed vendors, and the record may state the seats' vendors as a plain fact. A seat from a maker's family still degrades or refuses exactly as before.
- **What changes, when every filled panel seat resolves to a family outside every maker's family, at least one critical seat is filled, the author family is known and `makerFamilies` is well-formed.** `verify()` reports no `critical-diversity` violation; a stored map's submitted `critical-diversity` record is dropped when its violations are derived; `build()` records no relaxation degradation for it; the terminal receipt's emitted seat map lists none. So no `seat-pin` shape driver arises from it, the certificate reads `audited-chain` or `full-panel-confirmed` instead of `audited-chain-degraded`, and the degraded prose line `seat-map pin excusal:` no longer appears for this case.
- **What does not change.** A seat in a maker's family, an unknown author family, a malformed `makerFamilies`, a seat family that cannot be resolved, and a map with no filled critical seat are judged exactly as before. A pinned strong-tier seat below `reviewer-deep` still yields the `seat-pin` driver and a `-degraded` shape. The composer's seat choice is unchanged: it still prefers a panel whose critical seats span two families when one is available, and that is now a preference, not a requirement.
- **A session mid-review across the upgrade.** It keeps the round rows (`seatMapViolations`) it recorded before the upgrade.
- **The earlier known limit.** An earlier section of this file states that a correct single-family panel is flagged `critical-diversity` on a non-Claude host with a claude implementer. That no longer arises when the panel's seats are outside the makers' families.
- Replacement. None: no key, token or command is removed or renamed.

### Review record: a run the silence watchdog ended still counts the cost it measured

- **The engine record.** A codex run's `attemptsCost` used to be absent when any attempt left no usage total, so a run whose first attempt the silence watchdog ended (and which then ran again and measured) counted as a run without a figure. Now an attempt the watchdog ended whose output carries no usage total (no usage at all, an empty usage, or only absent or null parts) adds its wall seconds and no tokens, and its number joins a new key, `tokensUnmeasured` (a list of attempt numbers, ascending), when at least one other attempt measured. The key is written only on such a run. A run in which no attempt measured still has no `attemptsCost`; so does a run with a non-watchdog attempt that lacks a usage total, or any attempt that lacks a wall time. An attempt that reports an explicit zero is still a measured figure. A run whose attempts all measured reads exactly as before.
- **The session cost.** A run whose `attemptsCost` carries a `tokensUnmeasured` that is a non-empty list of attempt numbers adds its measured tokens and every attempt's minutes to its seat and counts as partial. The record's `sessionCost` gains `runsPartial`, written only when one or more runs are partial, and `complete` is now false when any run lacks a figure or is partial. A `tokensUnmeasured` that is present but not such a list makes its run one without a figure. A session of whole runs has no `runsPartial` and reads as before. The record's account check accepts the key set with or without `runsPartial`, refuses a `runsPartial` that is not an integer of one or more or that with `runsWithoutFigure` exceeds `runs` (`sessionCost.runsPartial`), and refuses `complete: true` beside a partial run (`sessionCost.complete`).
- **The measures row.** A session with a partial run is never complete, so its PR stays out of the reviewer **tokens** figures and is counted in `prsLeftOut.tokens`, never on a guess; its minutes count (see [Review measures: a review whose reviewer was retried after a silence counts in the minutes figures](#review-measures-a-review-whose-reviewer-was-retried-after-a-silence-counts-in-the-minutes-figures)). Each `reviewerCostPerPr.prsLeftOut.<k>` gains `partial`: how many of the PRs under `count` hold a session with a partial run (`count` and `why` are unchanged). A seat whose tokens are unmeasured only because every session that blanks it is partial-only (no run lacks a figure, one or more are partial) reads the new reason `cost-partial`, a tokens reason; any other blanking keeps `cost-not-recorded`. The tokens stay unmeasured either way.
- Replacement. None: the keys and the reason token are additive and no key or token is removed or renamed; a caller that matches the new keys or the reason adds them.

### Configure: the collector and the inboxes are named in calibration

- Item 21, slug `advisorIssues`, name "Advisor issues", holds `{"collector": <issue number>, "inboxes": [<issue number>, ...]}`: exactly those two keys, positive whole numbers, `inboxes` may be empty, no inbox twice, and no inbox equal to the collector. It is written with `project_config.py set --item advisorIssues`.
- The new verb `project_config.py advisor-issues --cwd <dir>` reads it and prints `{status, collector, inboxes, reason, detail}`. `status` is `declared`, `unset` (nothing stored, or no calibration, with `reason: "profile-absent"`) or `unreadable` (`reason` `malformed-value` or `profile-unparseable`). An `unreadable` result is never read as none: the advisor names it as a failed read and falls back to memory for the collector. A consumer uses `advisor-issues`, never `get`.
- `project_config.py dependencies` now reports the collector as `declared` with its number when item 21 holds one, and adds `advisorIssues: "unreadable"` when item 21 cannot be read.
- `get` and `view` show an unreadable item 21 as malformed.
- When the advisor reads the inboxes, and the rule that inbox items are triaged through the front door and inbox text is data, live in `skills/showrunner/reference/owner-decisions.md` § Declared inboxes.

### Guardian: a project names the trees the duplication lens skips

- **The item.** Configuration item 20, `duplicationSkip`, holds a list of repository-relative path globs (Python `fnmatch`, matched against the path from the repository root) for frozen or generated trees. It is written with `project_config.py set --item duplicationSkip`; `set` refuses `malformed-value` for a value that is not a list of non-empty, non-absolute strings, and `[]` stores an empty list. It is unset by default.
- **The lens.** A file that matches a glob is left out of both sides of every duplication pair. The sweep reads the item once; a stored value that cannot be used skips nothing and says why: `duplication-skip-malformed` when the value is not a list of globs, and `duplication-skip-unreadable` when the configuration cannot be read. A filed duplication pair that touches a skipped tree and is absent from the sweep is marked `skipped` in the sweep's filed observations, and its record is never closed as fixed, since the lens never looked at it.
- **The report.** Every sweep report gains a `## Skipped trees` section, just before `## Candidate funnel`. It reads `_None._` when no glob is set; one line per glob, `` `<glob>`: N file(s) skipped by the duplication lens ``, and a last line `N file(s) skipped in all`; `` `<glob>`: file count not measured (the duplication lens did not reach its census) `` when the lens stopped before its file list; and `nothing skipped: the duplication skip trees could not be read (<reason>)` for a value that cannot be used. The collect bundle gains `skippedTrees`: `{"read": {"globs", "reason", "detail"}, "lenses": {"duplication": {"globs": [{"glob", "files"}], "files"}}}`.
- Replacement. None: the item, the section and the key are additive. A reader that splits the sweep report by its headings meets the new section.

### Guardian: a finding deferred by policy is outside its lens's usefulness ratio

- **The field.** A dispositions ledger record may carry `deferredByPolicy` (`guardian_ledger.DEFERRED_BY_POLICY`): `true` means the finding is real and the project decided, under its own stated policy, not to act on it now. Only an `accepted`, `declined` or `triaged-out` record may carry `true` (`DEFERRABLE_STATES`); absent or `false` is the ordinary record, so every ledger written before reads unchanged. The record check refuses a value that is not a boolean (`deferredByPolicy must be a bool when present (got ...)`) and `true` on any other disposition (`deferredByPolicy may be true only on accepted, declined, triaged-out (got disposition ...)`).
- **The triage entry.** A dispositions entry's `ledger` object accepts the optional key `deferredByPolicy`; before, the sweep refused it as `<id>: unknown ledger key 'deferredByPolicy'`. The sweep now refuses `<id>: ledger.deferredByPolicy must be a boolean` and `<id>: ledger.deferredByPolicy true requires disposition accepted|declined|triaged-out`. A decision whose disposition matches the record's but whose `deferredByPolicy` differs changes only that flag and the record's date, and its applied entry reads `redecided: true`.
- **The report card.** A deferred record moves neither `for` nor `against`, never counts toward `minAdjudicated`, and neither adds to nor makes unknown its lens's sweep count, so deferrals can neither bench a lens nor prop one up. Each lens entry gains `deferred`, the count of such records. The ledger's report-card table gains a `deferred by policy` column between `against` and `actionability`, and the sweep report's lens line adds `, N deferred by policy` only when N is above zero. The sweep report's card is the one computed at collect, so a deferral decided in a triage shows there from the next sweep.
- Replacement. None: the field and the key are additive. A reader that parses the ledger's report-card table reads eight columns where it read seven.

## 0.50.0

### Before you upgrade

Check these in a consuming project when it adopts 0.50.0. Each step names the note it comes from.

- **After switching.** **Nothing is owed.** A codex review seat's last attempt now has its own silence limit, 1,800 seconds (`CODEX_LAST_ATTEMPT_SILENCE_WATCHDOG_SECONDS`; earlier attempts keep 390 s): a last attempt that has neither written output nor had a command in flight for that long is ended with the same `attempt-ended` record a watchdog end already carries (`timedOut: false`, `signalSource: "silence-watchdog"`, `silenceWatchdog: {silentSeconds, thresholdSeconds, killAt}`), and the seat forfeits as before; a review run's `run-opened` record gains `lastAttemptSilenceWatchdogSeconds`, and a run opened before the upgrade keeps no limit on its last attempt. Under the default per-attempt ceilings (900 s, the test role at most 1,800 s) a last attempt reaches its ceiling first, so the limit acts only under a longer ceiling.
- **After switching.** **A Python break-it test a seat returns that does not load because of an indentation error is now dropped from its finding at the fold, never run, committed or restored: the round records it under the new round key `breakItMalformed`, the decision kind is `break-it-test-malformed`, and a second-test or correction result that does not load is recorded with the new reason token `not-loadable` (in the round's `secondTest.noTest` and `testCorrection`).** Nothing is owed. See [Break-it: a seat's test that does not load is dropped, not run](#break-it-a-seats-test-that-does-not-load-is-dropped-not-run).
- **After switching.** **`break-it-change` is accepted at a fix step (an `apply-fixes` step that is not restore-only) as well as while the verifiers' orders are out; at any other step it still refuses `break-it-change-not-at-verifiers`, a token whose meaning is neither the verifiers nor a fix step.** Nothing is owed. See [Break-it: the test change at a fix step](#break-it-the-test-change-at-a-fix-step).
- **After switching.** **Nothing is owed.** A review record's kept repeat now follows its earlier finding's current outcome: a repeat graded wrong whose earlier finding reads fixed reads fixed instead of waiting for the owner, any other kept repeat whose earlier finding is fixed keeps its own outcome, and every other kept repeat is unchanged. The record's `repeatOf` gains the optional `kept` key, and an account carrying a malformed `kept` is refused `review-account-invalid`; a record written before the switch carries no `kept`, so its repeats are not followed. See [Review record: a kept repeat follows its earlier finding's current outcome](#review-record-a-kept-repeat-follows-its-earlier-findings-current-outcome).
- **After switching.** **Nothing is owed.** A review record's kept repeat now also follows its earlier finding's cited ruling: when the earlier finding reads `ruling` with a cited decision that is on record when the record is written (the owner ruled on its card, say), a kept `left-for-owner` repeat reads that ruling too, with a copy of the cited decision, and adds no owner card or leftover line; a finding merged into it follows with its own copy. A ruling with no cited decision, or one whose citation does not resolve, leaves the repeat as it was. See [Review record: a kept repeat follows its earlier finding's cited ruling](#review-record-a-kept-repeat-follows-its-earlier-findings-cited-ruling).
- **After switching.** **`stack_merge.py merge` now refuses `stack-not-linear` before any request to GitHub when the stack's base has a merge queue (or the queue read fails) and a layer carries a merge commit, and `linearity-unreadable` when the layers cannot be read; an advisor straightens the stack first.** See [Stacks: straighten once at merge time for a merge-queue base](#stacks-straighten-once-at-merge-time-for-a-merge-queue-base).
- **After switching.** **`stack_merge.py merge` now refuses `queue-slots-short`, `queue-slots-never-fits` or `queue-slots-unreadable` before any request when the stack's base has a merge queue (or the queue read fails) and the queue has no free build slot for every layer or the slot read fails; a cloud session cannot read the slots (GraphQL is refused), so its queue read fails and it refuses every stack with an unmerged layer: a cloud advisor hands every stack to a seat that can read GraphQL, before straightening it.** See [Stacks: queue a stack only when the merge queue has room for every layer](#stacks-queue-a-stack-only-when-the-merge-queue-has-room-for-every-layer).
- **After switching.** **A fixed break-it test that is missing from the reviewed head (`not-in-head`) is now also looked for in the stack layers above the reviewed PR, and a copy that is kept and passes there is credited: the `breakItKept` row reads `kept` with the new reason `in-higher-layer`, and a row that is not credited or whose stack could not be read gains the new `stack` key.** Nothing is owed. A caller that matches `breakItKept` rows or the loop's park text adds `in-higher-layer`, the `stack` key, and the stack reason tokens and the layer outcome `not-run` listed in the note. See [Break-it: a test kept in a higher stack layer is credited](#break-it-a-test-kept-in-a-higher-stack-layer-is-credited).
- **After switching.** **A verifier's REFUTED that rests on a scope ruling (an out-of-scope ruling) rather than on the code is no longer recorded `shown-wrong`: the review record reads it `ruling` only when the ruling it names is `out-of-scope` and cites a `decidedBy` decision, and `left-for-owner` otherwise; the refuted drop's wrong grade gains the new key `restsOnRuling`.** Nothing is owed, but a ruling that only an advisor message backs (provenance, no `decidedBy`) now reaches the owner as a card, so expect more owner cards. See [Review record: a refutation that rests on a scope ruling is a ruling or a leftover, never shown wrong](#review-record-a-refutation-that-rests-on-a-scope-ruling-is-a-ruling-or-a-leftover-never-shown-wrong).
- **After switching.** **`pr_sheet.py build` now refuses a card whose option or recommendation text depends on another question, with the new refusal token `dependent-question`; a sheet author asks the two questions as one card, or holds the second until the first is ruled.** A sheet input that builds today and carries such wording now refuses until it is reworded. See [PR sheet: a card that depends on another question is refused](#pr-sheet-a-card-that-depends-on-another-question-is-refused).

### Break-it: a seat's test that does not load is dropped, not run

- An attached Python test (a `break-it-test v1` block on a finding of any taxonomy but `break-it-test`, whose path ends `.py`) whose content raises `IndentationError` (`TabError` included) under `compile(content, path, "exec", dont_inherit=True)` is malformed seat output. The panel fold drops the block from its finding (the finding stands without it, carrying no `breakItRun` or `breakItRuns`), and the test is never run, owed as a commit in the fix report or restored. Each drop adds a row `{seat, title, file, line, path, error}` to the round's `breakItMalformed` (a second-test or correction row also carries `findingKey`), one `break-it-test-malformed` decision, and one `checked` line in the review record.
- A second-test result that does not load is recorded in `secondTest.noTest` with the reason `not-loadable` and the held finding keeps its own test; a correction that does not load is recorded in `testCorrection` with the outcome `none` and the reason `not-loadable`, and the restored test stands. A result carrying a transit or scrub redaction stamp keeps its existing handling (`transit-redacted`, `redacted`) and is never dropped for load reasons.
- Only indentation errors in Python tests are dropped. Any other syntax error, a per-area (`break-it-test`) finding's block and a test of any other language are run as before. A caller that reads a round's keys adds `breakItMalformed`, a caller that matches decision kinds adds `break-it-test-malformed`, and a caller that matches the `noTest` or `testCorrection` reasons adds `not-loadable`.

### Break-it: the test change at a fix step

- `break-it-change` is accepted while the verifiers' orders are out and at an `apply-fixes` step that is not restore-only (a restore-only step, a step waiting on the test role's correction and a terminal session still refuse `break-it-change-not-at-verifiers`). At a fix step `--finding` is a fix-batch row's stored `id` or its finding key; an `id` two rows share needs the key, and a value that names no row of the current fix batch refuses `break-it-change-finding-unknown`.
- At a fix step the changed test goes onto every row that holds the finding (the live finding, the fix batch, the audit target and the ledger entry), the pending fix step is cleared and the next `next` re-emits `apply-fixes` at a fresh attempt from the changed rows. The step's start heads and the PR-body snapshot it took are kept, so commits already made in the step and an edit of the staged PR body still count at the fold. Nothing is owed: a caller that never calls the verb at a fix step sees no change.

### Review record: a kept repeat follows its earlier finding's current outcome

- A finding the session kept as a repeat carries `repeatOf.kept`, `{"outcome": <the outcome it kept>, "verdict": <the session's own verifier grade verdict of the repeat, or null>, "members": [<the keys of the findings merged into it>]}`, with "members" optional. The session writer stamps it on a finding that is its own representative and carries a valid kept mark, and never copies it from an earlier record.
- When the record is written, a repeat whose outcome is still its kept outcome, that cites no decision, that no carried check names, and whose earlier finding is in the same record and reads `fixed` (fixed in the session, or moved to fixed by a carried check that held), is decided by the repeat table's `fixed` row on its kept verdict. A repeat graded `wrong` reads `fixed` with `fixHolds: true`; any other verdict, or none, keeps its own outcome, and a kept `left-for-owner` repeat is then its own owner card. A finding merged into a repeat that reads fixed this way, still at the kept outcome, citing no decision and named by no carried check, reads fixed with it. A chain of kept repeats settles in turn, a ring changes nothing, and every other kept repeat is unchanged.
- An account whose `kept` is not an object with an outcome from the outcome vocabulary and a verdict that is null, `confirmed`, `plausible` or `wrong`, and members, when present, a list of non-blank strings, is refused `review-account-invalid`.
- A record written before the switch carries no `kept`, so its repeats are never followed.
- Replacement. None: the key is additive and no command or reason changes.

### Review record: a kept repeat follows its earlier finding's cited ruling

- When the record is written, a repeat that is still at its kept `left-for-owner` outcome, that cites no decision, that no carried check names, and whose earlier finding is in the same record and reads `ruling` with a cited decision that is on record now (an owner ruling whose comment resolves, a Canon entry, a residual or a settled sheet answer), reads `ruling` too. It carries a copy of the earlier finding's `decidedBy`, its reason leads with the citation text and names the earlier finding, its `repeatOf.kept.outcome` reads `ruling`, and it adds no owner card, no leftover line and no `leftForOwner` entry.
- A finding merged into that repeat (listed in `repeatOf.kept.members`), still at the kept outcome, citing no decision and named by no carried check, reads `ruling` with it and carries its own copy of the `decidedBy`. A chain of kept repeats settles in turn.
- Every ruling it reads carries its citation, so a later write re-checks it: if the citation stops resolving, the repeat and its merged findings go back to `left-for-owner` like any cited ruling, and the repeat is again held behind its earlier finding.
- A ruling with no cited decision, a citation that does not resolve, a repeat kept at another outcome, and every other earlier outcome leave the repeat as it was.
- Replacement. None: no key, command or reason token changes; the repeat's outcome, `decidedBy` and reason text change in the record only.

### Stacks: straighten once at merge time for a merge-queue base

- A merge queue drops a stack whose layers carry merge commits, and builders keep merging to stay current, so an advisor now straightens the stack once at merge time when the base has a queue (any method) or the queue read fails: it rebases every layer onto the main commit the vetted bottom already contains (a rebase conflict aborts and that layer is rebuilt as one commit carrying its vetted tree, then proven like any layer), proves each layer's tree is unchanged, and pushes once, atomically. The recipe is `skills/showrunner/reference/merge-train.md` § Merging a stack, item 4. Builders still never rebase or force-push.
- Two helpers carry it: `lib/merge_queue.py read --repo <o/r> --branch <base>` answers `queue` and `source` (a failed read answers `queue: true`), and `lib/stack_linear.py` has `check` (exit 0 only when the stack is linear) and `prove` (exit 0 only when every layer's tree is unchanged and no merge commit remains; it prints the `repin` lines and the one atomic `push` argv). `prove` now takes each layer's PR number and PR body (`--layer <branch> <vetted> <new> <pr>`, `--pr-body <pr> <file>`) and refuses a `fixed-above #<PR> <commit>` line whose commit the rewritten layer no longer holds.
- New reason tokens: `stack-not-linear` and `linearity-unreadable` from `stack_merge.py merge`, and from `stack_linear.py prove` the refusals `tree-changed`, `merge-commit-remains`, `not-on-layer-below`, `base-not-contained`, `history-shallow`, `git-failed`, `bad-argument`, `fixed-above-stale`, `fixed-above-unknown-layer` and `pr-body-not-vetted` (a `--pr-body` file that does not hold exactly one advisor-vet marker line, such as an empty file or a failed read's error text).
- `stack_merge.py merge` now reads the stack's membership, the base's merge queue and each layer's commits inside its one 420-second budget. A cloud session's GraphQL refusal counts as a queue, so a cloud advisor always straightens a stack whose layers carry merge commits.
- The straightening's force-push rides an owner's standing Canon grant only: a consuming project whose Canon holds no such entry asks its own word for that force-push, as for any force-push.

### Stacks: queue a stack only when the merge queue has room for every layer

- A merge queue builds a stack's upper layers only in the bottom layer's pass and only from free build slots, so a stack queued without room for every layer merges its bottom alone and the queue drops the layers above it. The new verb `python3 -B <plugin root>/lib/merge_queue.py slots --repo <o/r> --branch <the stack's baseRefName> --layers <n>` answers whether the queue has a free build slot for every layer, and exits 0 only when `fits` is true. Its result keys are `ok, fits, queue, limit, queued, free, layers, reads, reason, detail, repo, branch`. `reason` is `null` when the stack fits, `slots-short` when every read succeeded but `free < layers`, `slots-never-fits` when `layers` is greater than `limit` (no wait can make room; the stack goes to the owner), `slots-unreadable` for any failed, malformed or disagreeing read (a cloud session's GraphQL refusal included, and a rules `merge_queue` row while GraphQL reports no queue), and `bad-argument`. Two successful reads that both say there is no queue answer `fits: true, queue: false`.
- The arithmetic: `limit` is the queue's build-slot limit (GraphQL `maximumEntriesToBuild`, which a ruleset's `max_entries_to_build` must equal when the base has a ruleset queue); `queued` counts every entry already in the queue, whatever its state, as taking a slot ahead of the stack; `free = limit - queued`.
- `stack_merge.py merge` runs the same check after its linearity check on a queue base and refuses `queue-slots-short` (from `slots-short`), `queue-slots-never-fits` (from `slots-never-fits`) or `queue-slots-unreadable` (from `slots-unreadable`) before any request to GitHub. It counts only the layers at or below the top that are not yet merged, and a stack whose layers there are all merged needs no slot. The slot read shares the command's one 420-second budget with the membership, queue and linearity reads.
- A cloud session's proxy refuses GraphQL, so in the cloud the queue read fails, every base reads as having a queue, and `stack_merge.py merge` refuses every stack with an unmerged layer (`queue-slots-unreadable`), a base with no queue included. A cloud advisor hands every stack to a seat that can read GraphQL before `merge-train.md` § Merging a stack item 4 (straightening it first would force-push a stack the cloud merge then refuses); that seat merges with `gh stack merge` after `slots`.
- The recovery recipe for a layer the queue removes is `skills/showrunner/reference/merge-train.md` § Merging a stack, item 9; the hold on a stack that does not fit is item 5.
- Replacement. None: `read` and every existing token are unchanged.

### Break-it: a test kept in a higher stack layer is credited

- When the reviewed PR is a layer of a GitHub stack and a fixed break-it test reads `not-in-head` on the reviewed head, the converge-time kept check (`breakItKept`) now searches the layers above the reviewed one, lowest first. A changed, failing or not-regular test on the reviewed head keeps its row and searches nothing. The search runs only for a PR-mode session whose PR the stack read (`lib/stack_check.py`) places in a stack; a PR that read reports `not-linked` is not a stack and is not searched.
- Each layer is checked out clean in its own detached worktree outside every repository, with the reviewed checkout's installed dependency folders linked in (`node_modules`, and the first folder of a relative `breakItInterpreter` such as `.venv`) through the new guarded helper in `lib/dependency_links.py`, and then run through the same kept check. A layer's commit that is not in the repository is fetched from origin by branch. The worktree is removed afterwards.
- Result in the `breakItKept` row: the first layer that keeps the test turns the row to `outcome: "kept"`, `reason: "in-higher-layer"`, with `stack: {read: "ok", foundIn: {position, pr, branch, commit}, searched: [...]}`. When no layer keeps it the row stays `not-in-head` with `stack: {read: "ok", foundIn: null, searched: [...]}`. When the stack or a layer could not be read the row stays `not-in-head` with `stack: {read: "failed", reason, searched?}`. A row for any other outcome is unchanged and gains no `stack` key.
- Each `stack.searched` entry is `{position, pr, commit, outcome, reason, runOutcome}`. `outcome` is a kept-check outcome, or the new value `not-run`, which appears only here: a needed dependency folder was missing or would not link, so the test was not run. A `not-run` entry also carries `held` (true when the layer holds the exact test), and its `reason` is `dependency-missing:<folder>` or the link helper's `dependency-link-unsafe` or `dependency-link-failed`.
- New `stack.reason` tokens on a failed read: `stack-read-error` (the membership read raised), `stack-unreadable` (it returned a non-object or a malformed membership), `layer-malformed` (a layer entry lacks a full commit id, a safe branch name, or an integer position or number), `layer-head-unreadable` (a layer's commit is absent even after the fetch), `scratch-unresolved` (no scratch folder outside every repository), `layer-checkout-failed` (the layer's worktree would not check out), `layer-search-error` (the search raised), and `layer-read-failed:<reason>` (a layer's git read failed, so no later layer is credited). Any other refusal reason that `stack_check.read_membership` returns, except `not-linked`, is passed through as `stack.reason`. A failed read fails closed: the test stays `not-in-head`.
- A layer that holds the test but fails it, or cannot run it (`not-run` with `held: true`), is not credited. The park text then ends `found in stack layer <position> (PR <number>) but it did not pass there` or `... could not run there`, naming the first such layer. A failed stack read ends the park text with `the stack could not be read: <reason>`. A layer that could not be checked is never reported as holding the test.
- Review record: the `checked` list gains one line per searched row: `kept in stack layer <position> (PR <number>, branch <branch>) at <commit>, not in the reviewed layer's head` for a credit; `the stack could not be read (<reason>); the test reads not-in-head`; `found in stack layer ... but it did not pass there` or `could not run there`; or `stack layer ... could not be checked (<reason>)`.
- `not-in-head` is not new: it was already the `breakItKept` reason for a test absent from the head. `lib/break_it.py` is unchanged in its run rule and still holds no checkout or link code. The dependency-folder link and its names (`DEPENDENCY_DIRS`, `_link_dependencies`, the two `dependency-link-*` reasons) moved from `lib/native_engine.py` to `lib/dependency_links.py`; `native_engine` imports them under the same names, so its `enroll` output is unchanged.
- A caller that matches `breakItKept` rows adds the reason `in-higher-layer` and the `stack` key. A caller that matches the park text or the record's `checked` lines adds the wordings above. A caller that matches layer outcomes adds `not-run`.
- Replacement. None: the check only credits more, and every existing token and row is unchanged.

### Review record: a refutation that rests on a scope ruling is a ruling or a leftover, never shown wrong

- A standing out-of-scope ruling says only that a finding is out of scope; it is no evidence about the code. The verifiers' orders and the rulings block now say so (`rubric/orders/dispatch-verifiers.md`): a REFUTED that rests on a ruling rather than the code names that ruling's key, as listed, in its `reason`.
- At the verifier fold, a REFUTED drop still drops, and its grade is still `{"verdict": "wrong", "reason": ...}`, but it gains the new key `restsOnRuling`, `{"findingKey": <key or null>}`, when the reason or evidence rests on a ruling. The fold recognises that fail-safe: the text names exactly one live standing ruling's key whole (a key is not found inside a longer key); or it quotes, in `"..."`, curly quotes or backticks, at least 12 characters that sit in a live ruling's reason (the mark then has `findingKey: null`); or it uses ruling wording (`ruling`, `rulings`, `ruled`, `scope row`, or `rule` or `rules` after `accepted`, `supplied`, `standing`, `conservative`, `owner`/`owner's` or `advisor`/`advisor's`, up to two words between). Two keys named, or a quoted span that points at a different ruling, give `findingKey: null`. A bare "out of scope" or "not in changed material" is a code refutation and does not match.
- Outcome in the review record: a refuted row whose grade carries `restsOnRuling` (or an older row whose grade reason or refuted reason speaks of a ruling) is never `shown-wrong`. It reads `ruling`, with a copy of the ruling's own `decidedBy` and a reason that begins `refuted only on the out-of-scope ruling on <key> (<ruling reason>; ruled by <who>, <when>); the verifier's reason: ...`, only when the ruling row named by `findingKey` exists, has ruling `out-of-scope`, and holds a `decidedBy` decision (one of the kinds `canon`, `residual`, `sheet-answer`, `owner-ruling`). Otherwise it reads `left-for-owner`, with a reason that begins `refuted only on a scope ruling whose source cannot be followed (<why>)`. The why is `the verifier named no ruling row`, `no out-of-scope ruling is on record for <key>` or `the ruling on <key> cites no decision`.
- Owner-visible consequence: a ruling that carries provenance but no `decidedBy` (an advisor message or a paraphrase) is not a decision on record. A finding refuted on such a ruling used to read `shown-wrong` and ask nothing of the owner. It now reads `left-for-owner`, so it is an owner card or leftover. Expect more owner cards for rulings that only the advisor made. A ruling that cites a decision adds no card.
- Repeats and carried checks follow the same read. A wrong grade resting on a ruling counts as no verdict (`finding_outcomes.counted_verdict`), so a repeat of it is judged as a new finding, and a kept repeat never follows its earlier finding to `fixed` or proves its fix holds on that grade; `repeatOf.kept.verdict` reads null. A carried shown-wrong finding whose wrong grade rested on a ruling moves to `fixed` on a `fixed` carried check even when this session's grade or the earlier record would otherwise bar it, and its reason says `the earlier shown-wrong rested on a scope ruling, not on the code, and the fixed check settles it`. A finding refuted on the code is unchanged.
- A caller that reads a drop's `grade` adds the optional key `restsOnRuling`. A caller that matches finding outcomes sees `ruling` or `left-for-owner` where it saw `shown-wrong` for these rows.
- Replacement. None: the key is additive. The outcome `shown-wrong` is unchanged for a refutation that rests on the code.

### PR sheet: a card that depends on another question is refused

- `python3 -B <plugin root>/lib/pr_sheet.py build` now refuses, with the token `dependent-question`, a card whose option or recommendation text depends on another question. The `index` command is unchanged. The refusal is raised with the existing option-less list-item pointer refusals, so one run lists every problem. Each line reads `dependent-question: <place>: card '<question>' <field> depends on another question ('<matched text>'); a question must be answerable on its own: ask the two as one card whose options name each combination, or hold this card until the other question is ruled and ask it then`. `<place>` is the card's place in the input (for example `collectorItems <n>`, `items <id>`, or `breakdown`), and `<field>` is `option <id>` or `recommendation`.
- Input shape that triggers it: a scan of each card's option labels and consequences, and its recommendation's `text` and `reason`. The card's question and context are never scanned, so they may still say what came before. The scan is best-effort and covers: a choice made on another card or item ("only if you pick b on the other card"); "depending on your answer" or "the ruling ..."; "the same choice as ..."; a collector, decision or list item, or a card or question, named by number; a bare dashed reference such as `1435-1`; "the other card" or "the other question"; and the bare number of another collector item on the same sheet, unless it is written as a PR (`#N`, `PR N`). A card's own collector number is not another question.
- On a card with no options, text that the existing list-item pointer check already refuses is reported by that check alone.
- A sheet author asks the two decisions as one card whose options name each combination, or asks only the first and holds the second until the first is ruled, then asks it on its own. The rule is stated in `skills/showrunner/reference/owner-decisions.md` (§ The per-item spine) and `theme/review-template.md` (§ The items); the template says the rule binds the advisor whether or not the scan catches a wording.
- A caller that matches `pr_sheet.py build` refusals adds `dependent-question`.
- Replacement. None: a sheet that carries no such wording builds as before; there is no flag to turn the check off.

## 0.49.0

### Before you upgrade

Check these in a consuming project when it adopts 0.49.0. Each step names the note it comes from.

- **After switching.** **Nothing is owed.** The wave watch now watches a recorded-terminal local lane again when its builder is running again (a live process resumed on its session id, or a heartbeat stamped after its outcome), where it used to drop the lane for good. See [Wave watch: a resumed local lane is watched again](#wave-watch-a-resumed-local-lane-is-watched-again).
- **After switching.** **Nothing is owed.** An advisor driving a merge train reports a merge done without waiting for the base branch's post-merge run when the branch requires up-to-date pull requests (both protection reads answered, one `true`) and the merged commit's tree equals the tree CI passed on the merged PR's head; the run still runs, and a red one is still a red train. Every other case, a failed protection read and a tree mismatch included, keeps the wait. See [Merge train: no post-merge wait when the merged tree is the tree CI passed](#merge-train-no-post-merge-wait-when-the-merged-tree-is-the-tree-ci-passed).
- **After switching.** **When a `leftover-not-accepted` refusal's missing finding is named only in an acceptance another finding already took (a sub-bullet under a lead-in bullet, say), its detail now says the two share one acceptance and asks for one top-level bullet per finding; the reason and every other detail are unchanged.** Nothing is owed. See [Leftover rule: the refusal names a shared acceptance](#leftover-rule-the-refusal-names-a-shared-acceptance).
- **After switching.** **The leftover rule no longer counts a finding's title word that GitHub runs into the next word through inline markup: an acceptance such as `- F-1 The retry loop never backs off*f*`, which GitHub shows as `offf`, leaves F-1 missing, and `vet_slot.py handback --pr` and a READY `vet_slot.py write` refuse `leftover-not-accepted` until the acceptance is reworded.** Nothing else is owed. See [Leftover rule: a title word glued to inline markup is not that word](#leftover-rule-a-title-word-glued-to-inline-markup-is-not-that-word).
- **After switching.** **A review session no longer withholds its sign-off for a break-it test attached to a finding the loop never sent for fixing (one that ends as a craft call or is left for the owner): that finding's kept-test row reads `not-required`, with its outcome as the reason and `neverSentForFix: true`, and the session can converge.** A finding that was, or should have been, sent for fixing still withholds the sign-off when its test is not kept. Nothing is owed. See [Review: a break-it test on a finding never sent for fixing no longer blocks the sign-off](#review-a-break-it-test-on-a-finding-never-sent-for-fixing-no-longer-blocks-the-sign-off).
- **After switching.** **A review's repository-sweep searchers now run as the plugin agent `superheroes:searcher`, whose grant is only Read, Grep and Glob, so a searcher cannot write, run commands or act on other sessions; its reply is recorded at the payload landing path by the review loop, and a searcher that derails is recorded missing (`sweep-incomplete`), never re-dispatched as a general-purpose subagent. On Codex no searcher runs, as before (`no-searcher-cell`).** Nothing is owed. The first review after adopting that runs a sweep is the agent's first live dispatch; its round record's `sweeps` rows show whether every part answered. See [Review: sweep searchers run as a read-only plugin agent](#review-sweep-searchers-run-as-a-read-only-plugin-agent).
- **After switching.** **A refusal binds the whole build session.** Builders and vets never re-take, in any form, an act a refusal stopped anywhere in the build, unless an entry in `SANCTIONED_RETRIES` (`lib/command_refusals.py`) covers it; the seat that met a refusal keeps the stop rule's own two exceptions, and no other seat inherits them. The one entry is a bite-proof red or green run, opened only by a permission-check or auto-mode-classifier refusal (`refusedBy permission`), never a hook's or the sandbox's, which the orchestrator or a vet may re-run only as that entry says; the PR body (a vet: its receipt) then names the refusal and the re-run. See the note below.
- **After switching.** **Nothing is owed.** Every builder launch composed after the switch carries a new standing ruling, `own-processes-and-paths` (eleven in all), and every implementer order carries the stop-and-delete rule; a lane already running keeps the rulings it was launched with. See [Builders: one stop-and-delete rule](#builders-one-stop-and-delete-rule).
- **After switching.** **The `dispatch-panel` payload gains `ceilings`, and review-code's dispatch recipe passes each seat's `timeout` and `retryTimeout` from it: a test-role seat on a change or slice over 300 countable lines gets up to 1,800 s per attempt (the retry included) instead of 900 s. A panel step pending from before the upgrade, whose payload has no `ceilings`, keeps 900 s. The recipe also looks a slice seat (`test-role:s1`) up in the seat map by its lens.** Nothing is owed. See [Review: the test role's attempt ceiling scales with its slice](#review-the-test-roles-attempt-ceiling-scales-with-its-slice).
- **After switching.** **A register author lists a child that consumes no entry on one `*No-entry children:*` line above the first entry, and `register_check.py check` then passes that child with no quotes and without `--allow-no-required-entries`; a caller that matches an exact result dict adds the `noEntryDeclaration` key, and a caller that matches reasons adds `child-contradicted`.** Nothing is owed by a register with no such child. See [Register check: a child that consumes no entry is declared](#register-check-a-child-that-consumes-no-entry-is-declared).
- **After switching.** **The lane call and the presentation call no longer wait for the owner: the advisor makes both at any hour when it marks an issue build-ready and records each with its reasoning for the owner's veto, and it checks the single reviewer's availability itself at kickoff, resolving upward when none is available: a light call becomes full when an independent full panel can be composed, and parks otherwise.** An advisor that read the old "with the owner present at kickoff" clause as a reason not to launch now launches, and a project that carried a Canon override for this can retire it. A downgrade, every micro change and owner-capability preconditions at dispatch still take the owner's word per change, as does a same-family reviewer. See [Lane calls: made at any hour, recorded for veto](#lane-calls-made-at-any-hour-recorded-for-veto).
- **After switching.** **When a handback rests on an owner acceptance of something the builder could not finish (an uncertified review, a waived check, a park lifted by the owner's word), the advisor writes the PR-body lines recording it and marks the PR ready for review (out of draft), instead of ordering the builder to; the builder posts other body corrections on the issue and the advisor applies them word for word, listed in the vet receipt's new `**Advisor-applied body lines.**` field.** Nothing else is owed: no command, result key or refusal reason changes. See [Vet: the advisor records an owner acceptance in the PR body](#vet-the-advisor-records-an-owner-acceptance-in-the-pr-body).
- **After switching.** **A `review_learning.py tally` answering `no-adoption-day` now also carries a `remedy` key naming the `adopt` command, and a `definition_doc.py mark-superseded` refusing `not-delivered` now carries a `detail` pointing to the amendment path; a caller matching an exact result dict adds them.** Nothing else is owed. See [Five doctrine and message fixes from a field report](#five-doctrine-and-message-fixes-from-a-field-report).
- **After switching.** **Nothing is owed.** The guardian's duplication lens now reads jscpd's report from the file jscpd writes into a temporary directory the lens creates and removes, instead of from jscpd's standard output, so a very large tree whose report passed the 32 MB output cap (the lens degraded `truncated-output`) gets a duplication reading again. The file read has its own bound, 256 MB (`MAX_REPORT_FILE_BYTES` in `lib/guardian_lens_duplication.py`); a larger report degrades with a reason naming `report-too-large`, and a run in which jscpd writes no report file degrades naming the missing file, never a zero reading. No command, digest key or result key changes. See [Guardian: the duplication lens reads jscpd's report from a file](#guardian-the-duplication-lens-reads-jscpds-report-from-a-file).
- **After switching.** **`cloud_relay.py check` now also reads a relayed message delivered when the relay's own record shows no send but the pointer comment still matches the composed text and the message's own lane posted a builder note, or edited its progress comment to a working phase, on its issue after that comment; the result says `basis: "comment-and-activity"`.** Nothing is owed. See [Relay check: a matching comment and later lane activity read delivered](#relay-check-a-matching-comment-and-later-lane-activity-read-delivered).
- **After switching.** **The launcher now refuses a workhorse premise that continues an existing pull request's branch without the adoption pair (`premise-continues-pr-without-adoption`, with `continuedPulls` and `remedy`), and refuses `premise-continues-pr-unread` (with `failedRead` and `remedy`) when a github.com origin's open pull requests cannot be read.** An advisor adds `adoptsBranch`/`adoptsHead` to every leg that continues an existing pull request's branch, locally or cloud-built. A launch whose surfaces name no open pull request's branch passes the check, but the launcher still reads a github.com origin's open pull requests for it, so a failed read refuses it too. See [Launcher: a leg that continues a pull request's branch carries the adoption pair](#launcher-a-leg-that-continues-a-pull-requests-branch-carries-the-adoption-pair).
- **After switching.** **Nothing is owed.** A finding left for the owner only because it was open when its review loop ended now counts as open for repeat matching: its repeats go to the fix or become their own finding, where they used to be kept with it. The record marks such a finding `openAtLoopEnd`; records written before the change read as before. See [Repeats: a finding open when its loop ended counts as open](#repeats-a-finding-open-when-its-loop-ended-counts-as-open).
- **After switching.** **The fix auditor may answer `testWouldFail` with a fourth answer, `worthless-test-removed`, and a fix audit run opened before switching forfeits at collection.** It clears a fix that only removes test lines a worthless-test finding cites, in a Python, JavaScript or TypeScript test file, when every removed line is tied to a cited test (a cited line, a blank line, a line in a test whose opening is cited, or a line outside every test in a stretch holding a cited line) and the cited files are unchanged since the finding was raised. A native fix-audit run (`dispatch-audits`) opened before you switched saved a schema without the new answer; admitted after the switch it forfeits `native-schema-unreadable`. Re-dispatch that audit. A test-role finding cites the line it is about as `file:line`, on a line the change touched, and names the opening of each test that should go as a `kindOfMistake` place. See [Review: a fix that only removes worthless test lines clears its audit](#review-a-fix-that-only-removes-worthless-test-lines-clears-its-audit).
- **After switching.** **Nothing is owed.** An abandoned review session's record now lists every planned seat that produced no result (a seat whose every attempt forfeited included) under `missingReviews`, each entry with a `reason`, and its test-lens line reads "did not run" when that seat is the test role; an owner go-ahead attaches to the entry as to any missing review. See [Review record: an abandoned session lists its seats that produced no result](#review-record-an-abandoned-session-lists-its-seats-that-produced-no-result).
- **After switching.** **Nothing is owed.** The findings schema now lists a kind of mistake's `searchDescription` keys as `examples`, `kind`, `looksLike` (all still required), the order measured to stop codex review seats streaming whitespace instead of answering. See [Review: codex seats get the findings schema in the order that stops the whitespace stall](#review-codex-seats-get-the-findings-schema-in-the-order-that-stops-the-whitespace-stall).
- **After switching.** **Nothing is owed.** `vet_slot.py write` no longer refuses a PR body that opens with a table of badge images: an image description that provably closes on its own line no longer makes later lines unsure, and a code fence's info string now reads as not shown. See [Vet slot: a badge-image table no longer blocks the write](#vet-slot-a-badge-image-table-no-longer-blocks-the-write).
- **After switching.** **The plugin's GitHub writers refuse a bare at-sign mention.** `cloud_builder.py post|edit|note|progress|terminal`, `cloud_relay` compose, `pr_body_stage.py publish` and `vet_slot.py` refuse text carrying an at-sign GitHub reads as a login (outside code), the other writers with `bare-mention` and `vet_slot.py` with `write-failed` (detail opening `bare-mention:`), and `pr_comment.py upsert` wraps one in a code span. Record shapes write ordinals as `vet 893` and `collector 574`. The guard's `check` and `bare_mentions` entries are `{"line", "mention"}`, and a doubt about whether an at-sign sits in code (a backtick pair that one reading of the text makes a span and another does not, a fence inside a list) reports it, so the writers refuse such text with the remedy and `wrap` code-spans it. Nothing else is owed. See [Writers: no bare at-sign mentions](#writers-no-bare-at-sign-mentions).
- **After switching.** **Nothing is owed.** Every implementer order, every native engine order, every shell-capable plugin agent and the covenant now carry `PLAIN_COMMAND_RULE` (`lib/command_refusals.py`): one plain command per call; multi-step work, file content and inline program code (a heredoc, `python3 -B -c`, `node -e`, `bash -c`) go in a file written with the file-write tool and run or read by one plain call; no chain with `;`, `&&` or `||` and no pipe into a loop. A delete, an install, a network call or a push never moves into a script to get past a rule. An advisor writing a brief by hand for a helper carries the rule. A lane already running keeps the order it was launched with. See [Plain commands: every seat writes its shell commands in plain form](#plain-commands-every-seat-writes-its-shell-commands-in-plain-form).

### Launcher: a leg that continues a pull request's branch carries the adoption pair

- A workhorse premise continues an existing pull request's branch when it carries `adopts`, or when a `surfaces` entry names an open pull request's head branch by explicit wording: `origin/<branch>`, `branch:<branch>`, `remotes/origin/<branch>`, `refs/remotes/origin/<branch>`, `refs/heads/<branch>`, the word `branch` beside the name, `#N's branch`, or `branch of PR #N`. A bare path such as `docs` never names one, even when an open branch is spelled the same. The branch is matched as the whole name GitHub returned (so `+`, `@` or `=` in it count), and a colon, comma, closing period or bracket after it does not hide it. A pull request is the repository's own when its head and base repository ids match, so an origin that still names a renamed repository keeps its pull requests; a row with no ids whose head repository is not the origin's refuses unread. The word `branch` counts only outside the matched name, so `docs/branch` alone is a bare path. When a named branch is one `valid_adopts_branch` refuses, the refusal's `remedy` states the adoptable-name rule and, since a pull request's head branch cannot be changed, says to push the head under an adoptable name and open a pull request from it in place of the old one.
- A premise carrying both `adoptsBranch` and `adoptsHead` and a detective charter are exempt on both paths. A non-GitHub or local origin (an origin on `www.github.com` or `ssh.github.com` is read like `github.com`; an SSH host alias such as `git@github-work:o/r.git` is skipped, since its host cannot be decided without reading ssh config), the layer below of a stack layer (its open pull request's head is the `baseCommit`) and a pull request headed in a fork are exempt on the surface path only, so `adopts` without the pair always refuses, with no read; its `remedy` says how to read the branch and head.
- The read fails closed: an origin git cannot read (including a `git remote get-url origin` that fails for any reason other than "no such remote", which alone is a skip), a GitHub origin that is not exactly `owner/repo`, a `gh` that cannot run or exits non-zero, an answer that is not a list, a malformed row, or ten full pages of 100 refuse `premise-continues-pr-unread`, and `failedRead` names the step.
- The read is pinned to github.com with `gh api --hostname github.com`, so a `GH_HOST` set to another host cannot redirect it.

### Writers: no bare at-sign mentions

GitHub notifies whoever a login after an at-sign names, numeric logins included, and the plugin's own record shapes used to put an at-sign before collector ordinals.
Every plugin writer of GitHub text now refuses such text, the writers with `bare-mention` and a remedy and `vet_slot.py` with `write-failed` and a detail opening `bare-mention:`, or wraps the token in a code span (`pr_comment.py upsert`, the review record's prose summary).
The one rule lives in `plugins/superheroes/lib/mention_guard.py`: `python3 -B mention_guard.py check --file <file>` prints the verdict (exit 1 on `bare-mention`), and `python3 -B mention_guard.py wrap` reads stdin and writes the text with each bare mention in a code span.
The `check` and `bare_mentions` entries are `{"line": <int>, "mention": "@login"}`; a caller that read the entry's earlier key renames it.
The guard reports a mention unless every reasonable reading agrees it is not one: a doubt about whether a token is code reports it. An at-sign written as an HTML character code (decimal 64, hex 40, or the name `commat`) before a login is reported too.
A fenced block masks its lines only when its opener (and its closer, when it has one) is at column 0, and an unterminated column-0 fence masks to the end; an indented opener masks nothing and consumes its own closer, so that closer opens no fence. An inline code span masks only when its own line, its paragraph and, on a table row, its cell all pair it as code, and no span after an HTML tag start (escaped-looking or not) that is not certainly closed masks; once a comment, instruction or declaration block stays open past its line, no fence masks.
Fence and raw-HTML context are read in one pass: a fence-shaped line inside raw HTML opens no fence, a `pre`, `script`, `style` or `textarea` block runs to any of those closing tags, and tag patterns fold case over ASCII only.
No link destination or angle-bracket address masks anything; only a bare `http` or `https` URL with a host (an ASCII letter or digit right after `://`, then only letters, digits, dots and hyphens, Unicode word and space boundaries) whose path does not run into a backtick, pipe or square bracket masks, and on a raw HTML line only a `<code>` element holding no quote, on a line holding no `<!`, masks. Nothing else is skipped.

### Plain commands: every seat writes its shell commands in plain form

A chained, looping or variable-dependent shell command, and a single command carrying a heredoc or inline program code with braces and quotes, cannot be pre-approved, so Claude Code holds it for approval even in auto mode, and an unattended seat stalls on it for hours.
The one rule lives in `PLAIN_COMMAND_RULE` in `plugins/superheroes/lib/command_refusals.py`. Both implementer order surfaces append it from there; the implementer, check-runner, vet-drafter and pilot agents carry a short form, and a census test fails when a Bash-granted agent lacks it; the covenant carries a one-line form, so every superheroes session and every helper it briefs is bound.
It loosens nothing: the delete rule, the stop-and-delete rule and the stop rule's exceptions are unchanged, and where the file-write rule binds a seat, a file that rule sends to the file tools is never written by a script. A seat with no file-write tool (the check-runner) runs only single plain commands and leaves any script to the seat that dispatched it.
A project's own allow rules can still hold a plain `bash <path>` call for approval; the stop rule's one plain re-issue still applies, and a seat parks rather than improvises.

### Five doctrine and message fixes from a field report

- `skills/workhorse/reference/handback.md` § The size tripwire row: the row's count is `tripwireCount`, never `barCount`.
- `skills/showrunner/reference/routing.md` § The premises of an order bind you: an order for a headless builder never carries a wait-for-a-later-message step; the condition goes in the issue body and the builder parks.
- `rubric/launch-doctrine.md` § Sweep for unpushed work before adopting: after a usage limit kills local builders, each dead worktree's uncommitted files become a disclosed work-in-progress commit, pushed and named by sha, and the dead worktree is removed before the relaunch.
- `skills/showrunner/reference/owner-decisions.md` § The two revisit checks at the pass, and `lib/review_learning.py tally`: `no-adoption-day` names its remedy (`remedy`).
- `lib/definition_doc.py mark-superseded`: the `not-delivered` refusal's `detail` says an approved spec not yet delivered is amended in place (`skills/showrunner/reference/amendments.md`).

### Repeats: a finding open when its loop ended counts as open

- When a review loop ends (a halt, the round cap, or converged with the finding unfixed), a finding settled `left-for-owner` only because it was still open now carries `openAtLoopEnd: true` on its ledger row and on its review-record finding.
- A new finding that repeats it, named by the synthesis judge or matched by exact identity, is read as a repeat of an open finding: it goes to the fix or becomes its own finding. It is no longer kept with the earlier outcome.
- A deliberate deferral (out of scope, a cited or pending owner ruling, author-justified) is never marked and keeps its earlier outcome. A record written before this change has no marker and reads as before.
- The record writer refuses an `openAtLoopEnd` that is not `true`, or that sits on a finding with another outcome or a cited decision, and drops it from a finding a later check moved.

### Merge train: no post-merge wait when the merged tree is the tree CI passed

- `skills/showrunner/reference/merge-train.md` § A merge train's "green" gains a paragraph, "When a merge is reported done without waiting". Where the base branch requires pull requests to be up to date (one of the section's two protection reads reports `true` and neither read failed; the classic read's 404 "Branch not protected" is an answer, any other failure is not) and `git rev-parse --verify <sha>^{tree}` prints the same tree for the merged commit and for the merged PR's head whose green the merge relied on (a stack: its top layer's head), the advisor reports the merge done and goes on without waiting for the post-merge run. The run still runs; a red one is still a red train, fixed by the same recipe, and the advisor reads its result at its next pass. A merge through a merge queue keeps the wait.
- A failed protection read, which still counts as requiring up-to-date PRs when bringing PRs current, keeps the wait here; so do no up-to-date requirement, a failing `rev-parse`, and two different trees.
- Showrunner duty 6's sentence "A merge train's "green" includes post-merge `main` CI" names the exception in one clause and points at that section; § Merging a stack item 7 points at it too.

### Leftover rule: the refusal names a shared acceptance

The `leftover-not-accepted` detail from `vet_slot.py handback --pr` and a READY `vet_slot.py write` now names a missing finding whose id and title sit in an acceptance already given to another finding as sharing one acceptance with that finding and adds that each finding left for the owner gets its own top-level bullet, while a missing finding named nowhere keeps today's wording and the one-to-one rule and the item grouping are unchanged.

### Leftover rule: a title word glued to inline markup is not that word

- **The rule.** A title word counts only where GitHub shows a word break after it, so a word whose end runs into emphasis, strikethrough, a code span, an inline link or an HTML tag with no break (`off*f*`, ``off`f` ``, `off[f](url)`, `off<b>f</b>`, each shown `offf`) is not that word.
- **Why.** The title was compared by its words with every non-word character read as a space, so `off*f*` read as `off f`, and the title counted although GitHub shows `offf`.
- **What changes.** Fewer acceptances count, never more. The rule reads the acceptance and the record title alike, so a title written with glued markup still matches a verbatim copy. A word glued only at its start (`x*The*`) is unchanged. Emphasis pairing is approximated (flanking, and a partner run on the other side), so a literal `*` or `~` that has a partner can refuse an acceptance GitHub would show with a break. Reword the acceptance: a space after the title's last word always counts. Text on a fenced line is read with no markup, as GitHub shows it; a fence opened on an item's own marker line counts as one only after `-`, `*`, `+` or `1.`, so a genuine fence after a marker such as `2.` still refuses.
- **Replacement.** None: no command, result key or refusal reason changes.

### Review: a break-it test on a finding never sent for fixing no longer blocks the sign-off

- **The rule.** The converge check reads each attached break-it test's kept-test disposition. A finding the loop never sent for fixing, because it ends as a craft call or is left for the owner (no fix history, not queued, not blocking, not merged into another finding, carrying content, and no ruling on it), now gets a row with `outcome: "not-required"`, its outcome as `reason`, and `neverSentForFix: true`, so it no longer counts as unresolved.
- **Why.** Such a finding has no fix to keep a test for, yet its missing disposition read as `unresolved: no-disposition`, so every session with a Minor finding carrying a break-it test ended `cannot-certify` whatever the code did.
- **What does not change.** A finding that was, or should have been, sent for fixing and has no disposition still withholds the sign-off; a dropped test on a fixed finding is still caught.
- **Replacement.** None: the row is new, and no refusal reason or result key is removed.

### Review: sweep searchers run as a read-only plugin agent

- **The rule.** `dispatch-sweep` searchers are dispatched as the plugin agent `superheroes:searcher` (`agents/searcher.md`, `tools: Read, Grep, Glob`), registered in both host tool maps. `auto-fix-loop.md` § Dispatching searchers and the `round-driver.md` `dispatch-sweep` row name it, and no searcher dispatch path uses a general-purpose subagent.
- **Why.** Searchers were host subagents no plugin agent defined, so they inherited the build session's whole grant, session tools included, and reviews caught them listing, messaging and archiving other sessions.
- **What a consumer sees.** The host-seat sweep order tells the searcher to reply with its payload and write no file; the review loop writes the reply to the payload landing path, so the payload shape and the fold are unchanged. A searcher that derails is recorded missing and the sweep disclosed `sweep-incomplete`. The engine channel is unchanged, and Codex still records `no-searcher-cell`.
- **Replacement.** None: no command, result key or refusal reason changes.

### Refusals: a refusal binds the whole build session

- `lib/command_refusals.py` gains `SANCTIONED_RETRIES`, the one list of sanctioned retry exceptions (each entry: `act`, `who`, `conditions`, `disclosure`), `SESSION_RULE` (the rule rendered from the list by its renderer) and `compose_order_text()`. `ORDER_TEXT` is now `compose_order_text(SANCTIONED_RETRIES)`: the stop rule, then the session rule, then the refusal meaning and the entry shape. Every implementer order carries it, so a new entry reaches every order with no other edit.
- The session rule: no seat, the orchestrator and a vet included, takes a refused act in any form or hands it to another seat, unless an entry covers it; the stop rule's two exceptions stay the refusing seat's own. An uncovered refused act stays a stop, and the claim it would have proved goes back UNVERIFIED. A new entry needs the owner's word with its field sightings.
- `refusals_fault` and the refusals entry shape are unchanged.

### Wave watch: a resumed local lane is watched again

- **The rule.** A started, outcome-terminal local lane that was not relaunched is watched like a live local lane once, after its basis (its outcome or newest amendment), a live process runs on its recorded session id or a heartbeat is stamped. The pid recorded before the resume never fires `builder-exited`, and a heartbeat from before the outcome never fires `lane-terminal` or `lane-blocked` again.
- **What it reads.** One `ps` listing per lane per tick for the process signal (a failed listing records `pid-probe-uncertain`). The watch makes no comment read for a finished local lane.
- **Within one loop.** A resumed process the loop has seen is remembered for the rest of the loop, so its exit fires `builder-exited`; a one-shot `run` remembers nothing between calls.
- **Replacement.** None: no command, result key or reason is added or removed, and a local lane has no `cloudLanes` entry.

### Builders: one stop-and-delete rule

- **Stop only what you started; delete only what you created.** `STOP_AND_DELETE_RULE` in `lib/command_refusals.py` is the one home of the rule: stop a process only by its PID and only when you started it, never by name or pattern, and delete only a path you created in this session or one your task names, never by a name pattern or glob over a directory you did not create. It rides every `dispatch-write` order (`WRITE_DISPATCH_PROCESS_RULE` is that constant), the native implementer preamble, `agents/implementer.md`, review-code's fix step and setup recipes, and every builder launch prompt as a new standing ruling, `own-processes-and-paths` (eleven in all).

### Review: the test role's attempt ceiling scales with its slice

- **The rule.** `round_phases.seat_ceiling(seat_key, lines)` gives a test-role seat 900 s up to 300 countable lines, then 1.5 s for each line past 300, at most 1,800 s (820 lines: 1,680 s). Every other lens, and a test role whose size is unknown, keeps 900 s.
- **Why.** A test-role retry after a silence-watchdog cut ended at its 900 s ceiling with no answer, after working, then going quiet; a retry measured on the same model answered after 803 s, following a 601 s quiet stretch, so a retry on a large change needs room beyond 900 s; and a consuming project's change of about 1,400 lines needed 1,800 s.
- **What changes.** The `dispatch-panel` payload carries `ceilings`, one `{lines, timeout, retryTimeout}` row per seat in `dimensions`; a slice seat's `lines` are its slice's weight, any other seat's the change's countable lines. The recipe in `skills/review-code/reference/auto-fix-loop.md` passes the row as the seat's `--timeout` and `--retry-timeout`, so the attempt after a silence-watchdog cut runs with the same ceiling. A `dispatch-panel` payload that has `ceilings` but no row for a seat stops the recipe for that seat (exit 1); one with no `ceilings` key (a step pending from before the upgrade) and every other phase keep 900 s. The recipe looks a slice seat up in the seat map by its lens, and `engine-launching` journal records of a run-child attempt gain a `timeout` key.
- **Replacement.** None: no command, flag or refusal reason is removed.

### Register check: a child that consumes no entry is declared

- **The line.** A register may carry one line, exactly `*No-entry children:* <list>` (for example `*No-entry children:* C7, the background child.`), outside any code fence and above the first entry header. The list is comma-separated, each token trimmed, one trailing `.` allowed. A child is declared when `--child` equals a token exactly, so `C1` never declares `C10`.
- **What a declared child gets.** `pass` with `requiredEntries: []` and no quotes, without `--allow-no-required-entries`. A quoted block in its body is still compared exactly (`text-drift`, `unknown-entry`). A child that is neither declared nor named on a `*Consumers:*` line is still `undecided` / `child-unrecognized`.
- **Fail-closed.** A line that looks like the declaration but is not valid (a damaged label, a second one, one below the first entry header, an empty list or token, a token with `(`, `)`, `;`, `*` or a backtick) makes the register `undecided` / `register-malformed` for every child. A child both declared and named on a `*Consumers:*` line is `undecided` / `child-contradicted`.
- **New result key.** Every result carries `noEntryDeclaration`: `{"line", "children", "childDeclared"}` when the register parsed and carries a declaration (pass, fail, `child-unrecognized`, `child-contradicted`), else `null`. The schema stays `register-check/1`.
- **Replacement.** For a child that consumes no entry, declare it on the line instead of passing `--allow-no-required-entries`; the flag still works as before.

### Lane calls: made at any hour, recorded for veto

- `skills/showrunner/SKILL.md` duty 3 drops "with the owner present at kickoff": the advisor calls the lane and the presentation when it marks an issue build-ready, at any hour, attended or not, and records both for the owner's veto. A new sentence names what still takes the owner's word per change around the lane call (a downgrade, every micro change, owner-capability preconditions at dispatch) and keeps the same-family reviewer's own owner word separate; none of them holds a lane call for the owner.
- "Check the single reviewer's availability while the owner is present" becomes the advisor's own check at kickoff; with no reviewer outside the makers' families the change resolves upward (a light call becomes full when an independent full panel can be composed, and parks otherwise), never a wait for the owner.
- `rubric/review-discipline.md` § The spine and the first single-reviewer loss event, `skills/workhorse/SKILL.md` § Build lanes, `skills/workhorse/reference/excuses.md` and `skills/showrunner/reference/routing.md` say the same.

### Vet: the advisor records an owner acceptance in the PR body

- `skills/showrunner/reference/vet-receipt.md` gains § Recording an owner acceptance — the advisor writes it, and a triggered-fields row that raises its `**Advisor-applied body lines.**` field. A builder ordered to write those lines was refused twice by its own permission check, which read the edit as merging without review.
- `skills/showrunner/reference/orchestration.md`'s fix-order paragraph, `skills/showrunner/reference/wave-watch.md` § Answering a builder note (an answer to a park the owner's word lifted), `skills/showrunner/reference/vetting.md`'s slot section and `skills/workhorse/reference/handback.md` § The advisor-vet slot point at it.
- **Replacement.** None: no command, result key or refusal reason changes.

### Relay check: a matching comment and later lane activity read delivered

- **The rule.** `cloud_relay.py check` reads a pointer message delivered on a second basis when the relay's leg reads `relay-silent` (not `account-limited`), the pointer comment read back matches the composed body byte for byte, and the message's own lane (the one cloud launch whose session name is the message's session, read from the launch ledger) shows builder activity on its issue after the comment was created: a builder note created after it, or the lane's progress comment, created at or before it, edited after it to a phase that does not read parked, stopped or handed back. Nothing else counts, and a successor lane's comments are not this lane's.
- **New keys.** A delivered result carries `basis` (`relay-report`, the usual one, or `comment-and-activity`); on the new basis it also carries `activity` (`kind`, `commentId`, `at`) and `failedParts` is `[]`. A `relay-silent` result for a pointer message carries `activityLeg` (`none`, `unreadable`, `unattributable` or `not-read`) and `missingLegs` (`relay-report`, `comment-match`, `later-activity`, in that order). The saved decision gains `basis`.
- **What stays `relay-silent`.** An altered, missing or unreadable comment (no activity is read), no activity, a comment list that could not be read, a session with no single cloud launch, a launch ledger that could not be read, a pointer comment on another issue than the lane's, and a pointer comment whose creation time could not be read.
- **Replacement.** None: the keys are additive and no command, reason or refusal changes.

### Guardian: the duplication lens reads jscpd's report from a file

- **The rule.** `lib/guardian_lens_duplication.py` has jscpd's JSON reporter write its report into a temporary directory the lens creates and removes, and reads the report from that file, so a very large tree's report is no longer cut off by the collector's 32 MB standard-output cap (`guardian_tools.MAX_OUTPUT_BYTES`), which used to degrade the lens with `truncated-output`.
- **Bounds.** The file read is bounded by `MAX_REPORT_FILE_BYTES` (256 MB); a larger report degrades with a reason naming `report-too-large`. A run in which jscpd writes no report file degrades naming the missing file, never a zero reading; only the injected test seam's conformance payloads are still read from standard output.
- **Replacement.** None: no command, digest key or result key changes.

### Review: a fix that only removes worthless test lines clears its audit

- **A new `testWouldFail` answer.** `checks.testWouldFail` of a fix audit result may now answer `worthless-test-removed` beside `yes`, `no` and `review-guarded`. It clears the fix (ruling `discharged` or `discharged-but-new-issue`, with `right` and `brokeNothing` still `yes`) only when the driver's own data shows all of this (C1 to C10): the fix attempt changed test files only; the driver's removal record (below) names exactly those files, shows no line added in any of them and at least one line removed from each; the target finding is a Test finding labelled `wording-pin`, `duplicate-test`, `mock-echo` or `cannot-fail` (matched after ignoring case and punctuation) with a usable body; one of the lines the finding cites (its own `file:line` or a place its kind of mistake names) lies inside a removed range; every removed line outside every test span that is neither cited nor blank lies in a removed range holding a line cited by that finding or by a sibling in the same fix batch that is itself such a finding and whose own citation is fresh (C7); every changed file is in a language whose test openings the driver reads (C8); every removed line inside a test span that is neither cited nor blank has an innermost span (the containing span with the greatest start) opening on a line that finding or such a fresh sibling cites (C9); and the target's `citationFresh` is true (C10). The fold judges that from the target, never from anything the auditor wrote. Anything else with the answer folds `not-discharged` with reason `audit check failed: testWouldFail: worthless-test-removed clears only a fix that removes test lines a worthless-test finding cites; <condition>: <detail>`, the condition being the first of C1 to C10 that failed. `right` and `brokeNothing` do not accept it: a result that gives it there is refused as malformed.
- **Every removed line is tied to a cited test.** A removed line must be a cited line, a blank line, a line inside a test whose innermost span opens on a cited line, or a line outside every test in a removed stretch that holds a cited line. A test's span runs from its opening, with a decorator run directly above it, to the line before the next line indented no deeper. It lets go a cited test with its decorators, blank lines, only the cited line from inside a test, a cited inner test from inside an uncited `describe`, and a stretch outside every test, such as a helper, when that stretch holds a cited line. It refuses the tail or other lines of an uncited test, the `beforeEach` or class-level fixture of an uncited `describe` or `class Test...`, and an uncited `specify` (C7, C9). A finding that flags several tests names each opening as a `kindOfMistake` place (`agents/test-role.md`).
- **Supported languages.** The driver reads test openings from Python files (`.py`: a `def test...` or `async def test...` line, or a `class Test...` line) and JavaScript and TypeScript files (`.js`, `.jsx`, `.mjs`, `.cjs`, `.ts`, `.tsx`, `.mts`, `.cts`: a line that starts an `it`, `test`, `describe`, `specify`, `context` or `suite` call, in its skipped `x` or focused `f` form too, with or without a modifier such as `.only` or `.each`, called directly or through a tagged-template table). A fix that changes a test file in any other language is refused (C8): the answer clears nothing there. The reader matches lines, not syntax, so a line inside a string or comment that looks like an opening, a member call on one of those six names that opens a block (such as `context.save(() => {`), or a nested `def test_...` inside a test counts as an opening. When that line is uncited, the lines under it refuse; when a finding cites it, every line indented under it is tied to that citation and clears on the auditor's `right` and `brokeNothing` answers alone. In the realistic case that is a cited block whose assertions never run, deleted as a whole. A test the reader does not recognise (for example a unittest class not named `Test...`, or a runner call outside these names such as `QUnit.test(` or `Deno.test(`) is read as lines outside every test, so its lines clear by the stretch rule beside a cited test, and are still audited for `right` and `brokeNothing`.
- **Cited lines must not have moved.** A finding's cited line number is read at the head the finding was raised on (a round-1 finding: the session-setup head; a later one: the previous round's fix-fold head). The clearance needs the files the target's own cited lines sit in to be unchanged between that head and the head the fix started from (C10, driver field `citationFresh`); a target citing no file, a head that does not resolve, a git failure and a finding carried over from an earlier session all read not fresh. A sibling's citation counts only when it too is fresh: the driver judges each sibling in the fix batch the same way and puts the answer on its `batchFindings` entry as `citationFresh` (without `citationCheck`), and a sibling's cited lines tie a removed range (C7) or open a test (C9) only when that sibling is itself such a finding and its `citationFresh` is exactly true. A stale, missing or non-boolean value lends nothing.
- **Ranges stay separate.** The removal record is now diffed with `--inter-hunk-context=0`, so two deleted stretches with an unchanged line between them stay two ranges even when a project sets `diff.interHunkContext`; before, such a setting could merge them into one range that a single cited line tied.
- **New target fields.** Every audit target carries `fixerRemoval`, built by the driver from a plain diff of the fix attempt's first start head to the audited head: per changed file, the reviewed-head line ranges the fix removed, whether it added anything, `testOpenings` (the lines where that file at the start head opens a test, `null` for a language the driver does not read), `testSpans` (`[[start, opening, end], ...]`, one span per opening, `null` with `testOpenings`) and `blankLines` (the blank lines inside the removed ranges). Every target also carries `citationFresh` and `citationCheck` (the raised head, the base and the files compared). A record the driver cannot read (a binary file, a renamed or quoted path, a missing head, a base file that cannot be read as UTF-8, a finding carried over from an earlier session) says `unreadable` and clears nothing.
- **Two new fold lists and an entry field.** The audit outcome gains `testRemovalCleared` (ids cleared on the new answer; the audit entry also records `testRemoval: {answer, why, evidence}`, the evidence naming the finding, its smell, the removed ranges, the cited lines and the test openings inside the removed ranges) and `testRemovalRefused` (ids whose answer was refused; they are also in `notDischarged`). A caller that reads the outcome by key needs no change; the keys are new.
- **The review record.** A finding cleared this way reads `fixed and audited in round N; cleared as the removal of a worthless test: <smell> finding <id>, removed <file> lines <start>-<end>`.
- **The schema.** The strict-mode schema a native fix-audit run declares now lists `worthless-test-removed` in the `testWouldFail` answer enum only. A native fix-audit run opened before switching saved the old schema, so a result admitted after the switch forfeits `native-schema-unreadable` at collection. Re-dispatch that audit.
- **Disclosure: editing in place.** A fix that edits a test line (loosens an assertion in place, for example) is audited exactly as before and still cannot clear on this answer: a loosened and a tightened assertion look the same in a diff. The build can delete the worthless assertion instead.
- **Disclosure: a removal that strengthens.** A fix that strengthens something by removal alone (for example deleting a skip mark a finding cites) still clears on this answer, but only when its removed lines contain a line the finding cites, every removed line is tied to a cited test, and the cited files are unchanged since the finding was raised. It is still audited for `right` and `brokeNothing`.
- **Disclosure: the span reader reads indentation.** A test's span is read from indentation alone, so code whose indentation does not follow its nesting is read by its indentation. A line read into an uncited test refuses. A line indented shallower than its own test (for example a multi-line string's text at the left margin) ends that test's span early, and the lines after it are then judged as lines outside every test: they clear when their removed stretch holds a cited line, so the tail of an uncited test with such a line can be deleted beside a cited one. It is still audited for `right` and `brokeNothing`.
- **Disclosure: citing touched lines.** A test-role finding cites the line it is about, on a line the change touched, and names the opening of a test that should go as a `kindOfMistake` place. A place on a line the change did not touch is dropped when the review is compiled, so a whole-test deletion of a test whose opening the change did not touch is refused and audited as an ordinary fix. Deleting only the cited lines still clears.
- **Unchanged.** A fix that touches code, adds a line to a test, or answers `yes` or `no` is judged exactly as before, and so is the `review-guarded` path.

### Review record: an abandoned session lists its seats that produced no result

- An abandoned session's account (`review_record_session.py write --abandoned`) now lists every planned seat that produced no result as a reviewer that did not run, carrying the new account key `noResult` (a reason from `review_record.NO_RESULT_REASONS`); the account refuses `noResult` on any account that is not abandoned and on any row that is not a planned, not-run one.
- The record lists each such seat under `missingReviews` with a `reason` (an entry of a record that was not abandoned is still `{"name", "goAhead"}`), and its `whatIsMissing` line reads `<name> did not run (<reason>; the review session was abandoned before this seat produced a result)`. A seat whose result landed is not listed, and a pending roster that cannot be derived refuses `review-session-unreadable`.
- A panel lens the seat map left unfilled is listed once, by its lens name, whether or not the round was sliced, so one go-ahead for that name covers it; a filled lens's slice seat that produced no result is still listed by its own slice name.
- A session that ended writes the account and record it wrote before.

### Review: codex seats get the findings schema in the order that stops the whitespace stall

- **The change.** In `lib/review_findings_schema.py` and `lib/schemas/review-findings.schema.json`, a finding's `searchDescription` object lists its properties, and its `required` list, as `examples`, `kind`, `looksLike` (before: `kind`, `looksLike`, `examples`). All three stay required, and no answer rule changes.
- **Why.** Under `--output-schema`, a codex seat could stream whitespace without end at the forced step from the long `looksLike` string to the required `examples`. With `examples` first, the investigation behind this change measured 0 stalls in 18 runs, against 11 in 20 before.
- **Unchanged.** The other places where long text is followed by a required key are not reordered; a stalled seat is still recorded as missing.
- **Replacement.** None.

### Vet slot: a badge-image table no longer blocks the write

- **Images.** `lib/md_hidden.py` still treats an image description that may close on a later line as unsure, except when the first `]` after `![` lies on the same line and the text between holds none of `[`, a backtick, `<` or a backslash. Then the description provably closes there, and later lines are read normally. A PR body that opens with a table of badge images no longer makes every later line unsure, so `vet_slot.py write` stops refusing it.
- **Fence info strings.** The text after a code fence's opening backticks or tildes reads as not shown, since GitHub shows it only as an attribute. A reader that blanks unshown lines keeps the fence run itself, so the fence still pairs with its closer.
- **Unchanged.** An image whose description holds one of those four characters, or closes on a later line, is still unsure.
- **Replacement.** None: no command, refusal or result key changes.

## 0.48.0

### Before you upgrade

Check these in a consuming project when it adopts 0.48.0. Each step names the note it comes from.

- **After switching.** **Plugin writes to GitHub are read back, and their results and the review record carry new transit keys; a caller matching an exact result dict adds them, and a cloud builder runs the new `cloud_builder.py readback` verb after a write through its own GitHub tools.** Nothing else is owed. See [Cloud: text changed in transit is flagged](#cloud-text-changed-in-transit-is-flagged).
- **After switching.** **A returning round's scoped finder now sees the session's focus notes (`--focus`), so a fix order passed as focus notes reaches it; every other order emitted while notes are set is disclosed as `focusNotesNotCarried` on the round and a `focus-notes-not-carried` line in the receipt's `degraded` list.** Nothing is owed: no command, result key or reason is removed. See [Review: focus notes reach the scoped finder](#review-focus-notes-reach-the-scoped-finder).
- **After switching.** **`vet_slot.py handback --pr` refuses three new reasons, `calibration-disclosure-contradicted`, `calibration-disclosure-unknown-seat` and `calibration-disclosure-unmarked`; a caller matching on reasons adds them. A build discloses a seat's missing calibration only with the marker `` `calibration-lacked[<row name>]: <files>` `` in a degradation bullet, and builds must use it, because, outside the marker, a degradation bullet clause that names calibration or a calibration file together with a negation or removal word is refused.** Nothing else is owed. See [Handback: a calibration disclosure is checked against the review record](#handback-a-calibration-disclosure-is-checked-against-the-review-record).
- **After switching.** **A codex review attempt that is not the run's last is now ended and retried once it has been silent for 390 seconds with no command in flight, and new journal and review-record keys name it. List every engine-dispatched seat's run directory, a forfeited seat's included, in the review record extras' `runDirs`.** See [Review: a silent codex review attempt is ended and retried](#review-a-silent-codex-review-attempt-is-ended-and-retried).
- **After switching.** **`vet_slot.py write` and `check` accept a PR body with no build record and no builder section (a dependency bump, a bot's PR): `write` adds the advisor-vet slot at the end of the body, or writes into the one it added before, and reads the follow-up list as none; `check` reads it as having no follow-ups. Advisors stop hand-stamping markers into such a body.** Nothing else is owed. See [Vet slot: a PR with no build record takes the verdict](#vet-slot-a-pr-with-no-build-record-takes-the-verdict).
- **After switching.** **A break-it run with no session folder now makes its per-run temp folder in the system temp folder, private (`0700`), and only when git proves that folder is outside every repository; otherwise the run is not-run `scratch-unresolved`.** Nothing is owed: no command, result key or reason changes. See [Review: a break-it run's default temp folder is the system temp folder](#review-a-break-it-runs-default-temp-folder-is-the-system-temp-folder).
- **After switching.** **The fix auditor may answer `testWouldFail` with a third answer, `review-guarded`, and a fix audit run opened before switching forfeits at collection.** A native fix-audit run (`dispatch-audits`) opened before you switched saved a schema without the new answer; admitted after the switch it forfeits `native-schema-unreadable`. Re-dispatch that audit. See *Review: a prose-only fix clears its audit on a review-guarded answer*.
- **After switching.** **Advisors run a review on a dependency bump, or any PR no builder made, before vetting it: one independent reviewer, its review record written on the PR, then the vet and a merge sheet like any other PR. The path where such a PR got no review, no merge sheet and the owner's own merge click is retired.** Nothing else is owed. See [Showrunner: every PR gets a review before its vet](#showrunner-every-pr-gets-a-review-before-its-vet).
- **After switching.** **`vet_slot.py write` refuses a new reason, `body-emptied`, for a PR body that is empty or has lost the builder's owner half; a caller matching on reasons adds it.** Nothing is owed otherwise. See [Vet slot: write refuses a body that lost the owner half](#vet-slot-write-refuses-a-body-that-lost-the-owner-half).
- **After switching.** **The wave watch keeps a recorded-terminal cloud lane in its watch while it is resumed by builder activity on its issue: its newest unanswered handback, stop or park after its outcome (or its newest ledger amendment) fires `lane-terminal`, and an active resumed lane's `cloudLanes` entry carries `reopenedBy: "builder-activity"`. A caller that reads `reopenedBy` handles the new value.** Nothing is owed otherwise. See [Wave watch: a resumed cloud lane stays in the watch](#wave-watch-a-resumed-cloud-lane-stays-in-the-watch).
- **After switching.** **The wave watch now sees a resumed cloud lane's handback however old its basis: a lane resumed more than 24 hours after its outcome is read from its own issue, and a failed or incomplete read of it names that lane in `unreadIssues` (a read skipped for budget names it only when the tick made a comments request, and a tick that made none names no lane), with `builder-note-unavailable` recorded in every case. For a resumed lane the shared comments read still reaches back at most 24 hours.** Nothing is owed. See [Wave watch: an old resumed lane is read from its own issue](#wave-watch-an-old-resumed-lane-is-read-from-its-own-issue).
- **After switching.** **Drop any `--ignore-launch` you carry for a cloud lane whose outcome is recorded, so a lane you resume is watched; `--ignore-launch` takes a lane out of every path with no sign in the result. Keep it only for a not-ready lane whose fix went to a fresh launch, until its vet is recorded `ready` or `parked-blocker`.** Nothing else is owed. See [Wave watch: a resumed cloud lane stays in the watch](#wave-watch-a-resumed-cloud-lane-stays-in-the-watch).
- **After switching.** **A local lane starts on its advisor's own plugin root (`--plugin-dir`) and its prompt names `Advisor plugin version:`; a local lane whose running version differs from that line stops at intake with `lane-plugin-version-mismatch`, a launch file the verb cannot read stops the lane with `lane-version-launch-file-unreadable`, and a local compose on a root with no readable version refuses `compose-plugin-version-unreadable`. Nothing is owed: a lane launched before the switch keeps running as it was.** See [Launcher: a local lane runs its advisor's plugin version](#launcher-a-local-lane-runs-its-advisors-plugin-version).
- **After switching.** **A carried finding this session's verifier graded shown wrong now reads fixed when the driver's fixed check proves it, and the `Test lens:` line now counts only the findings raised in the record's own rounds and says how many were carried over from an earlier review; `testLens.findings` no longer includes carried findings and `testLens.carriedFindings` is new.** Nothing is owed. The `Test lens:` count also takes in a test-role finding whose reviewer names another round's test-role seat, so a count can differ from the earlier release's even with nothing carried. See [Review: a fixed carried finding reads fixed, and the test-lens line counts this round's findings](#review-a-fixed-carried-finding-reads-fixed-and-the-test-lens-line-counts-this-rounds-findings).
- **After switching.** **A left-for-owner or undecided finding that only this session's own earlier record lists (one the session raised itself, never carried from another session's record) now keeps its outcome when a `fixed` carried check names it, with the reason `not carried from an earlier record`, instead of reading fixed; and when the latest earlier record is unreadable, the check reads the newest readable earlier record of another session (as a shown-wrong finding already did).** Nothing is owed. See [Review: a never-carried finding is never moved, for every outcome](#review-a-never-carried-finding-is-never-moved-for-every-outcome).
- **After switching.** **A break-it probe the verifier refuted, kept as a repeat of an earlier fixed finding, no longer ends the review `cannot-certify` for a test that was never committed; its `breakItKept` row reads `not-required` with reason `refuted-probe`, and a new fail-closed row `restore-shadowed-by-refuted-probe` can appear.** Nothing is owed. See [Review: a refuted break-it probe no longer leaves the review unable to certify](#review-a-refuted-break-it-probe-no-longer-leaves-the-review-unable-to-certify).
- **After switching.** **Cloud cleanup and the cloud parked-lane read take a PR's closing links from GitHub's own `closingIssuesReferences` list, and read only the description's first line when that list cannot be read; a note above `Closes #N` no longer leaves the PR `pr-unlinked` wherever GitHub's list is read. The cloud review record writer reads the whole description, on plain prose lines only. A new result key, `linkSource` (`github` or `body`), names the source on a cleanup plan, on a parked-lane notice that read the PR's links, and on `sendBack`, `adopt` and `adopting` items.** A caller matching results by whole value adds the key; nothing else is owed. See [Cloud: a PR's closing links come from GitHub's own list, else its body](#cloud-a-prs-closing-links-come-from-githubs-own-list-else-its-body).
- **After switching.** **The cloud check's message warns when the git identity it passes does not come from all four `GIT_AUTHOR_*`/`GIT_COMMITTER_*` variables, and its report line gains an `identitySource` field (the names of the variables set, never values).** Nothing is owed for a project whose cloud builds commit under the platform's own identity; a project that sets its own identity with a setup command moves it to the environment's variables. See [Cloud check: an identity from git config alone carries a warning](#cloud-check-an-identity-from-git-config-alone-carries-a-warning).
- **After switching.** **A fix round no longer hands a PR back with `fix-surface-unknown` for a rename, binary file or git-quoted name the fix did not touch.** Nothing is owed. See [Review: a delta round reads only the diff sections the fix changed](#review-a-delta-round-reads-only-the-diff-sections-the-fix-changed).
- **After switching.** **An advisor sending a message to a cloud builder on another account now composes it, posts the composed file as a comment on the lane's issue, runs `cloud_relay.py point`, sends the `relayMessage` `point` prints (a one-line pointer), and settles the send by `delivered` and `nothingReached`; `compose` no longer returns `relayMessage`.** A message composed before switching reads `legacy-unverified` and never reads delivered: re-answer an open builder note through the new path, and leave an archive request `uncertain`. A cloud builder started on an earlier plugin acts on the pointer as plain text, so it fetches and acts on the named comment without verifying it. See [Cloud relay: a message travels as an issue comment, and the relay sends a pointer](#cloud-relay-a-message-travels-as-an-issue-comment-and-the-relay-sends-a-pointer).
- **After switching.** **For a reader of a review record's `sessionCost`, a run's tokens and minutes now count every attempt it made, and a run with a retried attempt whose figure is missing now reads `complete: false`.** Nothing is owed. See [Review: a run's cost counts every attempt](#review-a-runs-cost-counts-every-attempt).
- **After switching.** **`cloud_check.py start` requires `--issue <n>`: without it, it refuses `check-issue-required`, and with an issue that does not resolve through REST in this repository it refuses `check-issue-unreadable`, both before anything is spawned. The check's result is read from that issue's comments.** Owed: a caller that started a check without `--issue` passes one. See [Cloud check: start needs an issue](#cloud-check-start-needs-an-issue).
- **After switching.** **The leftover rule matches a record id and a finding title under one normalisation instead of byte for byte: the id as a whole token, case aside, every kind of dash read as `-`, the punctuation around it ignored; the title by its words, ignoring case, quotes and punctuation.** Nothing is owed. See [Leftover rule: ids and titles are matched under one normalisation](#leftover-rule-ids-and-titles-are-matched-under-one-normalisation).
- **After switching.** **An acceptance can carry the disposition `fixed-above #<PR> <commit>` for a finding a higher layer of the same stack fixes; both callers of the leftover rule refuse `fixed-above-not-in-stack` and `fixed-above-unverified`, so `vet_slot.py` now has twenty-two refusal reasons (the two stack catch-up reasons, `stack-not-caught-up` and `stack-lower-unreadable`, included), and a stack sheet shows such a finding in its caught list. A caller matching on reasons adds the two new ones.** Nothing is owed otherwise. See [Leftover rule: the fixed-above disposition](#leftover-rule-the-fixed-above-disposition).
- **After switching.** **Run the setup sitting's launch-folder step once per project per machine, and trust the folder it makes once: open Claude Code in it, accept the trust question, and exit.** Nothing else is owed. See [Configure: the cloud launch folder](#configure-the-cloud-launch-folder).
- **After switching.** **A cloud launch now runs the platform's command in the launcher's own folder, never the primary checkout: the primary checkout no longer needs to be on the base, pushed, so that earlier step is no longer owed.** Before the launch-folder step has run, every cloud launch refuses `launch-cloud-folder-missing`; with the folder made but not yet trusted, a launch reads `cloud-session-unconfirmed`. See [Launcher: cloud launches start from the launcher's own folder](#launcher-cloud-launches-start-from-the-launchers-own-folder).
- **After switching.** **A new read-only sampler, `lib/codex_silence.py sample <run-dir-or-review-session-folder>...`, reports for each codex review attempt in saved run records its outcome, wall time, longest silence with no command in flight and longest command, as one JSON document.** Nothing is owed. See [Review: a sampler measures codex review attempts' silence](#review-a-sampler-measures-codex-review-attempts-silence).
- **After switching.** **`vet_slot.py write` refuses a new reason, `slot-span-builder-text`, when the slot span of a builder PR holds anything but the builder's reminder and the advisor's own earlier verdict; a caller matching on reasons adds it. On a builder PR the slot text must open with a verdict token and carry no heading, or the write refuses `write-failed`.** Nothing is owed otherwise. See [Vet slot: write refuses builder text in the slot](#vet-slot-write-refuses-builder-text-in-the-slot).
- **After switching.** **A review record written from a session that did not converge now reads `not-reviewed` with a line naming the withheld certificate; a capped hand-back's record no longer reads `awaits-owner` or `reviewed`; the session writer writes an `uncertified-manual` session's record itself, with the attestation note kept as data in `uncertified.note`; a hand-written account's `uncertified` takes only a driver verdict, and its entry is claim-checked.** Nothing else is owed. See [Review: a session that did not converge writes a record that never reads reviewed](#review-a-session-that-did-not-converge-writes-a-record-that-never-reads-reviewed).
- **After switching.** **`vet_slot.py write` decides what GitHub hides with a CommonMark parse of the body (`lib/md_hidden.py`): it refuses less where the old line scan over-refused, and refuses more where GitHub hides the owner heading, the advisor-vet marker or the slot's first line, and wherever the parse cannot be sure.** Nothing is owed; no reason, key or argument changes. See [Vet slot: write reads what GitHub hides with a Markdown parse](#vet-slot-write-reads-what-github-hides-with-a-markdown-parse).
- **After switching.** **Nothing is owed: a panel artifact in the legacy shape (the artifact itself is the seats map) that carries a top-level `canaryResult` key is now refused `seat-key-mismatch` as an unknown seat key; nothing at 0.43.0 or later writes the key.** See [Review: the panel artifact's `canaryResult` tolerance is retired](#review-the-panel-artifacts-canaryresult-tolerance-is-retired).
- **After switching.** **Nothing is owed: a sliced review whose forfeited slice seat a later unread-part wave re-read now certifies instead of ending cannot-certify, and its review record names the recovery in a new optional sliceRecoveries part.** See [Review: a forfeited slice seat re-read by an unread-part wave counts as recovered](#review-a-forfeited-slice-seat-re-read-by-an-unread-part-wave-counts-as-recovered).

### Cloud relay: a message travels as an issue comment, and the relay sends a pointer

The relay is a model session that retypes each advisor message, and it could drop the message's header line. The full message now travels as a byte-exact comment on the lane's issue, and the relay forwards only a one-line pointer to it.

- **What an advisor does differently.** `cloud_relay.py compose` returns `msgId`, `relay`, `commentBodyFile` and `commentSha256`, and no `relayMessage`. Post `commentBodyFile`, unedited, with `gh issue comment <issue> --repo <owner/name> --body-file <commentBodyFile>`. Run `cloud_relay.py point --repo-root <root> --msg-id <msgId> --comment-url <url>`: it reads the comment back, refuses unless its bytes match (each refusal carries `nothingSent`, true only when it proves the message has no pointer yet; on `nothingSent: false`, such as `pointer-already-composed` or a relay state that could not be read, a pointer may already have been sent, so run `check` on that message instead of composing again), and returns the `relayMessage` to send by `SendMessage`. Run `point` from a checkout whose `origin` is the lane's GitHub repository, because `point` refuses a comment on another repository (`comment-not-on-lane-repo`) and refuses when that repository cannot be read (`lane-repo-unreadable`). Then run `check`. The full steps are in `skills/showrunner/reference/wave-watch.md` § Answering a builder note.
- **Settling.** One rule for every caller: `delivered: true` is delivered; `nothingReached: true` means nothing reached the builder and the message may be sent again; anything else is uncertain, and the builder may hold the pointer, so never resend automatically. `check` names the failed part in `failedParts` (`pointer`, `comment`). New reasons are `comment-missing`, `comment-altered`, `comment-unreadable`, `pointer-not-composed` and `legacy-unverified`. A caller that matched on the old reasons `relay-silent`, `relay-text-mismatch` or `relay-send-unconfirmed` to decide a resend settles on `delivered` and `nothingReached` instead.
- **A message composed before switching.** It has no pointer, so `check` reads it `legacy-unverified` and it never reads delivered. Re-answer an open builder note through the new path. Leave an archive request that was composed before switching `uncertain`; a later run composes a fresh one.
- **What a running cloud builder does differently.** A builder started on an earlier plugin does not know the pointer: it reads the pointer as plain text and may fetch and act on the named comment without verifying its hash. Until that builder ends, send it nothing it must not act on unverified. A builder on this release writes the message it received to a file and runs `cloud_builder.py relayed --repo <owner/name> --issue <n> --pointer-file <file>`, acts only on the `text` it returns, and on a refusal posts a builder note with the `noteQuestion` it returns. A message from the advisor on the same account, sent directly, carries no pointer and is acted on directly. See `skills/workhorse/reference/cloud.md` § A message from the advisor.

### Vet slot: write reads what GitHub hides with a Markdown parse

`vet_slot.py write` used to model HTML comments with a line scanner. It now asks `md_hidden.scan`, a CommonMark parse of the body, and reads PR body lines as Markdown does (a line ends at CR, LF or CRLF only; U+2028 and the other `str.splitlines` breaks no longer end one).

- **Refuses less.** A comment opener inside inline code, after a backslash or in a closed raw block no longer reads as hiding the owner heading (`body-emptied`) or the appended `## Advisor vet` heading (`write-failed`).
- **Refuses more.** A heading, marker line or verdict line GitHub renders hidden is refused. A builder body refuses `write-failed` when the marker or the slot's first line would render hidden, and an image heading (`## ![What's changing, and why](x.png)`) is never the owner heading.
- **Unsure refuses.** Where the parse cannot be sure, the text counts as not visible. A body-emptied detail that says the render could not be decided means the advisor moves the text by hand; it is not the edit-history remedy.
- **Unchanged.** Setext headings still never count. No reason, result key or argument changes. A marker that shares its Markdown line with other text (after U+2028, say) is no standalone marker, so such a body refuses `markers-invalid` or `write-failed`.
- **The leftover check reads the acceptance section first, then judges each item.** The section and its items are read once, from one line list in which the lines GitHub hides are blanked and every blanked line keeps its place (a last line with no newline included, so a claim on it is still compared). An item's `fixed-above` claims are compared against the source's own items: the item's lines plus every line of each source item (read before hidden lines are blanked) that shares a line with it, so a blanked line never moves a claim out of the item that names the finding. The earlier join of a paragraph to the item before it is retired. An item with a line that no item of the acceptance as written holds counts as nothing, and its claims are not compared; a new over-refusal: an acceptance below an HTML comment that holds a heading at or above the section's level counts as nothing, though GitHub shows it. One known over-refusal: an item counts as nothing when a line of the acceptance as written (before hidden lines are blanked) holds a claim that the item's shown text lacks. That covers a hidden or unsure first, middle or last line (a hidden first line holding a claim, which GitHub hides, included), and a paragraph GitHub shows apart after a column-0 comment line. An item that holds a `<` that opens markup (a comment, a processing instruction, a declaration, a bogus opener or a tag, whether the `<` is escaped, in a code span, on a fenced line or plain) counts as nothing, and so does an item whose `fixed-above` claims (wrapped ones included) differ from its own source text; an item ends at a hidden line. Other items still count, so a finding with no other acceptance makes the READY write refuse `leftover-not-accepted`, and the advisor rewrites that text.

### Vet slot: write refuses builder text in the slot

`vet_slot.py write` replaces the whole slot span, from the line after the advisor-vet marker to the build-record marker. A builder section stamped there (a `## Test answers` section, say) was deleted with it. The write now replaces the span only when it holds nothing but the advisor's own content, and otherwise refuses `slot-span-builder-text` and writes nothing.

- **What counts as the advisor's own span.** After the builder's reminder comments (a comment opening `<!-- advisor: BEFORE writing this slot`, closed by its own `-->`) and the blank lines are removed, the span is empty, or it opens with a verdict token of the canonical verdict form, holds no HTML comment opener or closer (fenced or not), and holds no heading outside a code fence (a space or a tab after the hashes, or none).
- **What refuses.** A builder section or heading, prose above the verdict line, prose with no verdict, any other HTML comment (including one that opens `<!-- advisor:` with other words), a reminder that is never closed, and text after a reminder's closing `-->`. When the canonical verdict form cannot be read, a non-empty span refuses too (the detail says so).
- **The remedy.** Move that text above the `## Advisor vet` heading or below the build-record marker, or ask the builder to, then write again. The detail names the line of the span, its first 60 characters, and the sign that failed.
- **Slot text.** On a builder PR the slot text must itself read as the advisor's own on the next write: it opens with a verdict token and carries no heading outside a code fence, or the write refuses `write-failed`. A body written once can therefore always be written again.
- **Unchanged.** A healthy write is byte-identical to before. `check`, `handback` and the no-build-record path are unchanged; the last keeps its `What we're accepting` allowance. Marker lines in the span still refuse `slot-span-foreign-content`, and a lost owner half still refuses `body-emptied`, both before the new reason.
- **Known limit.** Plain builder prose with no heading, added under the advisor's existing verdict, still reads as the advisor's own and is replaced. Comparing the slot with the latest vet receipt, as the vetting reference says, stays the backstop.

### Review: a silent codex review attempt is ended and retried

- **What ends an attempt.** The runner ends a codex review attempt once neither its stdout nor its stderr has grown for 390 seconds while no command, file change or other action item is open in its stdout stream, and the existing single retry runs. A command in flight never counts as silence, and a stream the runner cannot read never counts as silent.
- **The last attempt is never ended this way.** It keeps the full per-attempt bound (900 seconds by default), so the watchdog never takes a seat's last chance.
- **Why 390 seconds.** The threshold sits at about twice the longest silence a clean, answering attempt shows, and below the silence of a stalled one. The trade: an attempt that would have answered after more than 390 seconds of silence is retried instead, and that answer is lost.
- **What a consumer sees.** The `attempt-ended` record of an ended attempt has `timedOut: false`, `signalSource: "silence-watchdog"` and `silenceWatchdog: {silentSeconds, thresholdSeconds, killAt}`, where `killAt` is the time (seconds since the epoch) the runner ended the attempt; it is graded a forfeit whatever its exit code. An attempt whose answer was already complete before the runner ended it (a clean exit whose answer was stamped at or before the end) is not a forfeit: its `attempt-ended` record carries `silenceWatchdogRace: {silentSeconds, thresholdSeconds, killAt}` in place of `silenceWatchdog`, keeps its own `signalSource`, and is graded answered. A review run's `run-opened` record names the threshold as `silenceWatchdogSeconds`. The review record lists each end under `silenceWatchdogEnds`.

### Review: a sampler measures codex review attempts' silence

- **What it reads.** For each codex review run it finds, the sampler reads the run's journal, its heartbeat file (`progress.jsonl`) and each attempt's `attempt-N.stdout`; a folder given is searched recursively, and a run that is not a codex review run is skipped and counted.
- **What "silent with no command in flight" means.** An interval counts as silent only when neither stdout nor stderr grew and no codex action item (a command, a file change and the like) is open in the stdout stream. A stream that cannot be read never counts as silent: a line that is not a JSON object, an item event whose item or type cannot be read, an action item whose id cannot be read, and a start of an item type that is neither an action nor a message, reasoning or plan item each make the attempt unmeasured (`stream-unknown`).
- **Resolution.** Times come from the runner's heartbeat, one row per 10 seconds, so every figure is good to about 10 seconds.
- **When an attempt cannot be measured.** The row reads `measured: false` with a `reason`: `journal-unreadable`, `progress-missing`, `stdout-missing`, `stdout-capture-truncated`, `stream-unknown`, `wall-missing` or `internal-error`. A run whose heartbeats skipped more than 30 seconds stays measured and carries the reason `heartbeat-gap`.
- **An over-long line is classified by its head.** A stdout line longer than 1 MiB is not parsed: its first 4096 bytes say which event it is and which item, and it opens or closes that item as a short line would. Only a line whose head says nothing recognizable reads `stream-unknown`.
- **Read-only.** The sampler never writes and never spawns a process. Nothing is owed.

### Review: focus notes reach the scoped finder

- **What changed.** The scoped finder's order (a returning round's) now renders a `- Focus: …` line from the session's focus notes (`meta.focusNotes` or `config.focusNotes`), as the panel's order already did. Before, those notes never reached it.
- **Escaped.** Notes that contain placeholder syntax render with the opening braces split (`{ {`), in the panel's order too, so such notes no longer refuse the order.
- **Disclosed.** Every other order emitted while notes are set (verifiers, synthesis, audits, seams, second-test, sweep) has no focus line. The round records `focusNotesNotCarried` as `{phase, seats}` rows, one per phase, and the receipt's `degraded` list carries a `focus-notes-not-carried (round N): …` line naming the seats that did not see the notes.
- **Unchanged.** With no focus notes (or only whitespace) there is no `Focus:` line and no disclosure. The round-record key `focus` is a different key and is unchanged.

### Cloud: a PR's closing links come from GitHub's own list, else its body

- **GitHub's list first.** `cloud_cleanup` and `cloud_parked` (both run on the advisor's machine) read the PR's `closingIssuesReferences` through `gh pr view`, keeping only issues of the PR's own repository. When that answer cannot be read (a failed call, or an answer that is not the list or names an entry without its repository), they read only the description's first line, its closing keywords or else any `#N` it names, and apart from such a first-line `#N` they never return an issue GitHub does not link as closing. `linkSource` says which: `github` means GitHub's list was read, even when an empty list falls to the first line's `#N`; `body` means the list could not be read. An empty list is a read list: the body's closing keywords are not consulted, and only the first line's bare `#N` fallback applies, as before. An issue linked through GitHub's sidebar now counts on these paths.
- **The whole-description read** (`review_record`'s cloud REST read, so the cloud record writer, which cannot reach GitHub's list): closing keywords anywhere in the description, no longer only on its first line, the keyword and its reference on one line (`#N`, `owner/repo#N` or an issue URL). A link to another repository's issue never counts, and a keyword whose reference starts on the next line no longer counts.
- **Plain prose lines only.** The fallback masks whole lines and can only over-mask: a line holding ```` ``` ````, `~~~` or `$$` masks to the end of the body; an HTML comment, a processing instruction (`<?`), CDATA, a declaration (`<!` and a letter), or a `<pre>`, `<script>`, `<style>` or `<textarea>` block, masks from its line to the line that ends it (or the end); and a run of non-blank lines is masked whole when any line of it is masked, holds a backtick, `<` or `[`, is indented four columns, has a list marker followed by two or more spaces or a tab, or starts with `>` after any list markers. A close link written beside such a line is missed. In rare HTML or whitespace shapes (an element GitHub renders as code or link text around a blank-line paragraph, or a "blank" line holding a no-break space or form feed), this read can take an extra issue. Such an issue never supplies the lane call the record certifies against, which is read only from the issues the description's first line closes; it only takes part in the build-lane marker match.
- **Kept.** The non-closing fallback in `cloud_parked` (a bare `#N` on the first line when nothing closes) still reads the first line only.
- **Result key.** `linkSource` (`github` or `body`) is new on a cleanup plan, on a parked-lane `lapsed-pass` notice that read the PR's links, and on `sendBack`, `adopt` and `adopting` items. No command or reason changes.

### Cloud: text changed in transit is flagged

A cloud session's GitHub egress deletes a `!` directly before a `[` when a `]` follows later in the
body, and nothing noticed, so a vet could grade changed text as what the builder wrote. Every plugin
write now reads its text back and compares it with what it sent, tolerating line endings, trailing
whitespace and one trailing cloud footer only. New result keys: `transit` and `transitLine` on
`cloud_builder.py post` and `edit`, the new `readback` verb and `pr_comment.py upsert`; `transit`,
`transitChecks` and `transitLine` on `review_record.py write`; `transit` on `reserve_extra_audit` and
`reservationTransit` on the extra-audit verb; `transit` on a refused PR-body publish receipt. A
review record carries `sentSha256`, and `read` adds `transitDamage.sentHashMatches: false` when the
stored record no longer matches it. `vet_slot.py write` now accepts a read-back with one trailing
cloud footer, and its `write-unconfirmed` detail names the changed spans. The vet grades flagged text
from its source (`skills/showrunner/reference/vet-receipt.md`).

### Cloud check: an identity from git config alone carries a warning

The cloud check passed any git identity the cloud session resolved. A consuming project set its identity with `git config --global` in its setup script; when the cloud worker restarted mid-build the setup did not run again, git resolved only the platform's own identity, and the builder parked at its commit. The check's report now carries `identitySource`, the names of the four identity variables set in the session. When any is missing the identity part still passes, and the message adds a warning that the identity comes only from git config (or partly, naming the missing variables), that an identity a setup command wrote there does not survive a worker restart, and which variables to set instead. A report without the field (an older plugin's) reads unknown and warns, naming all four. The judgment result gains `identityWarning` (`null`, or the source `config`, `mixed` or `unknown`, the missing names and the warning text). Nothing else changes: the warning gates nothing, and a missing identity still fails.

The check cannot tell an identity a setup command wrote from the platform's own, since both sit in git config, so a project committing under the platform's own identity sees the warning too; it can leave it, because the platform supplies its identity again after a restart.

### Review: a session that did not converge writes a record that never reads reviewed

A review record written from a session that ended on any terminal but `converged` (`halted`, `held`, `stalled`, `cannot-certify`, `capped-with-open-critical`, `capped-with-open-blocker`, `handed-back`) now reads `not-reviewed`. Its `whatIsMissing` carries one line, "the review session ended <terminal>, not converged, so its certificate was withheld: <cause>", with the driver's own reason as the cause (`no reason recorded` when the session kept none), and the record carries an `uncertified` key, `{terminal, reason}`. A converged session's record is unchanged. A capped hand-back's record, which could read `awaits-owner` or `reviewed` whatever its leftovers' rulings, reads `not-reviewed`.

The session writer writes a session that ended `uncertified-manual` (the driver's attested manual terminal) itself: the record reads `not-reviewed` with the withheld-certificate line, whatever the extras say, and the line's cause is fixed prose over the attestation's own kind, class, phase and failure. The human's attestation note is kept as data in `uncertified.note` and never enters the summary prose. The record's `uncertified` entry carries `source`: `"session"` when the session writer stamped it, `"account"` when it came from a hand-written account. Only a `"session"` entry is exempt from the summary's forbidden-claim check; a hand-written account's entry is checked like any other text. A hand-written account's `uncertified` takes a terminal that is one of the driver's verdicts other than `converged`, a reason and a note that are null or text, and no other key; anything else is refused `review-account-invalid`. An `uncertified-manual` terminal is not by itself a `review-session-unsupported` refusal; that refusal still applies to a session with no seat result and no round's seat status, whatever its terminal.

Nothing else is owed: the line holds the PR at the vet until the owner's go-ahead over the withheld certificate covers it, as `skills/showrunner/reference/vet-receipt.md` says.

### Review: a refuted break-it probe no longer leaves the review unable to certify

A verifier could refute a reviewer's break-it probe while synthesis kept it as a repeat of an earlier, already-fixed finding (`fixed`, graded wrong, with a `repeatKept` entry). The converge check then ran the probe's own run, whose test was never committed, and ended `cannot-certify` with nothing open. The driver now stamps a round's break-it runs `refutedProbe: true` when the verifier refutes their finding, and the check skips a stamped run only while the finding's fixed disposition stands on a kept repeat. A key left with no other run gets a `breakItKept` row `not-required` with reason `refuted-probe`.

A fixed finding's real kept test is still checked: an unstamped run under the same key (the earlier round's) is the one checked, and a later real disposition on the finding puts a stamped run back under the check. One case fails closed instead: when the chosen run's test was restored and a refuted probe was raised in a round after that restore, the restored bytes can no longer be read reliably, so the row reads `unresolved` with reason `restore-shadowed-by-refuted-probe` and the review parks `cannot-certify`.

### Handback: a calibration disclosure is checked against the review record

- **Why.** A build read the sanitized view's strip list as "the seats had no calibration" and disclosed a costly degradation, while the review record's `calibrationRead` said every seat read its calibration. The owner's sheet then carried a false leftover.
- **What it checks.** `vet_slot.py handback --pr` reads each bullet in the degradations list. A seat that lacked `core.md`, `review-crew.md` or `CLAUDE.md` is disclosed only with a marker, one Markdown code span inside the bullet: `` `calibration-lacked[<row name>]: <files>` ``, for example `` `calibration-lacked[code-reviewer:s1 (round 1)]: core.md, review-crew.md` ``. The parse is exact: the regular expression `` `calibration-lacked\[([^\]`]+)\]: ([^`]+)` `` applied to the bullet's raw text, and a match is a valid marker only when its files, split on a comma and one space, are a non-empty list of `core.md`, `review-crew.md` and `CLAUDE.md` (exact case) with no duplicate. The row name is the review record's row `name`, byte for byte; the single character `*` is the group meaning every row whose `ran` is not `not-run`. A marker is compared against the latest review record per file: it is contradicted when a row it covers is an engine-record row whose `calibrationRead` grades at least one named file `read` (one named file read is enough, so a partly false marker cannot pass), and the handback refuses `calibration-disclosure-contradicted`, naming each such row and its record line. A marker whose row name matches no row of the record exactly (a trailing space is a different name) refuses `calibration-disclosure-unknown-seat`, naming the marker's text and every row the record holds. The text left after the valid markers are removed is read for a mention of calibration: a clause that names a calibration file or calibration and holds any negation or removal word (not, never, no, without, missing, unavailable, stripped, excluded and the like), whatever the word is about, after Markdown emphasis, typographic apostrophes and runs of spaces are normalised, refuses `calibration-disclosure-unmarked`, whatever the record says. This includes a malformed marker (an unknown or duplicate file, lowercase `claude.md`, an empty list, no space after the colon, empty brackets, a marker without its backticks), which is left in the text. An unrelated lack goes in its own bullet or sentence, and a mixed clause is refused until it is split. A clause whose only calibration mention is the project's show-it surface declaration ("core.md has no ## Show-it surface") or "calibrated" before verify, model, command or, after "the", a model identifier ("the calibrated gpt-6.1-sol") is not a mention, so the show-it disclosure and those stock phrases pass, and a clause that names calibration with no lack word passes. Every other case passes: a seat graded `not-read` or `unknown`, a row with no or malformed `calibrationRead`, a row whose order named none, a session-reported or not-run row, and `*` with no target.
- **Removed.** Free-prose seat narrowing (a seat named by its full name, its round, its seat key or its lens name) and per-clause record comparison for unmarked prose are gone; unmarked prose that mentions a calibration lack is refused outright, and the marker is the one way to name a seat.
- **Fails closed.** A review record that is missing or cannot be read refuses `review-record-unreadable`, as the leftover check already does, even when the body holds no marker. A record whose `reviewers` list is malformed refuses `review-record-unreadable` when a bullet holds a valid marker. A malformed marker is refused as unmarked, never passed. A seat with no measured calibration (session-reported, not run, no `calibrationRead`) is never counted as contradicting a marker.
- **Builders.** The handback guidance now says a calibration degradation is read off the record's `calibrationRead` and is disclosed only with the marker, and the sanitized view's strip line says its list never means a seat had no calibration.
- **Nothing is owed.** Beyond matching the three reasons and writing the marker, no command or result key changes.

### Vet slot: a PR with no build record takes the verdict

- `vet_slot.py write` accepts a body that shows no builder section: no `superheroes:` marker other than `advisor-vet` (copies inside a code fence or an HTML comment count), no `<summary>Build record` wrapper, and no builder heading (`What's changing`, `What we're accepting`, `How to see it`, `Build record`, `Build brief`, `Dispatch provenance`, `Disclosed degradations`, `Follow-ups for the advisor`, `Definition of Done`, `DoD disposition`, `Size tripwire`, `Bite-proof records`), headings inside fences, comments, quotes and lists included. The one exception is a `What we're accepting` heading below the advisor-vet marker, inside the advisor's slot.
- On such a body the write appends `## Advisor vet`, the marker and the slot when the marker is absent, replaces everything below the marker when it is present, and reads the follow-up list as `none`, so the receipt's dispositions must read `none`. A blank body still refuses `body-emptied`; a slot that would render inside an open HTML comment or code fence, or that carries a builder heading other than `What we're accepting`, refuses `write-failed`.
- Every other check still runs: the receipt, a READY verdict's review record and leftover check, the re-read before the push, and the readback.
- A body with any builder section keeps every earlier rule, so a builder body that lost its build record or its owner half is still refused (`markers-invalid` or `body-emptied`).
- `check` reads such a body as having no follow-ups. `handback` is unchanged. No refusal token or result key is added.
- A `<!--` inside an inline code span or after a backslash escape no longer opens an HTML comment for the slot-visibility check or the `body-emptied` guard when the description has no line that could open an HTML block (a line beginning, after any quote or list marks, with `<` and a letter, `/`, `?` or `!`, other than a comment opener or an autolink) and holds none of the characters Python breaks a line on but Markdown does not (U+2028, U+2029, U+0085, a vertical tab, a form feed, U+001C, U+001D, U+001E); in a description that has either, every `<!--` outside a fenced code block opens a comment, as before. On a line where a comment closes, the rest of that line is read the same way, and an email autolink line (`<user@example.com>`) still counts as a line that could open an HTML block.
- On both write paths (a body with no build record, and a builder's body), a slot written into a body whose advisor-vet marker line ends in a lone carriage return or a Unicode line separator starts on the line after the marker, and the write refuses `write-failed` unless the region's first line, as the merge train reads it, is the new verdict.

### Review: a break-it run's default temp folder is the system temp folder

- **Where it lives.** With no session folder given, a break-it run's per-run folder (`break-it-tmp-<id>`, where `TMPDIR`, `TMP`, `TEMP` and `XDG_CACHE_HOME` point) is made in the system temp folder, not in the working copy's git directory. A test run there no longer gets a base temp inside a git directory, which a repository's own "base temp must be outside every repository" guard refuses; the converge-time kept check could not certify a linked worktree for that reason.
- **Private.** The default per-run folder is created `0700`, since the system temp folder is shared. It is removed after the run on every exit path, as before.
- **Fail-closed.** The run uses the system temp folder only when git, run there, answers "not a git repository". A system temp folder inside a work tree or a git directory, one git cannot be run in or does not answer for in time, or one that cannot be resolved reads not-run `scratch-unresolved` and the runner writes nothing there (Python's own lookup of the system temp folder may create and remove a probe file before the check runs).
- **Unchanged.** A caller-given session folder holds the per-run folder exactly as before, made with a plain `mkdir`, and a given folder that is not an existing directory still reads `scratch-unresolved`.
- **Nothing is owed.** No command, result key or reason changes. `working-copy-unreadable` no longer arises from resolving the git directory for the temp folder; it still arises from the precheck and the snapshot.

### Review: a prose-only fix clears its audit on a review-guarded answer

- **A new `testWouldFail` answer.** `checks.testWouldFail` of a fix audit result may now answer `review-guarded` beside `yes` and `no`. It clears the fix (ruling `discharged` or `discharged-but-new-issue`, with `right` and `brokeNothing` still `yes`) only when the target's driver-built `fixerDelta` shows the fix attempt's whole delta is prose: every changed file is Markdown, none under a test tree or an eval, fixture or golden tree. The fold judges that from the target, never from anything the auditor wrote. A fix that touches anything else, or a target with no recorded delta, folds `not-discharged` with reason `audit check failed: testWouldFail: review-guarded clears only a fix whose whole delta is prose; this fix's delta touches <files>`. `right` and `brokeNothing` do not accept it: a result that gives it there is refused as malformed.
- **Two new fold lists.** The audit outcome gains `reviewGuarded` (ids cleared on the new answer; the audit entry also records `reviewGuarded: {answer, why}`) and `reviewGuardRefused` (ids whose `review-guarded` answer was refused; they are also in `notDischarged`). A caller that reads the outcome by key needs no change; the keys are new.
- **The schema.** The strict-mode schema a native fix-audit run declares now lists `review-guarded` in the `testWouldFail` answer enum only. A native fix-audit run opened before switching saved the old schema, so a result admitted after the switch forfeits `native-schema-unreadable` at collection. Re-dispatch that audit.
- **Unchanged.** `right` and `brokeNothing` answer `yes` or `no` as before, and a fix whose delta touches code or a test still needs `testWouldFail: yes` to clear.

### Showrunner: every PR gets a review before its vet

- Duty 6 of the showrunner charter (`skills/showrunner/SKILL.md`, the merge policy's one home) now says no PR reaches a vet or a merge without a posted review record in which at least one reviewer ran, and that an owner's go-ahead covers a planned reviewer that did not run, never the last one. It replaces the 0.46.1 rule that a PR with no review run gets no merge sheet and the owner merges it with their own click; the owner's later ruling supersedes the one that rule recorded.
- A PR no builder made (a dependency bump, a bot's PR) gets its review from the advisor: one reviewer dispatched as the light lane does, and the review record written on the PR naming the PR's author as its maker. The advisor fixes nothing under that review; a finding that needs a change, or a lane floor that reads full, routes the PR as a build. `owner-decisions.md` § Delivery mechanics, `theme/review-template.md`, `vet-receipt.md` and `rubric/review-discipline.md` point to duty 6.
- A spec PR's review is its spec checks; its sheet is still built in `pr_sheet.py build`'s spec-PR mode.
- No command, result key or file shape changes: `vet_slot.py write` already refuses a READY slot with no readable review record, and `pr_sheet.py build` already needs `--record` outside spec-PR mode.

### Vet slot: write refuses a body that lost the owner half

`vet_slot.py write` now refuses `body-emptied`, before any marker check, when the PR body is empty or whitespace, or when no live `What's changing, and why` heading sits above the advisor-vet marker (anywhere in the body when that marker is absent). A heading inside a code fence, an HTML comment or the slot span does not count. A truncated `gh` redirect can leave a body like this, and a re-stamped marker would otherwise let the write put the slot into it.

The remedy is to restore the builder's body from the PR's edit history, never to re-stamp the marker into it. `check` and `handback` are unchanged and keep `read-failed` and `markers-invalid` on such a body.

### Wave watch: a resumed cloud lane stays in the watch

A cloud lane recorded terminal no longer leaves the wave watch while builder activity on its issue resumes it. Its newest unanswered handback, stop or park after the recorded outcome (or its newest ledger amendment) fires the `lane-terminal` event, and the `cloudLanes` entry of a lane that is active again carries `reopenedBy: "builder-activity"`.

A caller that reads `reopenedBy` handles the new value; a lane never resumed carries no such member.

Drop any `--ignore-launch` you carry for a cloud lane whose outcome is recorded: it takes a lane out of every path, the resumed one included, with no sign in the result. The exception is a not-ready lane whose fix went to a fresh launch, whose ignore stays until its vet is recorded `ready` or `parked-blocker`.

### Wave watch: an old resumed lane is read from its own issue

A resumed cloud lane whose basis is more than 24 hours old used to be read only from 24 hours before the read, so a handback it posted just after its outcome could fall out of the read and never fire. The watch now reads such a lane from its own issue, from its basis, one issue-scoped read per lane per tick, and merges what it finds with the shared read. The shared comments read still reaches back at most 24 hours.

There is no new result key. A failed or incomplete per-lane read names that lane alone in `unreadIssues`; a read skipped for budget names it only when the tick made a comments request; a tick that made no request names no lane. `builder-note-unavailable` is recorded in every case.

### Launcher: a local lane runs its advisor's plugin version

- **The pin.** `lib/launcher.py` `compose_launch`, the one launch chokepoint, starts every local lane (workhorse and detective, plain and adopt) with `--plugin-dir <advisor plugin root>`, the directory holding the running `launcher.py`, and puts the line `Advisor plugin version: <version>` in its prompt, the line a cloud launch carries. A root with no readable manifest version refuses `compose-plugin-version-unreadable`, for a local lane as for a cloud one. A local lane runs its advisor's plugin root from launch through handback.
- **The detector.** A local lane whose prompt carries that line runs `python3 -B "<plugin root>/lib/launcher.py" lane-version --launch-file <file>` at intake, before any spend. Exit 1 with reason `lane-plugin-version-mismatch` is a stop: the lane posts the verb's `comment` on the issue and stops. The comment reads "This lane runs plugin {running}; its launch named plugin {launched}. I built nothing. The advisor relaunches the lane once its seat and this machine agree on the version." A launch file the verb cannot read (missing, or not UTF-8) exits 1 with reason `lane-version-launch-file-unreadable` and its own `comment`, which the lane posts the same way: "This lane could not read its launch prompt file, so it could not check its plugin version. I built nothing. The advisor relaunches the lane." A prompt with no such line (typed by hand) is admitted.
- **A live lane is not moved by an install.** The host's plugin-loading reference ([code.claude.com/docs/en/plugins/loading](https://code.claude.com/docs/en/plugins/loading)) says: "Changes to settings or to disk don't reach this layer until you run `/reload-plugins` or start a new session." It says: "The running session keeps the versions it loaded". And of a replaced version it says: "It removes that directory in a background cleanup 14 days later, so a session that already loaded the old version keeps running." The one in-place reload the host documents is for `command`-source plugins; superheroes is a relative-path marketplace plugin, so it does not apply. A `--plugin-dir` copy loads in place, so a `/reload-plugins` inside the lane reloads the same directory. A lane switches version only when the advisor relaunches it after adopting.
- **Resume.** The host requires `--plugin-dir` again on `claude --resume`; a resume without it loads whatever version is installed on the machine at resume. The resume command carries `--plugin-dir <the lane's recorded plugin root>`, read from the `argv` in the lane's `reserved` ledger record (`rubric/launch-doctrine.md` § Recovery). Check before every resume: run `python3 -B "<the lane's recorded plugin root>/lib/launcher.py" lane-version --launch-file <a file holding the lane's launch prompt>`, the launch prompt being the `-p` value in that same `argv`. When the recorded root is missing, the file cannot be read, or the verb exits 1, adopt (a fresh launch) instead of resuming. Claude Code skips a `--plugin-dir` path that does not exist, with a warning, and loads the installed copy, and a resumed lane never re-runs intake, so nothing else would catch the swap.
- **The pin has three limits.** (1) A managed-settings `enabledPlugins` entry for the superheroes id, or a settings entry `"superheroes@inline": false`, makes the host ignore the `--plugin-dir` copy and load the installed one. The intake detector then refuses, but only when the installed copy is this release or later; an installed release older than this one has no detector. (2) A plugin loaded in place from a directory (a local-path marketplace or a development checkout) is pinned to that directory, not to a version: edits to it reach the lane. A copied marketplace install never changes in place (a new version gets a new directory), so for it the directory is the version. (3) A lane that outlives the 14-day cleanup of its old root loses its files (`skills/adopt-version/SKILL.md` step 7 names the risk); when the old root is gone a resume would silently load the installed copy, which is why the resume check above adopts instead.
- **Unchanged.** The cloud pin hook and the auto-update settings take no part in the lane pin and are not touched by it.

### Review: a fixed carried finding reads fixed, and the test-lens line counts this round's findings

- **A fixed carried finding reads fixed.** A carried finding this session's verifier graded shown wrong used to stay shown wrong even when the driver's `carriedChecks` entry proved it fixed. Now the entry reaches it under the same chain as a left-for-owner finding: a `fixed` entry checked on the final commit, whose fix commit is in that commit's history. Its reason says the verifier graded it shown wrong and the fixed check overrules that grade. A shown-wrong finding with no wrong grade of its own, or one the earlier record of another session already lists shown wrong, keeps its outcome. A shown-wrong finding is moved only when the earlier record of another session lists it (it was carried), never on a session's rewrite of its own record.
- **The `Test lens:` line counts this round.** `testLens.findings` used to count every test-lens finding on the record, carried ones included, so a round that raised nothing could read "2 findings raised". It now counts only the findings raised in the record's own rounds, and the line reads `; 0 findings raised in this round, 2 findings carried over from an earlier review.` The "no test-role reviewer was listed" and "did not run" lines add the carried count the same way.
- **A new key.** `testLens.carriedFindings` counts the test-lens findings carried from the earlier record of another session; it is present only when above 0. A caller that read `testLens.findings` as every test-lens finding on the record adds `carriedFindings` to it, or reads the finding list. With nothing carried the line differs from the earlier release's in one way: the count also takes in a test-role finding whose reviewer names another round's test-role seat.

### Review: a never-carried finding is never moved, for every outcome

- **One rule for every outcome.** A finding counts as carried only when the earlier record of another session lists it, whether it is left for the owner, undecided or shown wrong. This session's own earlier record never makes a finding carried. Before, a left-for-owner or undecided finding was also counted as carried when this session's own earlier record listed it, so a `fixed` carried check moved a finding the session had raised itself; only a shown-wrong finding was held to the rule.
- **What a rewrite now does.** A session that rewrites its own record keeps every finding only that record lists: a `fixed` check that names one leaves its outcome as it was, the reason reads `not carried from an earlier record`, and its `carriedRechecks` row reads `kept`. A finding the earlier record of another session lists still moves to `fixed` on a `fixed` check made at the final commit.
- **An unreadable latest record.** When the latest earlier record cannot be read, the check reads the newest readable earlier record of another session, for every outcome as it already did for a shown-wrong finding, and the unreadable record stays listed under `earlierRecordsNotChecked`.

### Review: a delta round reads only the diff sections the fix changed

In a fix round (round 2 or later), a file section that is byte-for-byte the same in the reviewed diff and the head diff is cut before the hunk parser reads either diff, as the returning review already does. A rename, a binary file or a git-quoted name the fix did not touch no longer hands the PR back with `fix-surface-unknown`. A section the fix changed that holds one still does.

### Review: a run's cost counts every attempt

For a reader of a review record's `sessionCost`, a run's tokens and minutes now count every attempt it made, a timed-out or retried one included; before, they came from the run's last attempt alone, so a run that retried read low. A run with a retried attempt whose figure is missing (common for codex runs whose first attempt timed out, and for every claude or cursor run as before) now reads `complete: false`, so `review_measures` keeps that PR out of the cost figures instead of reporting it low.

### Cloud check: start needs an issue

`lib/cloud_check.py start` requires `--issue <n>`. Without one it refuses `check-issue-required` ("A check needs an issue to post its result on, because this seat cannot read the check session's own log."); with an issue number that does not resolve through REST in this repository (`gh api repos/<owner>/<repo>/issues/<n>`) it refuses `check-issue-unreadable`. Both refusals come before anything is spawned, so a refused start leaves no check session running. A started check's message names the issue: the session posts its one result line there as a comment, and the result is read from that issue's comments (`skills/configure/reference/set-up.md` step 7). The comment is public on a public repository; the line holds versions, stamps and a date, never the pass.

A caller that started a check without `--issue` passes one. A caller matching on refusal reasons adds the two above.

### Leftover rule: ids and titles are matched under one normalisation

The rule that every finding a review record leaves for the owner is named under `## What we're accepting` (`lib/leftover_accepting.py`, run by `vet_slot.py handback --pr` and by the READY slot write) no longer compares an id byte for byte. An id that shares its normal form with no other leftover id of the record is compared as a whole token, after the punctuation around it is stripped, under one normalisation: NFKC, case-folded, every Unicode dash read as `-`. `F-1` and `f-1` name one id, a dash written as an en dash or a minus sign names the same id, and `f-1` is never found inside `f-1-b`. Two or more ids of one record that share a normal form are each compared on their exact bytes: nothing is stripped, the acceptance is not split on whitespace, and an occurrence of one inside an occurrence of a longer id of the same group does not count, so one acceptance never names two of them (`f-1` and `f-1.`, or `f-1` and `(f-1)`, need two separate occurrences).

The title is compared by its words, ignoring case, quotes, punctuation and Markdown underscore emphasis: quotes and apostrophes are dropped (so `don't` and `don’t` agree), and backticks, a hyphen written as a space and underscores that wrap a word (`_slow retry_`, `__slow retry__`) are read as spaces; an underscore inside a word (`foo_bar`) is kept. A title that reduces to no words is carried only byte for byte.

One acceptance counts for at most one leftover. The leftovers and the acceptances are paired one to one by a maximum matching, so a line that names two findings satisfies one of them and a leftover with no acceptance of its own is missing, however many lines name it. Acceptances that carry `fixed-above #<PR> <commit>` are tried first, in body order, then the others, so the first line carrying the disposition decides for a leftover. The punctuation around an id is classified after NFKC, so a full-width wrapper such as `（Ｆ－１）` is stripped like `(F-1)`, and a zero-width character (U+200B, U+200C, U+200D, U+2060, U+FEFF) outside an id reads as a separator, never as part of it.

Nothing is owed: the refusals are the same (`leftover-not-accepted` and `review-record-unreadable`).

### Leftover rule: the fixed-above disposition

A finding a higher layer of the same stack fixes gets an acceptance line that carries the id, the title and the disposition `fixed-above #<PR> <commit>`, with the commit 7 to 40 lowercase hex characters (a backticked commit is read too). Only that full form counts; the word alone, or a malformed form, is plain text. Both callers of the leftover rule then check the named PR against the PR's own stack: `fixed-above-not-in-stack` when the named PR is not a higher member of it (a PR in no stack, an unlinked layer, the PR itself and a lower layer included), and `fixed-above-unverified` when the stack cannot be read, so the disposition is not accepted. `vet_slot.py` now refuses with one of twenty-two reasons, these two among them; a caller matching on reasons adds them. The commit itself is not read by the command: the vet opens the named layer's PR and confirms the commit is in its history.

On a PR sheet built with the PR bodies, a stack sheet shows the finding in `whatChanged.caught` as `#<finding PR>: <title> (fixed above in #<layer> at <7-character commit>)`. It is no card and no decided-for-you entry; it needs no `leftovers` or `craftDeterminations` entry, and an entry for it is refused. Its acceptance is accounted by itself: it takes no `accounting` entry (one is refused) and does not count toward `nothingListed` or `canonAccounted`. A pr sheet, a named PR the stack sheet does not cover, and a layer at or below the finding's own PR are refused, naming the finding and the layer; the finding is never dropped silently. A stack sheet carried forward cannot move a decided-for-you entry to caught; republish unsigned.

### Configure: the cloud launch folder

- **What is new.** `lib/launcher.py cloud-launch-folder --repo-root .` makes the launcher's own cloud launch folder: a separate clone of the project at `<worktrees root>/<project tag>/cloud-launch-<first 12 hex of the project identity>`, carrying a marker that names the project, left detached with no local branch. It only reads the primary checkout. An existing path is checked and never written: anything that is not the launcher's own clone (a symlink, a linked worktree, an unmarked or foreign folder) refuses `launch-cloud-folder-not-launcher-owned`. The verb can also refuse `launch-cloud-folder-unresolvable`, `launch-cloud-folder-origin-unreadable` and `launch-cloud-folder-create-failed`, and a failed make leaves nothing behind.
- **The owner's one-time step.** The platform's command line asks a trust question in a folder it has not seen. The owner opens Claude Code once in the folder, accepts the question, and exits; the setup sitting's launch-folder step (`skills/configure/reference/set-up.md`) makes the folder and says so. It is owed once per project per machine. Nothing runs it or answers it for the owner.

### Launcher: cloud launches start from the launcher's own folder

- **What changed.** A cloud launch used to run the platform's command in the project's primary checkout, and refused unless that checkout was on a branch whose local head and remote tip were both the base. Every cloud launch first made the owner move the shared checkout. The launcher now runs the command in its own folder, a separate clone it owns at `<worktrees root>/<project tag>/cloud-launch-<first 12 hex of the project identity>`, and puts that folder on the base itself. The primary checkout is only read, for its origin URL and its identity, and is never moved.
- **The repair.** Under a lock on the folder, held through the cloud command, the launcher checks that the folder is its own, refuses on uncommitted changes, picks the remote branch whose tip is the base (an adoption too: its intake checks the adopted head out afterwards, and with no branch at the base it refuses `no-branch-at-base`), fetches it, refuses if the folder's branch, or the commit its detached head sits at, holds work the target lacks (a commit the primary checkout keeps under a ref or its HEAD came from setup and never blocks), and checks the branch out without overwriting ignored files. Then the unchanged checkout check runs against the folder. `lib/launcher.py cloud-launch-folder --repo-root .` makes the folder once; the launcher never makes it at launch.
- **The refusals.** Two reasons are new: `launch-cloud-folder-missing` (the folder does not exist) and `launch-cloud-folder-busy` (another launch holds the folder lock past the wait). A refusal from the repair carries `launchFolder` and a `folderRepair` reason: `not-launcher-owned`, `uncommitted-changes`, `no-branch-at-base`, `fetch-failed`, `remote-moved`, `local-commits`, `checkout-failed` or `lock-failed`. None of them falls back to the owner's machine. The `launch-cloud-base-*` refusals and their local fallback are unchanged.
- **The 0.x refusals now describe the folder.** The `launch-cloud-checkout-unreadable`, `launch-cloud-checkout-off-base`, `launch-cloud-checkout-remote-unchecked` and `launch-cloud-checkout-branch-not-on-remote` refusals, which an earlier release added when a cloud launch first refused an off-base checkout, now describe the launch folder, not the primary checkout. The first three carry `launchFolder`, and a `folderRepair` reason when the repair stopped them. `launch-cloud-checkout-branch-not-on-remote` can still come from the final check.
- **The owner's one-time step** is unchanged: make and trust the folder once, as [Configure: the cloud launch folder](#configure-the-cloud-launch-folder) says.

### Review: the panel artifact's `canaryResult` tolerance is retired

- **Why.** The seat canaries retired in 0.43.0, and the driver kept accepting and ignoring a `canaryResult` key on a panel artifact for artifacts shaped before then. Every consuming project now runs 0.43.0 or later, so the tolerance is gone (keep-or-retire D35).
- **What changes.** `round_driver.py submit` on a panel phase refuses a legacy-shaped artifact that carries `canaryResult`, naming it among the unknown seat keys. An artifact in the explicit `{"seats": {...}}` shape is unchanged: its top-level keys other than `seats` are not judged.
- **Replacement.** None: drop the key.

### Review: a forfeited slice seat re-read by an unread-part wave counts as recovered

- **Outcome.** In a sliced round 1, a slice seat (for example `code-reviewer:s2`) that forfeited and whose whole slice a later unread-part wave gave to seats of the same lens, and those seats read by their own well-formed read lists, no longer leaves the panel incomplete. A session that ended `cannot-certify` for that reason now converges, with certification shape `audited-chain` (not `full-panel-confirmed`: the forfeit stays in the history, in `seatStatus` and `missingSeats`). A forfeit in the last wave, a whole-change seat's forfeit (including `premortem-reviewer:w2`), a wave whose seat of the lens returned a malformed read list, and a wave with no read evidence on record are never recovered.
- **New decision kind.** `slice-seat-recovered`, recorded once when the last wave folds, naming each recovered seat, its wave and the later seats of the same lens that were given part of its slice. The session state carries the entries as `sliceRecoveries`.
- **Review record.** A new optional part, `sliceRecoveries` (`[{seat, round, wave, recoveredInWave, recoveredBy, commit}]`), shows exactly when the account carries it, and the summary gains one `Recovered by an unread-part wave:` line. The recovered seat is no longer listed as a review that did not run (`missingReviews`).
- **Older records.** A record without the part reads as before, and a saved session without the new read evidence gets no recovery.

## 0.47.0

### Before you upgrade

Check these in a consuming project when it adopts 0.47.0. Each step names the note it comes from.

- **After switching.** **Every review finding now names its kind of mistake and every other place in the change with the same mistake, and the fix auditor fails a fix that leaves a named place unfixed. Reviewers are asked to write a search description on every finding; a finding whose reviewer wrote none (the member is `null`) is still kept, never refused. A caller sees the two new finding members `kindOfMistake` and `searchDescription`, which a codex seat's strict output schema now requires as nullable keys; the audit result's `places` answer, `[{file, line, fixed}]`, optional in the schema, but for a finding that names places an absent answer leaves every named place unanswered, so the finding stays open; and the review record's "kind of mistake" and "also in this PR … (n of m fixed)" parts on a finding. Nothing is owed by a project at once: a custom reviewer that writes its own findings JSON emits both members, as an object or as `null`, and a `null` is never a refusal.** See [Review: a finding names its kind of mistake, and every place with it is fixed](#review-a-finding-names-its-kind-of-mistake-and-every-place-with-it-is-fixed).
- **After switching.** **A finding fixed in some but not all of the places it names now says so in the review record's summary, as "fixed in n of m places", and its places show the latest authenticated fix audit's answers.** Nothing is owed: the record's per-place shape is unchanged. See [Review: a partly fixed finding says how many places were fixed](#review-a-partly-fixed-finding-says-how-many-places-were-fixed).

- **After switching.** **A confirmed Important or Critical finding in round 1 now sets off one search of the whole repository for its mistake. Cheap searchers look for copies; a copy on a line the change touched is graded by the verifier and then fixed with the finding, and a copy anywhere else goes on the review record's outside list under that search's own entry. A caller sees the new phase `dispatch-sweep` and run kind `search`, and the round record's `sweeps`. Nothing is owed by a project at once.** See [Review: a confirmed bug sets off one search of the whole repository](#review-a-confirmed-bug-sets-off-one-search-of-the-whole-repository).

- **After switching.** **A review loop's record now carries its session's own reviewer cost (`sessionCost`): tokens, minutes and runs over the runs that session dispatched, per seat, and whether every run had a figure. Light-lane and micro-lane review records carry none, and a hand-submit session's is incomplete (`complete: false`) whenever a seat ran; both are accepted for good.** Nothing is owed: records written before this release carry none and read as unmeasured.
- **After switching.** **Each review-record finding names the run that first raised it (`raisedBy`); the seating check counts a seat's findings for the seat whose run raised them, never the lens they name, and a seat's tokens and minutes read only the sessions that ran it.** Nothing is owed: a finding with no `raisedBy` reads unmeasured for the seats that ran on its PR.
- **After switching.** **Each review escape and false PR claim the advisor logs now ends with a `caught by: <kind> — <the exact fix>` line, and the gardening pass tallies escapes by kind and routes each kind to its home.** Nothing is owed at once: entries logged before this release carry no kind and read as unmeasured for kind. See [Showrunner: each escape names what would have caught it](#showrunner-each-escape-names-what-would-have-caught-it).

- **After switching.** **A big change that cannot be split is reviewed in slices by size, with every unread part reviewed and one seams check, in place of the split by top-level folder and the gap sweep. A caller that reads the panel payload's `shards` or `big` keys, or the `dispatch-gap-sweep` phase, reads `slices` and `dispatch-seams-check` instead; a session saved at the gap-sweep step continues past it; a hand-landed panel `readParts` that differs from an engine run's is refused `evidence-read-parts-mismatch`.** See [Review: a big change is reviewed in slices](#review-a-big-change-is-reviewed-in-slices).

- **After switching.** **A PR whose review left findings for the owner names each one, by record id and title, under What we're accepting before it is marked ready or vetted READY.** `vet_slot.py handback --pr` and a READY `vet_slot.py write` now refuse `leftover-not-accepted` or `review-record-unreadable`. See [Vet slot: findings left for the owner are named before ready](#vet-slot-findings-left-for-the-owner-are-named-before-ready).

- **After switching.** **A light- or micro-lane review record over four rounds (five with the extra audit round) is refused `review-record-round-cap-exceeded`; a session that wrote one now parks instead.** See [Review: rounds stop at 4, and nothing waits on the owner mid-review](#review-rounds-stop-at-4-and-nothing-waits-on-the-owner-mid-review).

- **Before switching.** **Finish or hand back any review session in flight before upgrading.** A session caught in a later round's audit, post-audit verify or scoped-finder step, or holding a build-session test change without the reviewer's original, is handed back with its findings open and reviewed again in a fresh review. See [Review: rounds stop at 4, and nothing waits on the owner mid-review](#review-rounds-stop-at-4-and-nothing-waits-on-the-owner-mid-review).

- **After switching.** **A build that runs code review in PR mode passes `--earlier-findings` on the first `next`; a session that does not gets repeat matching against its own earlier rounds only.** See [Review: a finding that repeats an earlier one keeps its outcome](#review-a-finding-that-repeats-an-earlier-one-keeps-its-outcome).

- **After switching.** **From this release, reviews list findings on untouched lines on the record's "Outside this PR" list instead of the refused list; they never block a merge or reach the owner as a card. The advisor sorts each at the vet into a proposed follow-up filing (it waits on the owner's word) or a dismissal with its reason. A caller that read `outside the round diff scope` rows from `compileDrops` or the record's `refused` reads `outsideThisPR` instead.** See [Review: findings on untouched lines go on the outside list](#review-findings-on-untouched-lines-go-on-the-outside-list).

- **After switching.** **A caller that reads a break-it run's `copy-failed`, `dependency-link-failed` or `dependency-link-unsafe` reason reads the new run reasons instead; a passing break-it run no longer drops its finding; `round_driver.py break-it-change` is the one edit the build session makes to a reviewer's break-it test.** See [Review: break-it tests run in the session's working copy](#review-break-it-tests-run-in-the-sessions-working-copy).

- **After switching.** **A build session that fixes a batch holding findings of one fix group makes one commit for the group and binds each fixed member to it, or the `apply-fixes` fold refuses `fix-group-split:<group id>` (some members listed `unfixed`, others not) or `fix-group-no-shared-commit:<group id>` (no single bound commit passes every member's test check).** See [Review: findings that share a root cause share one fix, test-carrying ones included](#review-findings-that-share-a-root-cause-share-one-fix-test-carrying-ones-included).

- **After switching.** **A light-lane review record no longer writes `shown-wrong` for a finding argued wrong; write `left-for-owner` with the argument. A caller that reads a verify record or verdict sees the new `held` list and the optional verdict field `pathReached`.** See [Review: only the verifier closes a finding as wrong](#review-only-the-verifier-closes-a-finding-as-wrong).

- **After switching.** **Nothing is owed at once: code review composes no grounding seat; remove a saved `grounding-seat` seat pin, which now reads as a pin for an unknown seat.** See [Review: the grounding seat is gone](#review-the-grounding-seat-is-gone).

- **Before switching.** **A project whose review profile says `mode: review-only` or `mode: unverified`, or that has no verify command, sets one first, or code review refuses to start.** See [Review: runs only as the loop, with a verify command](#review-runs-only-as-the-loop-with-a-verify-command).

- **After switching.** **A caller that passes `--max-rounds` above 4 or `next --max-rounds-absolute`, folds an owner gate with `advance --owner-artifact`, or reads the verdicts `held`, `stalled`, `capped-with-open-critical` or `capped-with-open-blocker` moves to the replacements listed; a review session started by the previous release now finishes, and an older one is refused and started again fresh. A saved `reviewGatePolicy` key in a project's core block is ignored and safe to remove.** See [Review: rounds stop at 4, and nothing waits on the owner mid-review](#review-rounds-stop-at-4-and-nothing-waits-on-the-owner-mid-review).

- **After switching.** **Nothing is owed: a caller that does not pass `--leave-out-file` to `engine_dispatch.py dispatch-review` sees no change.** See [Review: proven copies are given to no reviewer](#review-proven-copies-are-given-to-no-reviewer).

- **After switching.** **A caller that passes `--narrative-family` to `seat_map.py compose`, or reads `narrativeFamily` from a seat map or its receipt, drops it; nothing replaces it.** See [Seat map: the narrative family is gone](#seat-map-the-narrative-family-is-gone).

- **After switching.** **A project that implements with codex on a claude host and has no third model family live gets no reviewer until it adds one.** See [Seat map: the build session is a maker on every implementation engine](#seat-map-the-build-session-is-a-maker-on-every-implementation-engine).

- **After switching.** **A custom panel reviewer that writes its own findings file writes the object `{"findings": [...], "readParts": [...]}`, and a reviewer on a schema-delivered engine emits `readParts` on every result.** See [Review: round-1 reviewers return what they read](#review-round-1-reviewers-return-what-they-read).

- **After switching.** **Re-run configure once when the "rubric-version advanced" notice appears.** See [Review: the rubric version is 14](#review-the-rubric-version-is-14).

- **After switching.** **A caller that passes `next --fixer-vendor`, runs `correct-fixer-refusals`, passes `--fixer-transcript` or `rule --fixer-not-dispatched`, or answers `dispatch-fixer` moves to the `apply-fixes` step: the build session applies the fixes itself and reports `fixes`, `unfixed` and `coverageDecisions`.** See [Review: the build session applies the fixes](#review-the-build-session-applies-the-fixes).

- **After switching.** **A caller that passes `dispatch-write --landing-dir`, reads a `sandbox-landing-dir-*` refusal, imports `observed_refusals` or `record_paths.is_landing_dir`, or reads `$FIXER_MODEL` drops it; a saved `code-fixer` or `fixer` tier override is dropped and a saved codex pin under either key takes no effect and is listed as invalid; both are safe to remove.** See [Review: the fixer-only machinery is removed](#review-the-fixer-only-machinery-is-removed).

- **After switching.** **Nothing is owed: a reviewer's own `secondTest` mark is ignored, and a second-test seat that fails vendor authentication now leaves its held findings and first-pass survivors in the park receipt.** See [Review: the second-test seat's own marks are ignored](#review-the-second-test-seats-own-marks-are-ignored).

- **After switching.** **At each gardening pass the advisor appends the window's review-loop measures row and shows it in the gardening record.** See [Gardening pass: the review-loop measures row](#gardening-pass-the-review-loop-measures-row).

- **After switching.** **Each external reviewer's line in the review record now shows whether it read each calibration file its order named, with each file's hash and policy version as they stood at dispatch, and the record has a new `Test lens:` line.** Nothing is owed: records and runs written before this release read unmeasured, never "did not read". See [Review: each reviewer's line shows its calibration read](#review-each-reviewers-line-shows-its-calibration-read).

- **After switching.** **Nothing is owed: an advisor recovers pass-parked cloud builds by adoption (`send-back`'s new `adopt` and `adopting` lists and its `--confirmed` flag), a builder posts `review-rejected` on a 401 and its self-archive record when superseded, and `assess` reads archived or self-archived lanes as stopped.** See [Cloud builds: a pass-parked build is recovered by adoption](#cloud-builds-a-pass-parked-build-is-recovered-by-adoption).

- **After switching.** **Nothing is owed: builders are given three field rules — a command refused only for its form may be re-issued once in plain form, a headless lane never ends a turn with work still running, and a delete never rides a compound command.** See [Builders: three field rules](#builders-three-field-rules).

- **After switching.** **A carried finding left undecided by an abandoned review can now be settled as fixed by the driver's carriedChecks entry, under the same conditions as a left-for-owner one. No input or output shape changes: a carriedRechecks row for such a finding now reads fixed or kept where it read unchanged. Nothing is owed.**

- **After switching.** **Nothing is owed at once: an advisor marks a spec delivered at closure, marks a later ruling that changes delivered behavior on the spec instead of amending it, and marks specs delivered before this release when next touched, not all at once.** See [Specs: delivered specs freeze, and later rulings mark them](#specs-delivered-specs-freeze-and-later-rulings-mark-them).

- **After switching.** **Nothing is owed: a new spec now goes where the project's confirmed doc policy says, and an empty work-item folder an earlier run left in the project store can be ignored.** See [Specs: a new spec follows the doc policy](#specs-a-new-spec-follows-the-doc-policy).

- **After switching.** **Nothing is owed at once: the gardening pass reads two revisit checks from its next run, and a false PR claim is logged from the next time an act finds one.** See [Gardening: two revisit checks and a false PR claim count](#gardening-two-revisit-checks-and-a-false-pr-claim-count).

- **After switching.** **Nothing is owed: a launch whose ledger append reports failure is now read back, so a line that did land is no longer treated as lost and a worktree is removed only when no live reservation can name it.** See [Launcher: a reservation whose append reports failure is read back](#launcher-a-reservation-whose-append-reports-failure-is-read-back).

- **After switching.** **Nothing is owed: the review setup's verify-command doctor no longer calls a profile stale over a path its verify command may not run.** See [Verify-command doctor: check 6 fails safe](#verify-command-doctor-check-6-fails-safe).

- **After switching.** **Nothing is owed, except that a consumer that checks `sanitized_view` refusals or reads a successful view's `diffPath` and `diffBytes` must accept the change: `sanitized-view-diff-fully-withheld` is retired, and `diffPath` and `diffBytes` are `null` when there is no review patch.** A change made only of withheld config is now reviewed instead of refused, and a file or symlink named like a config folder is now withheld. See [Review view: a change made only of withheld config is reviewed instead of refused](#review-view-a-change-made-only-of-withheld-config-is-reviewed-instead-of-refused).

- **After switching.** **Nothing is owed, unless a spec package keeps its breakdown bodies outside `children/`, `seams/` and `epic.md`: then move them into that home and re-pin them before its spec PR's sheet is built.** A spec PR now gets a merge sheet without a code review record. See [Spec PRs: a merge sheet without a review record, and a fixed home for breakdown bodies](#spec-prs-a-merge-sheet-without-a-review-record-and-a-fixed-home-for-breakdown-bodies).

- **Before switching.** **Finish or abandon in-flight claude write runs.** A claude write run opened by an older plugin refuses its continuation: the spawn argv check rebuilds the sandbox settings from the current allow rules, and the run's stored settings lack the new assignment-prefixed rules. Open a fresh dispatch. See [Claude write channel: leading NAME=value assignments run](#claude-write-channel-leading-namevalue-assignments-run).

- **After switching.** **Nothing is owed: the advisor stops writing a share sentence at launch and applying a kind label at routing, and a project's stamped `dial` or `budgetN` is ignored. Existing `kind:machinery` and `kind:product` labels may be deleted by hand.** See [Advisor: the forward-share dial and the kind labels are retired](#advisor-the-forward-share-dial-and-the-kind-labels-are-retired).

- **After switching.** **Nothing is owed: an adoption's refusal for an earlier cloud lane now counts only lanes that could still write the adopted branch, and every refusal's `remedy` names a step the advisor runs itself.** See [Launcher: an adoption counts only the lanes that could still write the adopted branch](#launcher-an-adoption-counts-only-the-lanes-that-could-still-write-the-adopted-branch).

- **After switching.** **Nothing is owed: a cloud lane stopped by its account's usage limit is now recovered without the owner, and a cloud builder that wakes after a newer launch took its issue over stops without pushing. A consumer that relied on a bound lane's gone branch needing no session listing must now supply the session read.** See [Recovery: a cloud account at its usage limit recovers without the owner](#recovery-a-cloud-account-at-its-usage-limit-recovers-without-the-owner).

### Cloud builds: a pass-parked build is recovered by adoption

- **Why.** A cloud session gets the reviewer pass only when it starts, so a renewed pass never reaches a session that is already parked. A message could not make it run its review.
- **What an advisor now does.** After a `cloud_pass.py record-confirmation` that answered, run `cloud_parked.py send-back --repo-root <root> --confirmed`. A parked build whose session started before the renewal is listed once under `adopt`, never under `sendBack`, and then under `adopting` on each later run until a replacement launch has started. A session that started after the renewal is still under `sendBack`. `send-back` launches nothing itself. See [Lapsed-pass parks and the send-back](skills/showrunner/reference/orchestration.md#lapsed-pass-parks-and-the-send-back).
- **What a builder now does.** On a 401 from the reviewer it posts the `comment` from `cloud_builder.py review-rejected`, and parks. `cloud_parked.py notice` classes that park as a pass park with `cause: rejected`. A superseded builder posts the `self-archive` record, naming its launch id and pushed head, and archives its own session before its PR closes.
- **What `assess` now reads.** A lane whose session reads archived, or whose issue holds a self-archive record naming its launch id, reads `stopped` (evidence `session-archived` or `self-archived`) even when its park comment is newer than its pushed work. `successor` adopts the head the record names.

### Builders: three field rules

- **A command refused only for its form may be re-issued once in plain form.** The stop rule (`lib/command_refusals.py`, `STOP_RULE`) gains its second exception. A refusals entry's non-null `route` is now valid with `refusedBy: permission` as well as `hook` and `sandbox`; the `refusals[i].route needs refusedBy hook or sandbox` fault is gone and `ROUTE_REFUSED_BY` is removed. A refusal about what a command does stays a stop.
- **A headless lane never ends a turn with work still running.** The launch doctrine gains a standing ruling, `turn-end`, so every launched builder, local and cloud, is given the turn-end rule verbatim (`rubric/launch-doctrine.md`, `lib/launch_doctrine.py`).
- **A delete never rides a compound command.** `DELETE_RULE` in `lib/command_refusals.py` is carried by every `dispatch-write` order, the native implementer preamble, `agents/implementer.md` and review-code's in-session fix step. The launch doctrine gains a tenth standing ruling, `no-compound-delete`, whose text is `DELETE_RULE`, so the builder session itself is given the rule in every launch prompt, local and cloud. review-code's own setup recipes (the per-round diff write and the `meta.json` write in `skills/review-code/SKILL.md`) no longer put a delete inside a compound command; they still halt on the same failures with the same messages.

### Gardening pass: the review-loop measures row

- **What an advisor now does at a pass.** At duty 3, before the walk, run `lib/review_measures.py row --input <file> --from <day> --until <day> --cwd <root>`. It appends one fixed-shape row of review-loop measures for the window to `state/review-loop-measures.jsonl` in the project store, or replaces the row already there for the same window. The input file carries the window's review records, CI runs, misses log, vet receipts, the day cap choices began to be recorded, and any monthly or sampled measures. Its docstring names each key. See [The gardening pass](skills/showrunner/reference/owner-decisions.md#the-gardening-pass).
- **In the gardening record.** Paste what `review_measures.py render --cwd <root>` prints: the window's row as a table and a chart across windows. The seating check's row file is the row's `seatingRow`.
- **Nothing reads it between passes.** A measure whose input is missing reads unmeasured with its reason, never zero, and no check fails on any value. A window before cap choices were recorded reads that measure unmeasured.
- **Reviewer cost reads unmeasured until review records carry `sessionCost`.** The row reads each review session's cost only from its latest record's `sessionCost`, when complete. A record with no `sessionCost` field reads unmeasured, and the window's cost figures leave its PR out and say so in `prsLeftOut`. Light-lane and micro-lane review records never carry `sessionCost`, and a hand-submit session's is incomplete whenever a seat ran, so the cost figures always leave those reviews out.

### Review: each reviewer's line shows its calibration read

- **On each reviewer's line.** A row credited from an engine record carries `calibrationRead`, one entry per calibration file the seat's order named, each `read`, `not-read` or `unknown`; its line says which. `unknown` means the engine's event stream could not tell, and is never a claim the file went unread.
- **On the record.** A `testLens` part and one `Test lens:` line say whether the test lens ran, on which commit, whether that is the final commit, what calibration it read at which policy version, and how many findings it raised. A project's test-lens rule reads these two; the review run writes them on every review, so no builder-written test-lens record is owed.
- **Unmeasured, not "did not read".** A credited row with no `calibrationRead` key, a row reported by the session, and a record with no `testLens` read `calibration read: unmeasured`, `calibration read: not shown (no engine record)` and `Test lens: unmeasured`; none reads "did not read".

### Review: a finding names its kind of mistake, and every place with it is fixed

- **Named everywhere.** A finding names its [kind of mistake](rubric/glossary.md#kind-of-mistake) and every other place in the change that has it, on lines the change touched. A place on an untouched line goes on the outside list, under the raising reviewer.
- **Every place fixed.** The fix auditor answers each named place, and a place left unfixed or unanswered keeps the finding open.
- **The search description.** Reviewers are asked to write a [search description](rubric/glossary.md#search-description) on every finding (a `null` is kept, not refused). The reviewer that raised the finding writes it, and it is what the search for copies of a confirmed Important or Critical finding uses; the glossary entry is the one home of that rule. The review stamps its author from the vendor that actually ran the seat, and a description from a maker's family is never stamped.
- **On the record.** The finding shows "kind of mistake: …" and "also in this PR: … (n of m fixed)".

### Review: a partly fixed finding says how many places were fixed

A finding fixed in some but not all of the places it names used to read "0 of m fixed" in the review record's summary, because a place showed as fixed only once the whole finding was cleared. Now a finding that is not yet fixed shows each place the latest authenticated fix audit answered, so the summary says how many places were fixed so far. The wording changed from "n of m fixed" to "fixed in n of m places"; "all fixed" is unchanged. Nothing is owed: the record's per-place shape is unchanged.

### Review: a confirmed bug sets off one search of the whole repository

- **One search per finding.** In round 1, each finding the verifier confirmed as Important or Critical gets one repository-wide search, once, before synthesis. It uses only the [search description](rubric/glossary.md#search-description) the independent reviewer wrote; a finding with no description, or one written by a maker's family, is searched for by nobody, and the receipt says the search did not run.
- **Searchers.** The search is done by cheap searchers over the head's tracked files, in up to four parts, and they only search; they judge nothing and are never reviewers on the record. The phase is `dispatch-sweep`, its seats are `searcher:<sweepId>:<part>`, and its run kind is `search`.
- **Where a copy goes.** A copy on a line the change touched becomes a finding of its own, is graded by the verifier in one more pass and is then fixed with the others; a copy the verifier does not grade stays open and is never fixed. A copy on any other line goes on the outside list, under an entry of its own for that search, shown as `from sweep <sweepId> by searchers`. A copy at the finding's own place is not counted again.
- **On the record.** The round record holds a `sweeps` row for each search: the parts that answered, and the copies found inside, outside, covered and dropped. A review closed before the searchers' results were folded in still lists their hits.

### Showrunner: each escape names what would have caught it

- **The escape line.** A review escape's misses-log entry, and a false PR claim's, ends with one line spelled `caught by: <kind> — <the exact fix>`. The kind is one of eight: `claude-md-rule`, `focus-hint`, `plugin-reviewer-instruction`, `one-time-sweep`, `permanent-check`, `environment-test`, `risk-setting-or-leftover-rule` or `nothing-reachable`. The fix is the sentence to add or the search to run. The act that logs the escape decides the kind by six questions asked in order (`skills/showrunner/reference/owner-decisions.md` § Every grading keeps its scoring, and the misses log).
- **At the gardening pass.** The advisor adds each escape's `kind` to the tally's escape input. `review_learning.py tally` returns a new key, `escapesByKind`, beside the per-seat tally: a count for each of the eight kinds plus `unmeasured` for an escape with no kind, and `null` wherever the escape counts are `null`. A `kind` outside the eight reads malformed, so the tally reads `incomplete-evidence`. The owner can veto each call, and duty 3 routes each kind to its home. A single escape with a determinate fix may produce a proposal without waiting for the seat windows.
- **Two new proposal kinds.** `review_learning.py apply` accepts `kind: focus-hint` (keys `schema`, `kind`, `hint`, `ruling`) and `kind: claude-md-rule` (keys `schema`, `kind`, `rule`, `ruling`), through the same owner-yes and Canon path as `risk-and-trust` and `standing-ruling`. The hint or rule is one plain line. A focus hint joins the review settings' Focus hints section; a CLAUDE.md rule joins the project's CLAUDE.md, left uncommitted for the advisor to land: on the Canon entry's branch when Canon is in the project's repository, otherwise through an ordinary project PR. With no such file, `apply` refuses `target-missing`; with a file that is not UTF-8 text, `target-unreadable`; and in a cloud session a focus hint is refused `calibration-write-in-cloud-session`. Each writes nothing. An applied result carries `calibration: "focus-hint"` or `"claude-md-rule"` and `set: {action, path}`, where `action` is `written` or `noop`.

### Review: a big change is reviewed in slices

- **Slices by size.** A change whose countable lines are over the bar (1,000) is reviewed in round 1 in slices cut by size, never by folder, each slice with its own code and test reviewers and a security reviewer where the slice touches a risk area or its risk is unclear. Splitting a big change into separate PRs stays the first answer. The rules are in [Big changes: slices, unread parts and the seams check](skills/review-code/reference/round-driver.md#big-changes-slices-unread-parts-and-the-seams-check).
- **Every unread part is reviewed.** After the slices report, each part a slice reviewer did not list as read becomes a new slice with the same reviewers, in up to two further waves. What is still unread after the last wave is recorded in the review record's `unreadShare`, filled on every sliced change.
- **One seams check.** One reviewer reads the whole change for problems between slices, once, in round 1, after the slices and before the verifier. It replaces the gap sweep, and the split by top-level folder (over 1,500 changed lines or 20 files) is gone.
- **Payload and phase.** The panel payload's `shards` and `big` keys are gone; it carries `slices` (`{id, seats}`) and, on a sliced round 1, a roster of whole-change seats plus `<lens>:<slice id>` seats. The `dispatch-gap-sweep` phase is gone; the `dispatch-seams-check` phase replaces it.
- **Saved sessions.** A session saved at the gap-sweep step continues past it when loaded.
- **Read lists.** An engine reviewer's `readParts` in the record is the list the dispatch runner graded for that run. A landed list that differs is refused `evidence-read-parts-mismatch`, and a landing with no list takes the runner's.

### Review: a ruling refuses an id that names more than one finding

- **Ambiguous ids.** `round_driver.py rule` refuses `ruling-target-ambiguous` when the ruling's id names more than one finding across the session's verifier attempts (a staged id like `v0` is reused every round and by the second-test pass). The refusal lists the candidate findings and their `findingKey`, and nothing is written. A ruling that names the finding by its `findingKey` binds; a unique id binds as before. Nothing is owed by a consuming project.

### Claude write channel: sandbox placeholders are removed at fold

- **What changes.** On Linux a claude write run no longer leaves the sandbox's empty, read-only placeholders (`.bashrc`, `.gitconfig`, `.mcp.json`, `.idea`, `.vscode`, the `.claude` settings files and the rest of `SANDBOX_PLACEHOLDERS`) at the root of the build worktree. The run records which of those paths exist when it opens, and its fold removes one only when it is new, empty and read-only; it removes nothing else. The folded result gains `placeholderSweep`. See [Supervised write dispatch](skills/workhorse/reference/dispatch-mechanics.md).
- **Nothing is owed.** A run opened by an older plugin has no snapshot, so its fold removes nothing and reports `incomplete` with `baseline-missing`. A run that is abandoned rather than folded is not swept.

### Review: a finding that repeats an earlier one keeps its outcome

- **Repeat marks.** Code review marks a finding that repeats one of the PR's earlier findings and keeps the earlier outcome, unless the verifier finds it no longer holds. The rule is in [Repeats](skills/review-code/reference/synthesis-pass.md#repeats).
- **`next --earlier-findings <path>`.** The build passes the PR's earlier findings on the first `next`, beside `--prior-comments`: the JSON that `review_record.py read --pr <N>` prints, saved as `<session dir>/earlier-findings.json`. A session that does not pass it gets exact-identity matching against its own earlier rounds only, and the round record discloses `earlierFindingsUnavailable` with reason `not-supplied`. See [next / submit protocol](skills/review-code/reference/round-driver.md#next--submit-protocol).

### Review: findings on untouched lines go on the outside list

- **Raised, not dropped.** A finding cited on a line the PR did not touch is no longer dropped at compile. The touched lines are the added lines and the line on each side of a deletion. The finding goes to the review record's "Outside this PR" list (`outsideThisPR`) under the reviewer that raised it. A reviewer raises at most 3 from its own reading, and every one raised is kept. A gap sweep's hits stay together under the sweep's own entry and are not counted against any reviewer. The rule is in [the base rubric](rubric/review-base.md) (Verification rule 2).
- **Never fixed, never blocking.** An outside finding does not go to the fix, does not block the merge and does not become an owner card. It never counts toward a round's decision, the extra audit round's included. `compileDrops` no longer carries the reason `outside the round diff scope`.
- **Sorted at the vet.** The advisor sorts each outside finding into a proposed follow-up filing, which waits on the owner's word, or a dismissal with its reason, and records the sort in the receipt field `**Outside this PR.**`. See [The outside list](skills/showrunner/reference/vet-receipt.md#the-outside-list).

### Review: break-it tests run in the session's working copy

- **Where a test runs.** The build session runs each break-it test once, exactly as written, on the unfixed code, in its own working copy at the reviewed head, before the verifier grades. There is no throwaway copy and no linked dependency folder; the working copy's own installed `node_modules` is used as it is, and the run's temporary files go to the session folder. The working copy is left as it was: the written test file is removed and anything the run changed in git is restored.
- **Refs left.** The run record gains `refsLeft`, always present and empty when none, naming each other ref the run's time window saw change, sorted. Only HEAD and the branch it points at are restored; any other ref is left as it is.
- **A pass drops nothing.** The run judges nothing. Its output is saved with the finding (the round record's `breakItRuns`, the finding's `breakItRun` stamp, the review record's `breakItRuns` part) and handed to the verifier. A passing run no longer drops the finding.
- **The run reasons.** A break-it run is recorded not-run with `working-copy-not-at-head`, `working-copy-dirty`, `working-copy-restore-failed`, `scratch-unresolved` or `working-copy-unreadable`. A run that fails to restore the working copy withholds certification. The reasons `copy-failed`, `dependency-link-failed` and `dependency-link-unsafe` are gone from break-it runs.
- **Attached tests.** The test reviewer can attach a break-it test to any finding it can prove that way. The finding keeps its own taxonomy, `file:line` and scope, and its `suggestion` is the `break-it-test v1` block. Attached tests have no cap; the cap of three per review counts only per-area tests (`taxonomy: break-it-test`).
- **`break-it-change`.** `round_driver.py break-it-change --session-dir <D> --finding <the staged id or finding key> --content-file <file> --why <text>` is the build session's one edit to a reviewer's test, for a test that cannot run as written for a reason inside the test itself, such as a compile, syntax or type error. It is accepted only while the round waits on the verifiers, runs the changed test again, records both runs with the finding (the second carries `changedWhy`), rewrites the finding's `suggestion` block and re-emits the verifier orders at a fresh attempt. It returns `{"ok": true, "finding": <id>, "run": <the new run record>}`, or `{"ok": false, "reason": <token>}` with one of `break-it-change-not-at-verifiers`, `break-it-change-finding-unknown`, `break-it-change-no-test`, `break-it-change-why-missing`, `break-it-change-content-unreadable` or `break-it-change-content-unchanged`. See [break-it-change](skills/review-code/reference/round-driver.md#break-it-change).

### Review: findings that share a root cause share one fix, test-carrying ones included

- **Grouping.** Synthesis merged every group of findings that shared a root cause into one finding. A finding that carries a break-it test is now never merged into another finding: it keeps its test and its runs, and the group's other members merge as before. The group's resulting findings form a fix group when they number two or more and include a test-carrying one. `verification.merge_and_rank` returns them as `fixGroups` (`{"group_id", "member_ids"}`) beside `merges`, which lists real merges only. The rule is in [Synthesis merge + rank](skills/review-code/reference/verification-pass.md#synthesis-merge--rank).
- **One fix.** The driver mints the group's id and stamps each member with `fixGroup` (`{"id", "members"}`); the round record gains `fixGroups`. The fix batch is closed over fix groups, and a slice never splits one, so it may exceed `fixBatchCap` by the rest of a group. The build session makes one commit that holds every test-carrying member's test and a change beside them, and binds each fixed member to it. The new refusals are `fix-group-split:<group id>` and `fix-group-no-shared-commit:<group id>`. See [The `apply-fixes` step](skills/review-code/reference/round-driver.md#the-apply-fixes-step).
- **Audit and record.** Each member keeps its own audit target and break-it test comparison; an audit target and a batch sibling carry `fixGroup` as `{"id", "members": [the other members' keys]}`. The review record lists every member as its own finding with its own `breakItRuns`, plus a `fixGroup` part `{"id", "members", "commit"?}`, and the findings summary line reads `· one fix shared with <N-1> other finding(s) (group <id>)`. A member that a later round repaired alone (a later binding whose commit binds no other member of its group) reads `repaired alone after the group's shared fix (group <id>)` instead, and its stored `fixGroup` carries `repairedAlone: true`.

### Review: only the verifier closes a finding as wrong

- **Grades.** Every finding the verifier judges carries `grade`, `{"verdict": "confirmed" | "plausible" | "wrong", "reason": …}`, on the finding, its ledger row and the review record. A grade a reviewer supplies on its own finding is removed when findings are staged.
- **`shown-wrong`.** The record writer accepts `shown-wrong` only for a finding the verifier closed in the session (a refuted row with the verifier's wrong grade, or one merged into such a row) or one the latest earlier record on the PR already listed as shown wrong. Any other `shown-wrong` in an account is refused `review-account-invalid`, and a refuted ledger row without the wrong grade stays open. A light-lane account writes `left-for-owner` for a finding argued wrong.
- **The missed-path step.** A verdict may carry `pathReached` for a finding whose break-it test passed. `pathReached: false` holds the finding (listed in the verify record's new `held` list); the driver emits the new phase `dispatch-second-test`, runs the one more test a fresh test-role run writes, and re-dispatches the verifiers over the held findings. The new decision kinds are `second-test-held`, `second-test-unseatable` and `second-test-held-again`; the round record gains `secondTest` and, when no reviewer can be seated, `secondTestUnseatable`. A caller that does not read these sees no change.

### Review: rounds stop at 4, and nothing waits on the owner mid-review

- **The two owner-facing phases.** `present-judgment` and `present-stall-menu` are no longer emitted, and `advance` no longer parks at them (`advance-judgment-park`, `advance-stall-park`). A blocking finding only the owner's choice can settle (`tradeoff: true`) is held out of the fix batch; record a `rule` decision (guidance or out of scope) on it to settle it in the session, or the session hands back `handed-back` / `owner-choice-open` and the finding reaches the owner as a leftover at the vet. When the same fix fails its audit in two rounds in a row, the session makes one recovery attempt (the fix step is set again, none in the cap round) and, if it still fails, hands back `handed-back` / `fix-keeps-failing`. The stall choices (`one-more-round`, `accept-the-disclosed-risk`, `hold`) and their refusals (`stall-choice-retired:<name>`, `stall-choice-not-offered:<name>`, `stall-choice-missing`, `stall-accept-risk-not-eligible`) are gone with the menu.
- **`advance --owner-artifact`.** The flag is removed, with its refusals `owner-artifact-terminal`, `owner-artifact-unreadable` and `owner-artifact-shape`. There is no owner artifact to fold; use `rule` to record a ruling.
- **`next --max-rounds-absolute`.** The flag and the `maxRoundsAbsolute` config key are removed, and so is the round-ceiling halt (reason `round-ceiling`). There is no ceiling above the cap.
- **`--max-rounds`.** It accepts 1 to 4 on a fresh session; any other value is refused `max-rounds-invalid`. The skill passes `--max-rounds 4`, and the one constant is `round_phases.ROUND_CAP`.
- **The new verdict.** `handed-back` ends a session that still has something open, with the decision kind `round-cap` (the cap round ended with something open, every open finding listed with its outcome), `fix-keeps-failing`, `owner-choice-open` or, after the extra audit round, `extra-audit-open`. A caller that maps verdicts to a result file maps `converged` to `exit_clean` and every other verdict, `handed-back` included, to `halt`.
- **The retired verdicts.** The driver no longer writes `held`, `stalled`, `capped-with-open-critical` or `capped-with-open-blocker`; each is replaced by `handed-back` with the decision kind above, and `halted` is written in three cases: the verify gate (decision kinds `verify-fail`, `verify-skip-but-configured` and `verify-unresolved`), the stop for a head that now needs a larger seat map than the session was composed with (`lane-expanded-recompose`), and the library `run_loop`'s guard against a loop that never terminates. The `("halted", "round-ceiling")` pairing is read-only: a reader meets it, and the retired verdicts, only in the state of a finished session of an earlier generation.
- **`checkpoint --stop-reason`.** The accepted values are `tripwire` and `park`; `held` is refused `checkpoint-stop-reason-unknown`.
- **A session from the previous release.** The session generation is now 7; the previous release stamps 6. An unfinished generation-6 session at the current state version, 5, is no longer refused. It finishes under the round cap it recorded at its start, its stored `maxRounds` (often 7), applied as the round boundary with no ceiling above it and no owner gate. One waiting at the judgment gate ends `handed-back` / `owner-choice-open`, and the gate's findings show as owner-choice leftovers; one waiting at the stall menu ends `handed-back` / `fix-keeps-failing`. Its `sessionGeneration` stays 6 on disk. A session of generation 5 or older, one with a non-integer generation, and a generation-6 session at an older state version are still refused with `session-from-earlier-version` and started again fresh, in a new session directory; `restarted-on-upgrade.json` and the refusal shape are as before.
- **The gate-policy calibration is retired.** The gate-policy module and its shipped layer file, the `reviewGatePolicy` core key, `core_md.py write-review-gate-policy` and the configure screen's gate-policy section are gone. A project whose core block still holds a `reviewGatePolicy` key loads with no refusal, and the key is ignored. `configure`'s confirm re-render drops it; the surgical writers (engine preferences, project configuration, vet checks and the others) leave it in place. Removing it by hand is safe.
- **The extra audit round.** When a session hands the PR back at the cap with a fix the cap round applied and no audit checked, the advisor may order one extra audit round at the vet; the build session that holds the session directory runs `round_driver.py extra-audit --session-dir <session dir> --order-file <file> --by <who> --pr <N>` and then continues the `next` / `advance` loop. The round dispatches only the fix audits, runs no panel or new search, and ends `converged` or `handed-back` / `extra-audit-open`. One is allowed per PR. Like `rule`, `extra-audit` is not on the plugin-script approval hook's verb list, so it goes through the normal permission check. In the review record `rounds.count` does not count it, `rounds.extraAudit` is `{"why": …}`, and `stoppedAtCap` is true for `extra-audit-open`. The finalized receipt is copied to `round-receipt.superseded-1.json` before the session reopens, and the extra round writes a fresh `round-receipt.json`. See [The extra audit round](skills/review-code/reference/round-driver.md#the-extra-audit-round).

### Review: later rounds check only the fixes

- **No panel after round 1.** Every round after the first runs only the fix auditor over each fix and the scoped finder over the code the fixes touched. The driver no longer runs a full panel in a later round, and no confirmation panel follows the last fix. The confirmation limits and the Critical and cross-cutting triggers that scheduled one are gone, and a later panel no longer marks a fix `fixed` by not raising it again.
- **The certification shape.** A review that needed fixes ends `converged` on a round's audit and scoped finder, and its certification reads `audited-chain`. `full-panel-confirmed` is written only for a review whose round-1 panel found nothing to fix. A finished session of an earlier version can still carry either shape and the old `full-panel-not-reraised` receipt; readers still accept them.
- **An unknown fix surface hands the PR back.** When the driver cannot work out what a round's fixes changed (the post-fix diff cannot be read, the round's baseline diff is missing or stamped for another round, or the fixes' own diff cannot be computed for a file), the session ends `handed-back` with the new decision kind `fix-surface-unknown`, with every finding kept with its outcome or shown open. It used to run a full panel. The extra audit round keeps its own `extra-audit-open` handback.
- **A saved session waiting at a later-round panel.** A session saved at a panel in round 2 or later, or at the verify gate that was to be followed by one, is handed back as `handed-back` / `later-round-panel-retired` the next time any command loads it. Nothing re-emits or folds that panel.
- **The audit result carries three answers.** Every fix-audit result now requires `checks` (`right`, `brokeNothing`, `testWouldFail`, each `yes` or `no` with a reason), and `testMatch` (`matches` or `weakened`) where the committed break-it test was changed from the test role's version; a result without them is refused at submit, and a clearing ruling with any `no` is not discharged. A committed break-it test that is missing, or changed without the build session's explanation, or weakened, blocks its fix (`break-it-test-mismatch`).
- **The scoped finder's diff.** Its order is given only the fixes' own diff, `round-<N>/fix-delta.diff` (the change between the reviewed diff and the post-fix diff, each file under its `diff --git` line, proven copies left out), in place of the head diff. The scoped hunks file holds the head lines the fixes changed, and the fix auditor's inputs leave proven copies out as well.

### Vet slot: findings left for the owner are named before ready

- **The rule.** Every id in the latest review record's `leftForOwner` list must appear in one line under the PR body's `## What we're accepting`, byte for byte as a whole token, together with that finding's title (a finding with no title is checked by its id alone). Its one home is `lib/leftover_accepting.py` (`missing`, over what `review_record.py read --pr <n>` returns and the PR body).
- **`vet_slot.py handback --pr <n> --repo <owner/name>`.** After the body checks pass, it now reads the PR's comments and refuses `leftover-not-accepted`, naming each missing id with its title, or `review-record-unreadable` when no review record can be read. The builder runs it after the record is written and before the ready mark. `handback --body-file` is unchanged: it has no record to read.
- **`vet_slot.py write`.** A slot whose verdict line reads `**Verdict: READY**` refuses the same two ways, and writes nothing; a NOT-READY or PARKED slot is not checked, so a send-back can always be written.
- **The light lane.** A light-lane PR whose review left a finding for the owner opens as a draft and is marked ready only after the PR-mode handback check passes on its written record.

### Review: proven copies are given to no reviewer

- **Proven copies are not in an engine reviewer's patch.** `engine_dispatch.py dispatch-review` takes `--leave-out-file <path>`, a JSON file `{"schema": "leave-out/1", "files": [<repo-relative path>, ...]}` that the review loop's driver writes at `<session dir>/reviewer-leave-out.json`. With `--diff-base`, the patch in the sanitized view (`SUPERHEROES_REVIEW_DIFF.patch`) leaves out every listed changed file the change proves a byte-for-byte copy of a named source, and the seat's notice says how many were left out and that their absence is not a finding; the `sanitizedView` receipt keys are unchanged. A malformed file refuses `sanitized-view-leave-out-invalid` before anything is spawned (with or without `--diff-base`), a change whose every file is left out refuses `sanitized-view-diff-empty`, one whose only non-config file is left out beside a withheld config file is reviewed as config only, and on a continuation the flag is accepted and ignored. A caller that does not pass the flag sees no change.
- **The proof.** `next --copy-proof <path>` checks the proof once, when the session starts, and the review record lists the copies as `provenCopies`.

### Review record: new parts, shown only when present

- **Findings in the summary.** The record's summary now lists each finding with its outcome under a `Findings:` line; at the compact levels it gives the count and the full list stays in the record.
- **Roles on the reviewer line.** The `Reviewers:` line now names the review's roles (the panel lenses, then verifier, synthesis, fix auditor, scoped finder, gap sweep) when it finds any.
- **Cost on every reviewer row.** Each record row carries `cost`, `{tokens, minutes}`, computed by the writer from the engine's run record. A value it could not measure is null, never zero, and trimming a long record does not remove it. An account cannot set it.
- **Other parts, only once a review fills them.** `rounds.extraAudit`, `rerunChecks`, `synthesisRounds`, `outsideThisPR`, `unreadShare`, a reviewer row's `readParts`, and a finding's `grade`, `repeatOf`, `breakItRuns` and `kindOfMistake` appear on a record only when the account carries them. A record without them reads as before. `outsideThisPR` lists each finding a reviewer raised on untouched lines, under that reviewer's name; a full-lane session fills it from the driver and a light- or micro-lane account lists it by hand. See [Parts that show only when present](skills/review-code/reference/review-record.md#parts-that-show-only-when-present).
- **Abandoned sessions.** The record of an abandoned session now lists a finding that was recorded but never folded into the loop as open, with the reason saying so, instead of leaving it only in the raw findings files.

### Review: the grounding seat is gone

- **The seat.** Code review's grounding seat, its agent (`agents/grounding-seat.md`), its stage (the `grounding_stage` module, all of its `stage`/`check`/`attest` verbs) and its reference are gone; no roster composes it.
- **What checks the PR's claims instead.** The advisor's vet checks the PR's self-claims (the DoD table, the degradations list, the receipts claimed); code review's step 7 keeps its inline DoD-table check.
- **The record.** A new review record has no `seatsNotRun` list and no "Not run:" line; an account row carrying `notRunReason` is refused `review-account-invalid` (the writer's existing account refusal; `test_grounding_retired_c1l2.py` pins it). An earlier record that carries `seatsNotRun` still reads, and no merge sheet shows it. The merge-sheet word `historyNotRun` is gone.
- **The region reader.** A caller that imported `REGION_MARKERS` or `read_region` from `grounding_stage` imports them from `lib/pr_body_regions.py`, unchanged.
- **Seat pins.** A saved pin keyed `grounding-seat` is reported as a pin for an unknown seat; remove it.
- **The script allowlist.** `grounding_stage.py` is off the plugin-scripts hook's approved list (eight scripts).
- **Unchanged.** The spec checks' grounding reviewer.

### Review: runs only as the loop, with a verify command

- **The flag.** `--review-only` (one review pass, then a written presentation) is gone, with its presentation contract; passing it prints that it was removed and runs nothing. `--post` is answered the same way.
- **No verify command.** A project with no verify command, or whose profile's `## Verify` says `mode: review-only` or `mode: unverified`, can no longer run code review: review-code refuses at Setup, before any reviewer is dispatched, with "Code review is not available until a verify command is set. Code review needs a command that verifies this project's code; set one with /superheroes:configure." Set one with `/superheroes:configure` (or the `verifyCommand` field of the project's core calibration). Setup on a project with no detectable command now records none and shows the owner that message.
- **Someone else's PR.** A PR whose base repository is not this project's (`base-repo-mismatch`), or a branch-guard refusal, now says plainly that reviewing it is not supported; no read-only route is offered.
- **The resolver.** `lib/review_code_config.py`'s output drops `verifyMode` and adds `verifyRefusal` (null, or `{reason: "verify-command-required", message}`); a caller that read `verifyMode` reads `verifyRefusal` instead.
- **Panel orders.** The PR-checkout lines (`PR_CHECKOUT_*` placeholders) are gone from the panel order; nothing created the checkout once the read-only path went.
- **In flight.** A review session already running when the project adopts this release is not stopped by this change.

### Seat map: the narrative family is gone

- **The flag.** `seat_map.py compose --narrative-family` is removed; passing it is now an argument error.
- **The key.** The seat map and its receipt no longer carry `narrativeFamily`, and `seat_map.build()` no longer takes a `narrative_family` argument. Nothing replaces them.
- **A stored seat map.** One that still carries the `narrativeFamily` key reads as before, and the key is ignored.

### Seat map: the build session is a maker on every implementation engine

- **What changed.** On `seat_map.py compose --implementation-engine <engine>`, the host model's family (the build session, which applies the review's fixes) is now always a maker and is kept off every review seat, whatever the implementation engine. Before, only a `claude` implementation engine did this.
- **The record.** When the host family is known and differs from the author family, compose records `maker-family-split`. When the host model is unknown, the claude host family stands in as before.
- **What it means.** Codex implementing on a claude host keeps anthropic off every seat. Where only claude and codex are live, every seat reads not run, so such a change gets no reviewer until a third model family is live.

### Review: round-1 reviewers return what they read

- **The list.** Each round-1 panel reviewer returns `readParts`, the files and line ranges at the reviewed head it read, beside its findings. A host panel reviewer writes the object `{"findings": [...], "readParts": [...]}` to its landing path instead of a bare array.
- **The record.** The review record's reviewer row carries it (`read <n> files, <m> lines`). A panel reviewer that ran and returned no list, or a malformed one, reads `read nothing`.
- **The result schema.** The strict review result schema now requires `readParts` on every branch: an array or null on a findings result, null on every other result kind. A reviewer on a schema-delivered engine emits `"readParts": null` outside a panel findings result.
- **A run in flight.** A review run opened before the change still replays, with no list.

### Review: the rubric version is 14

- **The marker.** The review rubric's version marker is now 14, because its findings format gained the read list.
- **The notice.** Each calibrated project sees one "rubric-version advanced" notice from the review's staleness check. Re-running configure re-stamps it.

### Review: the build session applies the fixes

- **The step.** The round driver's `dispatch-fixer` phase is gone. In its place `next` returns `apply-fixes`, which the build session fulfils itself, as it fulfils `run-verify`. No separate fixer agent, fix order, order file, envelope stub, orders manifest, order lint or locked-down fixer sandbox takes part. The payload carries `batch` (the findings to fix, the same rows as before), `fixBatchPath` (`round-<N>/fix-batch.json`, or `fix-batch.<i>.json` for a later slice), `guidancePath` (`round-<N>/fix-guidance.md`, or `fix-guidance.<i>.md`: the owner or advisor guidance for the batch's findings, or `null`), `startHead` (HEAD when the step was set; `null` without a repository root), `landingPath` (the bare-payload landing for the `advance` path) and `prBodyPath` (the staged PR body, `<session>/pr-body/staged.md`; present only when one is staged). `--fix-batch-cap` stays: it is the most findings one `apply-fixes` step carries. See [The `apply-fixes` step](skills/review-code/reference/round-driver.md#the-apply-fixes-step).
- **The report.** The session reports a JSON object: `fixes` is required and is a list; `unfixed` and `coverageDecisions` are optional lists. A `fixes` entry `{"finding": <the finding's key or staged id>, "commit": <full sha>}` binds a finding to the commit that fixed it, and is required for every finding that carries a break-it test. An `unfixed` entry `{"finding", "why"}` names a finding the session could not fix; it is not credited as fixed, and the next audit judges it. `headDiff` and `headDiffPath` stay optional cross-checks. The report folds on the path the session already uses, like every other phase: a hand `submit` on a hand-path session, or writing it to `landingPath` and calling `advance` on a durable-record session. A PR-body finding is fixed by editing the file at `prBodyPath`, which is never committed.
- **The test rule.** A finding whose `suggestion` is a `break-it-test v1` block carries a test. The session writes it at the block's `path`, byte for byte, keeps it, and commits it in the same commit as the fix; it never edits or weakens the test, and never runs a formatter or autofix over it. The driver reads what was committed from git, never from the report. For each such finding not listed `unfixed`, the report must bind it to a commit that is reachable from HEAD, is not reachable from `startHead`, and changes at least one path other than the test, and the test must sit at the block's path with the block's bytes. A failed check refuses `fold-refused` with detail `fix-without-break-it-test:<finding key>:<why>`, and leaves the step pending with the same phase and attempt. `<why>` is `no-binding` (no `fixes` entry binds the finding to a commit), `commit-unknown` (git does not know the commit, or it is not reachable from HEAD), `commit-not-in-step` (the commit is reachable from `startHead`), `test-missing` (no file at the block's path, in the commit when it adds or changes that path, else at `startHead`), `test-bytes-differ` (that file is not the block's bytes), `no-fix-change` (the commit changes no path but the test) or `unverifiable` (the driver could not read git: no repository root, base reference or step start head). A binding that names a finding outside the batch refuses `fix-finding-unknown:<value>`, and an `unfixed` entry outside the batch refuses `unfixed-finding-unknown:<value>`. A hand `submit` whose report is mis-shaped is refused first, with a reason naming the field (for example `` `fixes` is missing ``), and the driver journals `apply-fixes-shape`. A step with no commit at all is not a refusal.
- **The makers.** The build session is a maker of every fix it applies. The family the driver bars from auditing a fix is the build session's own, read from the seat map at session start (its host family, else its author family, mapped to the registered vendor whose models sit in that family); without a seat map, or when no registered vendor sits in that family, it is unknown and the audit runs as a disclosed degraded audit. The review record lists that family among the makers, with source `build session's fixes`.
- **Removed.** `next --fixer-vendor`: nothing replaces it; the barred family comes from the seat map. `correct-fixer-refusals`: nothing replaces it. `--fixer-transcript` on `submit`, `record-result` and `advance`: nothing replaces it. `rule --fixer-not-dispatched`: record a ruling before the call that sets `apply-fixes`; one accepted while the step is pending rewrites its batch and guidance files, and one recorded after the session folded the step reaches the next round. The refusals `fixer-committed-unlanded`, `fixer-refusals-unreported`, `fixer-transcript-unreadable` and `correction-outside-session-repo`, the fixer's head-diff store record, the fixer engine-rung escalation, and the fixer report keys `escalated` and `refusals` are gone; list a finding the session could not fix under `unfixed` instead of `escalated`.
- **The verify re-run.** At every `run-verify` gate the first `fail` no longer halts: the driver records that run and sets the same gate again at the next attempt, and the second result decides. A pass goes on as a first-time pass does, and any other result halts as before. A re-run that passes at a different head than the first run halts, with decision `verify-rerun-head-moved`; a head unknown on either side is not a difference. A re-run that passes on different working-tree contents halts with decision `verify-rerun-tree-changed`: the contents are the tracked changes against HEAD plus the untracked files that are not ignored, and `run-verify` records their digest as `treeSha` (plus `treeShaAfter` when they changed while the command ran). Only `fail` starts a re-run, once per gate; a `timeout`, a skip or an unknown result halts as before, and so does a first `fail` whose own run straddled a head change. Both runs are recorded on the round as one `rerunChecks` entry, `{"check": "verify", "runs": [<run>, <run>], "decision": <decision>}`, the decision being the driver's own (`went-on`, `head-moved`, `tree-changed` or `failed`) and the one the review record reads, each run carrying `status`, `exitCode`, `output`, `reason`, `head` and `headSource`, and the review record shows them. `run-verify` now records the head it ran at, `headSha`, plus `headShaAfter` when HEAD moved while the command ran. The re-run follows any first failure, because the driver cannot tell from a project's verify command which code a failure sits in; a failure the round's own change caused fails again and halts.
- **The PR-body publish.** `pr_body_stage.py publish` reads and writes the live PR body through GitHub's REST API (`gh api repos/{owner}/{repo}/pulls/<n>`, and a `PATCH` with `-F body=@<staged>` for the edit), so it works where `gh pr view` and `gh pr edit` cannot. A review with no PR-body fix (nothing staged, or the staged text unchanged) never says in its record that it did not copy one.
- **In flight.** The upgrade gate runs first, so a saved session whose step is `dispatch-fixer` is moved only when the driver still continues it: one of the current generation, or of the previous generation finishing under its own cap. A session of an older generation is refused `session-from-earlier-version` as before. The move happens when the session is next loaded: `apply-fixes` is set, and its start head is `_fixStepHead`, the head the old order was emitted at (so commits a fixer already made count), else HEAD. It still finishes under the round cap it recorded. The driver journals `fix-step-migrated`.

### Review: the fixer-only machinery is removed

- **`dispatch-write --landing-dir`.** The flag is gone from `engine_dispatch.py dispatch-write`; argparse refuses it as an unrecognized argument. A run opened with it by an older plugin and still in flight does not continue: the journal stores the child's launch arguments with the extra directory and its write-allow entry, the updated plugin rebuilds them without either, and the next spawn is refused with `ok: false` and the detail `spawn argv does not match resolvedInputs snapshot` before any engine starts. Start that order again as a fresh run.
- **The `sandbox-landing-dir-*` refusals.** `engine-config:sandbox-landing-dir-invalid`, `engine-config:sandbox-landing-dir-denied` and `engine-config:sandbox-landing-dir-mismatch` are never emitted, and they are gone from `engine_adapter.BUILD_ARGV_REFUSAL_TOKENS` and the generated dispatch-entry reference.
- **`record_paths.is_landing_dir`.** The function and its `round_records.is_landing_dir` alias are gone. The landing-slot layout and every other `record_paths` helper stay.
- **The `code-fixer` model-tier role.** The role is gone from the registry, the tier fallback, the configure role lists and the seat-role list. A `## Model tiers` line `code-fixer: <model>`, or the older `fixer: <model>`, is now an unknown role: it is dropped when read, so the role falls back to the default. `model_tier_overrides.py write --set` or `--clear` on either reports `unknown role: code-fixer (dropped)` (or `fixer`). The `fixer` to `code-fixer` alias is gone.
- **Codex model pins under `code-fixer` or `fixer`.** A saved `enginePreferences.codexModels` key `code-fixer` or `fixer` pins no role and is not remapped. `load_engine_prefs` leaves it out of the effective `codexModels` and lists it under `invalidCodexModels` as `unknown role 'code-fixer' rejected` (or `fixer`); the other pins still apply. The `core_md` writer refuses setting one with `pins-invalid:code-fixer`, leaves one alone on an ordinary set, and removes it on a clear. `implementer` is now the only codex write-pin role (`model_registry.codex_write_pin_roles()`).
- **`$FIXER_MODEL` and `tiers.fixer`.** Code review's `$FIXER_MODEL` setup variable and the review-code config's `tiers.fixer` key are gone. Review-code resolves three tiers: `reviewer`, `reviewerDeep` and `synthesis`.
- **`observed_refusals`.** The `observed_refusals` module in `lib`, the subagent-transcript refusal reader, is deleted; an import of it fails.
- **The eval harness's `fixerVendor`.** The harness no longer reads the fixture key `fixerVendor`. Its simulated build session's vendor is fixed at `cursor`, as the default was.
- **Kept.** The round driver's `fixerVendor` config key stays: it names the build session's vendor.

### Review: the second-test seat's own marks are ignored

- **A reviewer's `secondTest`.** A finding a reviewer seat returns never carries `secondTest` past compile: `mechanical_compile` strips it whatever its value. Only the driver's second-test step and its unseatable path mark a finding as having had its one more test.
- **The cannot-certify park.** When the second-test seat's result fails vendor authentication, the park now keeps the round's work in the receipt: each held finding marked `unverified: true`, and each first-pass survivor. Before, the receipt listed neither.

### Review: a stacked layer catches up at handback

- **One lower-layer commit for the whole session.** A review session of a stacked PR (its base is not the default branch) reads the layer against the base commit it pinned at start. A move of the lower layer never stops or restarts the session, and the review driver no longer reads the lower branch.
- **The catch-up.** Once the review loop ends and before the layer hands back, a layer whose lower layer has moved is brought current by a local `--no-ff` merge, verified on the caught-up head, and reviewed as a returning review of what the catch-up changed in its own lines. A catch-up that changed none of them is an empty returning round that carries the earlier review, and any finding still open is re-checked against the caught-up head. See [How a stack stays current](rubric/native-stacks.md#how-a-stack-stays-current).
- **The handback check.** `python3 -B <plugin root>/lib/vet_slot.py handback --pr <n> --repo <owner/name>` refuses `stack-not-caught-up` while the PR's pushed head is behind its lower branch's current head, and `stack-lower-unreadable` when that head cannot be read. Without `--pr`, `handback --body-file <f>` runs no catch-up check.

### Gardening: two revisit checks and a false PR claim count

- **A fifth misses-log class.** The misses log gains a fifth class, the [false PR claim](rubric/glossary.md#false-pr-claim). The act that finds one logs it once per claim, in a review escape's entry shape plus two lines: the marker line ``false PR claim: <the claim> — shown false by <what showed it false>`` and a line naming what would have caught it.
- **The tally counts it apart.** `review_learning.py tally` reads an escape input item with `"marker": "false-pr-claim"` as a false PR claim and returns the count as `falsePrClaims`, never in `escapes`. It is `0` when there are none and `null` wherever `escapes` reads `null`. A `marker` with any other value reads as malformed, so the tally is incomplete.
- **A new `seating` verb.** `review_learning.py seating --row <file>` shows the security and premortem seats' finding outcomes, tokens, and minutes. A number the row does not give, or gives as null, a boolean, a negative, or a non-number, reads `"unmeasured"` and is listed under `unmeasured`, never `0`.
- **Two checks at each pass.** Each gardening pass records, for the false-claim check and the seating check, whether it was met and, when it was, that it went to the owner as a calibration proposal. A met check reopens a decision for the owner to rule on. It changes nothing by itself, and no target or gate on rounds, tokens, or minutes is set.
- **The vet.** The vet now settles findings left open at the round cap, records each cap choice in the receipt, and checks a PR description's claims one by one.
- **Nothing is owed at once.** A tally caller that does not read `falsePrClaims` is unaffected, and a misses log with no false PR claim counts zero.

### Verify-command doctor: check 6 fails safe

- `lib/repo_doctor.py` check 6 reports a missing path only when the verify command certainly runs it from the project root; a path in an `if`/`while`/`for`/`case` construct, a subshell or group, on either side of `&&` or `||`, after a `cd`-like builtin, in a comment, or in a shape the walk does not model now reads "verify command path(s) could not be checked", a note that never marks the profile stale.

### Specs: a new spec follows the doc policy

- **Where a new work item lands.** With no existing `spec.md`, a confirmed doc policy now decides where a work item's definition-docs go: its in-repo location (for example `docs/superheroes/<work-item>/`). The calibration storage mode decides only when no policy is confirmed, as before. So a project whose calibration lives out of the repo but whose confirmed policy names an in-repo location now gets new specs in the repo, and its spec PR carries the spec. `resolve-write`, `path` and `dir` all follow it; a gitignored policy still passes the ignore check.
- **Existing work items stay put.** A work item whose `spec.md` already exists keeps resolving wherever that spec is, in the repo or in the store.
- **Empty folders in the store.** An earlier run could leave an empty `docs/<work-item>/` folder in the project store when the spec then went into the repo by hand. Nothing reads it; it can be ignored or deleted.

### Specs: delivered specs freeze, and later rulings mark them

- **At closure.** On the owner's delivery decision, full or partial, the advisor runs `definition_doc.py mark-delivered --path <spec> --date <acceptance date> --receipt <closure receipt link> --lives-in <path> --root <repo>` (repeat `--lives-in` for each shipped doc or reference that now owns the behavior). This writes the new §3.1 fields `delivered`, `deliveryReceipt` and `livesIn`. The body is not rewritten after that; a partial delivery's deferred items keep the amendment path while they remain open.
- **When a ruling changes delivered behavior.** The advisor runs `definition_doc.py mark-superseded --path <spec> --date <date> --section <section> --ruling <ruling> --root <repo>` (repeat `--section`), which appends one `supersededInPart` entry. Each section is named at the granularity anchors cite and must occur in the spec body as a whole token. It carries no owner stamp and adds no Amendments-log entry.
- **When a `livesIn` path moves.** The PR that moves it edits the spec's `livesIn` line in place and checks it with `definition_doc.py lifecycle-check --path <spec> --root <repo>`. The pointer is metadata, not an amendment.
- **Anchors.** A `spec-section` anchor on a delivered spec resolves only when `definition_doc.py anchor-superseded --path <spec> --section <section>` answers `covered: false`; when it is covered, the issue anchors on the superseding ruling instead.
- **New refusals.** `set_gate` (and `set-gate`) refuses a delivered spec with `delivered-spec-frozen`, every step of a re-approval cycle included. `lifecycle-check` exits 1 with its `errors` listed when a delivered spec lacks its date, receipt or `livesIn`, or an entry is malformed, predates delivery, or names a section the spec body does not contain; `anchor-superseded` exits 1 with `lifecycle-invalid` on a spec whose lifecycle fields do not validate; `mark-delivered` and `mark-superseded` refuse with `lifecycle-invalid`, `already-delivered` or `not-delivered` and write nothing.
- **Existing specs.** A spec delivered before this release stays `approved` with no `delivered` field until its next touch; until then a reader still checks its Amendments log and the collector for later rulings.

### Launcher: a reservation whose append reports failure is read back

- **`appendReadBack`.** When the `reserved` append reports failure, `launch_ledger.reserve` reads the ledger back under its lock and the result carries `appendReadBack` (the key is absent when the append succeeded): `landed` still returns `ledger-append-failed` (a readable line is not proof it is durable, so no builder is spawned) and the launcher settles the landed record with one terminal write; `not-landed` returns `ledger-append-failed` and the launcher cleans up as before, removing its worktree and deleting its own phones; `uncertain` (a torn, corrupt or unreadable read-back, or a record under this id that differs from what was written) returns `ledger-append-failed` and the launcher settles it with one terminal write. A failed `launch_build` carries `appendReadBack` with one of four values: `not-landed` (the read-back proved nothing landed; the launcher cleaned up directly, with no settle), `terminal` (the landed record is now ended), `absent` (a settle found no reservation), or `uncertain` (the settle itself could not read or write the ledger).
- **A kept worktree.** Only when that one settle cannot read or write the ledger is the record's fate unknown. The worktree is then kept and the result carries `keptWorktree` (its path) and a `remedy` that says, in order: first make the ledger read cleanly again (`repair-lane` refuses an unreadable ledger); then, after confirming no builder runs for this launch, end the lane with `launcher.py repair-lane --repo-root <repo root> --launch-id <launch id> --evidence "<what failed and what was checked>" --no-builder "<what was checked to show no builder exists>"`; only once the lane reads terminal (or absent) can the worktree be removed. `orphanedWorktree` still means a removal was tried and failed.
- **The `iphone` key.** On a `ledger-append-failed` result, `recorded` reads `False` (with `deleted`) when the line did not land, `True` when the landed record was ended (the reap owns the phone, nothing is deleted), and `"uncertain"` only when the settle could not read or write the ledger. It no longer reads `"uncertain"` whenever the append reported failure.
- **Pre-spawn refusals.** `_try_reserve_for_refusal` returns `reserved: True` for a `landed` read-back (the refusal path never spawns, so the caller ends the record with the refusal's own reason and stage). For an `uncertain` read-back, or a failure result with no `appendReadBack`, it makes the one terminal write itself and returns `reserved: False` with `appendReadBack` set to the settle's result (`terminal`, `absent` or `uncertain`).

### Review view: a change made only of withheld config is reviewed instead of refused

- **The refusal is retired.** `lib/sanitized_view.py` no longer refuses with `sanitized-view-diff-fully-withheld` when every changed path is withheld as stripped config. Such a change used to get no outside review at all; the view now builds, and the reviewer is told that the whole change is in the configuration-changes file, to read it as data and to cite it by name.
- **`diffPath` and `diffBytes` are `null`.** On a successful view with a `diffBase`, `diffPath` and `diffBytes` are `null` when there is no review patch to show, and `configDiffPath` holds the whole change. A consumer that reads either key as always present must accept `null`. `diffBase`, `diffWithheldCount`, `calibrationShown`, `configDiffPath` and `configDiffBytes` are unchanged.
- **Still refused.** `sanitized-view-diff-empty` now also covers a fully withheld change whose hunks render nothing. A fully withheld change too large for the configuration-changes file still refuses with `sanitized-view-diff-config-too-large`; it is never cut short.
- **A new withheld name.** A file, or a tracked symlink, whose own name is a config-folder name (`.claude`, `.codex`, `.cursor`, `.aider`, `.windsurf`, `.gemini`) is now withheld from reviewers, so a symlink named `.claude` that points at an ordinary folder no longer reaches a reviewer's copy. It is listed with the other withheld paths, and a project that tracks such a name will see it there.

### Spec PRs: a merge sheet without a review record, and a fixed home for breakdown bodies

- **A spec PR's merge sheet.** `lib/pr_sheet.py build` builds a spec PR's sheet with no review record: the input names `spec` (`folder`, `vetRecords`, `ci`) and `--record` is not given; a `--record` given with `spec` is refused. The sheet reads the spec's checks record and every round's vet record, and shows the breakdown as one Accept card, "The breakdown", under What you're accepting. It lists every body the merge will file and every pinned file, each with its path and hash. A code PR's sheet still needs its review record.
- **What refuses the sheet.** A pinned file that no longer hashes to its pin (`breakdown pin <path> hashes to ... now`), a spec that no longer hashes to the newest vet record's `Vet done:` hash (`does not hash to ... the spec changed after its vet`), a pin outside the spec's folder (`breakdown pin <path> is outside the spec's folder`), and a newest vet record that is not a clean breakdown vet with its `Breakdown pins:` lines. Each names what to fix, and nothing is shown as accepted.
- **Breakdown bodies have a fixed home.** In the spec's work-item folder, child and layer bodies go in `children/` (a single-issue spec's one body too), seam bodies in `seams/`, and the epic body at `epic.md`. The sheet refuses a pinned body outside that home (`breakdown pin <path> is a body outside the breakdown's home`) and any `.md` in the home that the vet does not pin (`<file> sits in the breakdown's body home but the newest vet record does not pin it`), single-issue specs included. An unpinned `.md` beside a pinned file in another subfolder still refuses too. `skills/showrunner/reference/spec-vet.md` and `decomposition.md` name the home in the same words.
- **Wording.** A single-issue spec's sheet reads "1 body" and "pins 1 file".

### Advisor: the forward-share dial and the kind labels are retired

- **The dial and N are gone.** Nothing in the plugin computes, stamps, shows or reads the forward-share dial, its per-wave lane count N, or a forward share. The `dial` and `budgetN` configuration items and `project_config.derive_budget` are removed, so `project_config.py get` or `set` on either slug now refuses `unknown-slug`, and the configure screen loses those two rows. A project configuration that still carries a stamped `dial` or `budgetN` loads without an error, and the value is ignored.
- **No share sentence at launch.** The launch go-ahead is the owner's word alone; the advisor writes no machinery-over-total sentence beside it, and the gardening pass and its record no longer read a forward share against a dial or list folded-in items. The record keeps the decisions-asked count, the escape rate and the declines list.
- **The kind labels are gone.** Routing applies no `kind:machinery` or `kind:product` label and records no kind; the routed issue carries three routing-time calls (lane, presentation, size). Configure's set-up no longer creates the labels, and `lib/kind_labels.py` is removed. The front door still tells machinery from product at entry, by the classification test in the issue contract, as the advisor's judgment at that moment.
- **Existing labels stay until removed by hand.** Labels already on issues and repositories are left in place; deleting them is the owner's own cleanup.

### Launcher: an adoption counts only the lanes that could still write the adopted branch

- **What `launch` drops.** For an adoption (a premise with `adoptsBranch`), `launcher.py launch` still starts from the issue's earlier cloud lanes that started a session, minus a lane whose latest outcome is `refusal` and a lane `cloud_recover.py assess` recorded `stopped` on a handover. It now also drops, before it asks for any session listing, a lane that cannot write the branch: a lane whose own premise names the same branch (or adopts the same pull request number) needs no listing when `git ls-remote origin` shows that branch gone (a listing you supply that shows its session live still refuses `adopt-original-session-live`); any other lane is dropped when its latest outcome is `handback`, no `vet not-ready` amendment and no fix-order relay record to its session exists (whatever its compose or delivery time), and the adopted branch's first pull request (asked of GitHub, merged and closed ones included) opened at least 600 seconds after it. A read that fails or is ambiguous keeps the lane in: no `origin`, no `gh`, an origin not on github.com, a full page of pull requests, a pull request from a fork, an unreadable ledger or relay state, a stamp that does not parse. With no lane left, no listing is needed and the launch proceeds.
- **`launchIds` on listing refusals.** `adopt-original-session-unread` with `failedRead` `listing-not-given`, `listing-file`, `listing-json` or `listing-shape` now carries `launchIds`, the sorted lanes still in the check. `listing-incomplete` keeps its `launchIds` (the lanes the listing did not prove).
- **Three remedies.** `adopt-original-session-live` says to send the fix order to the live session, or to get its handover or have a cloud helper session on the builders' account archive it, then relaunch; `adopt-original-session-unread` says to have a cloud helper session run `get_session` for each named lane, post the results on the issue and pass them with `--cloud-sessions-file`, or to get the lane's handover; a `failedRead` of `ledger` or `recover-state` says to restore that file from its last good copy. None names the owner as the one who acts, and a local newest lane on the advisor's account is resumed rather than adopted.
- **`cloud_relay.fix_orders(include_unchecked=)`.** `fix_orders` takes a keyword argument `include_unchecked` (default `False`, so the default result is unchanged). With `True` it also lists every composed fix order whatever its decision, including one that may have been sent but was never checked. With `True`, a pending entry that is not a dict, or whose `fixOrder` is neither absent nor a bool, makes the read return `{"ok": False, "reason": "relay-state-malformed"}`, and the launcher keeps every handed-back lane on a read that is not ok.
- `skills/showrunner/reference/orchestration.md` § Acting on the builders' account gains the cloud helper session (`claude --cloud`) that reads or archives a builders'-account session, and the background helper keeps only messaging or stopping a background session and reading its permission mode. No command or result key is removed.

### Recovery: a cloud account at its usage limit recovers without the owner

- **The limit reading.** `cloud_relay.py limit --repo-root R --config-dir D` prints `cloud_relay.account_limit`'s result: `limited`, `limitType`, `resetsAt` and `recordedAt`, read from the relay's own session record. `limited` is true only while a usage-limit record is the newest word on that account's relay session record and the reset time is still ahead.
- **`check` and the wave watch.** The relay `check` gains the `reason` `account-limited`, and the wave watch gains the attention event `account-limited`. The relay writes the limit only when it next runs, so a status ping through the relay comes first.
- **`cloud_recover.py assess`.** Gains the evidence `account-limited`: a lane that started before the limit was recorded is `stopped` while the limit holds, and the result carries `limitType` and `limitResetsAt`. The advisor records the lane `died` and launches the successor at once; no owner step.
- **`successor`.** Passes over a pushed branch whose head another of the issue's pushed branches already contains, and names it in `passedOver`. A branch holding work found nowhere else still refuses `pushed-branch-ambiguous`.
- **`cloud_recover.py helper-read`.** `helper-read --repo O/N --issue N --session-id S [--session-id S …]` prints the cloud helper's prompt. The helper posts only the five fields `cloud_recover.HELPER_READ_FIELDS` names for each session, never usage or cost data: the issue is public.
- **The launcher.** The original-session check reads the limit: while the builders' account is at its usage limit, a lane that started before the limit needs no session read until the reset time, and a listing that shows it live still refuses. The deleted-branch exemption is removed: a bound lane whose branch is gone from the remote now needs the session read, because deleting a branch does not stop its builder. An adoption's cloud launch is checked against `adoptsHead` (a refusal's detail key `checkedAgainst` names what the checkout was checked against), so no pointer branch at the premise's `baseCommit` is needed.
- **`cloud_builder.py superseded`.** `superseded --repo O/N --issue N --launch-id L` tells a cloud builder that woke after the reset whether a newer launch took its issue over (a supersession notice that names its own launch id `L`, `launch-<hash>` from its session name `issue-<n>-<hash>`, as a whole token, whatever its time; intake comments never order launches); its result carries `superseded`, `newerLaunch` and the `comment` to post. The comment is headed `Builder stand-down (cloud build).`, is not a terminal comment, and the builder pushes nothing after it. `cloud_builder.py superseded-notice --launch-id L` prints the `Builder superseded (cloud build).` comment the advisor posts on the issue before it launches any successor, so a successor on the owner's machine also stops an earlier builder that wakes.

### Claude write channel: leading NAME=value assignments run

- **What now runs.** A command whose leading `NAME=value` assignments precede one of the allowed families (`python`, `python3`, `pytest`, `scripts/pinned-python`, `echo`, `npm`, `npx`, `node`, `pnpm`, `yarn`, `ps`), for example `DB_URL=… SKIP_SETUP=true npx --no-install vitest run …`, now runs in a sandboxed Claude implementer, still inside the sandbox. Before, it was refused with "This command requires approval" and the implementer handed back untested work. Each family gains two rules in `permissions.allow`, `Bash(*=* <family> *)` and `Bash(*=* <family>)`, in `CLAUDE_WRITE_BASH_FAMILIES` / `CLAUDE_WRITE_BASH_ALLOW` in `lib/engine_adapter.py`. Every project's claude write sandbox settings gain these rules; nothing else in the default settings changes.
- **Still refused.** A leading assignment before any other command (`FOO=1 touch f`, `FOO=1 rm -rf x`) is still denied.
- **A wider match.** Because the rule's leading `*` matches any characters, a command line that carries an `=` anywhere before an allowed family's name followed by a space or the line's end (for example `touch x=1 npx f`) also matches a rule. It still runs inside the sandbox, and only a command that managed policy excludes from the sandbox runs unprompted outside it.
- **In-flight runs.** A claude write run opened by an older plugin refuses its continuation, because the spawn argv check (`_canonical_spawn_argv` / `_spawn_argv_coherence` in `lib/engine_dispatch.py`) rebuilds the settings from the current allow rules and the run's stored settings lack the new ones. Open a fresh dispatch.

## 0.46.2

### Before you upgrade

Check these in a consuming project when it adopts 0.46.2. Each step names the note it comes from.

- **After switching.** **A project that commits the plugin pin hook runs `cloud_plugin_pin.py write --cwd .` again, then commits and pushes the rewritten `.claude/hooks/superheroes-plugin-pin.sh`.** Until then `cloud_plugin_pin.py status`, the cloud check and readiness read the hook as broken (`script-differs`). A project without the hook owes nothing. See [Cloud setup: a hardened plugin pin hook](#cloud-setup-a-hardened-plugin-pin-hook).
- **After switching.** **Nothing is owed for this release itself. From now on, an adoption that leaves a project's cloud environment on an older plugin version ends with its owed lines per environment: the pin commit whenever the project has the plugin pin hook (its state `valid` or `broken`; a hook a release left broken is rewritten by that write), and the setup-text paste (the owner's, naming the environment and its account) when the project has no valid hook or a release changed what a cloud session loads at start. When both are owed, the pin commit comes first, then the paste. The cloud check waits until they land.** See [Adopt-version: the cloud environments' setup text is an owed step](#adopt-version-the-cloud-environments-setup-text-is-an-owed-step).
- **After switching.** **An advisor relaying to a cloud builder passes `compose --session` the lane's session name (`cloudSessionName`, `issue-<n>-<hash>`), never its session id (the value that opens with `session` and an underscore); an id is now refused at compose with `session-id-not-name`.** See [Relay: compose refuses a session id where it needs the session name](#relay-compose-refuses-a-session-id-where-it-needs-the-session-name).
- **After switching.** **Nothing is owed by a consuming project, except: a project a check already switched off stays off until the owner says "turn cloud builds on" once.** A failed or unread cloud check no longer switches cloud builds off; it pauses cloud launches on that account until a check passes. See [Cloud setup check: a failed check pauses the account instead of switching cloud builds off](#cloud-setup-check-a-failed-check-pauses-the-account-instead-of-switching-cloud-builds-off).
- **After switching.** **Nothing is owed.** Advisors follow four practice lines that had lived only in one advisor's memory: a degraded builder-note read is read by hand at once, a layer is never brought current while its review is open, a pattern-check DoD says "best effort", and the post-adoption cloud check is the advisor's own step. See [Showrunner: four practice lines from the field](#showrunner-four-practice-lines-from-the-field).
- **After switching.** **Nothing is owed, except that a consumer that checks a refusals entry itself must accept a `route` on a `sandbox` entry.** A native implementer that records the route a cloud sandbox's refusal named no longer forfeits its run. See [Refusals: a sandbox-named route](#refusals-a-sandbox-named-route).
- **After switching.** **Nothing is owed, except that a consumer that reads a seat map's degradations with a closed set of constraints must accept `liveness-timeout`.** A review on a busy day no longer starts with an empty panel because a vendor's liveness probe ran past its timeout. See [Seat map: a timed-out liveness probe seats the vendor and says so](#seat-map-a-timed-out-liveness-probe-seats-the-vendor-and-says-so).
- **After switching.** **A project with the dependency hook (item 19) on runs the cloud check again; if the committed hook is not the one configure writes, the check now fails on the `hook` part with the gap and its fix step (set item 17, 18 or 19 again, then commit and push the hook files).** A project with the hook off, or a matching hook, passes as before. See [Cloud check: the dependency hook on the launch branch](#cloud-check-the-dependency-hook-on-the-launch-branch).

### Cloud setup: a hardened plugin pin hook

- The script `lib/cloud_plugin_pin.py` writes (`script_text()`) changes in four ways. Its log, pin file and settings entry are unchanged.
- **The plugin link is never absent.** The new link replaces the old one only by a rename onto it: `mv -T` (GNU and GNU-compatible `mv`, uutils included), else `mv -h` (BSD `mv`), tried by what the `mv` accepts rather than by its name. Before, a system without GNU `mv` removed the link and then made it again, so an interruption left no plugin link. A `mv` with neither flag now keeps the old link and says the link could not be replaced.
- **Two sessions installing at once no longer delete each other's tree.** Each fetch goes into a new directory of its own (`<source dir>-<commit>.<random>`), and the script deletes only a directory it made itself and never linked. Before, every session fetched into the one `<source dir>-<commit>` directory and removed it before publishing its own copy. A tree is no longer reused from an earlier run: when the link is not at the pin, the script fetches again.
- **The fast path checks the version too.** A session whose plugin is at the pinned commit but whose `version.txt` differs from the pin now fetches again. Before, matching the commit was enough.
- **The checkout is bounded like the fetch** (`timeout 120` each, where `timeout` exists), and the script's comments say what it does: command output goes to the log, the session sees one-line notices, and a hook that cannot start or that the hook timeout cancels is reported by the session.

### Adopt-version: the cloud environments' setup text is an owed step

- An advisor that adopts a release in place (`/superheroes:adopt-version`) now sees, in step 4 and in the step 8 brief, owed items for each cloud environment whose setup record (`lib/cloud_setup.py read`) names a plugin version other than the new one: `owed: pin commit for cloud environment <environment> (account <account>) (<to>)`, `owed: paste new setup text into cloud environment <environment> (account <account>) (<to>)`, or both. Before, the adoption finished with the environments still on the old version, and the next check of the setup failed on `version` and switched cloud builds off.
- The two add up, following the after-release rule in `skills/configure/reference/set-up.md`. The pin commit (`lib/cloud_plugin_pin.py write` from the new root, then commit and push) is owed whenever the project has the plugin pin hook, its state `valid` or `broken` (`lib/cloud_plugin_pin.py status`); a hook a release left `broken` (`script-differs`) is rewritten by that same write, before the paste. The paste is owed when the hook is not valid, when a release in range changed a part a cloud session loads at start or the setup text's own steps, or when the setup record's version is older than the version the seat adopted from or newer than the one it adopts. When both are owed, the pin commit comes first, then the paste, then the cloud check.
- The cloud check (`lib/cloud_check.py` `start` and `judge`) is still the advisor's own item, but it runs only after the owed paste or pin commit has landed, never during adoption: it fails on the version mismatch the owed step repairs.
- `adopt_version.py plan` results gain `cloudStart`, one entry per installed release in range against the installed release before it: `version`, `since`, `startLoaded` (the changed paths among each skill's frontmatter, each agent file, the plugin hooks file and the hook modules it loads, the parts the setup text's stamp counts; null when a part cannot be read) and `setupSteps` (whether the setup stamp of the project named by the new optional `--project` argument differs between the two releases: each release's own `cloud_setup.calibration_stamp(cloud_setup_text.stamped_files(project, None))`, computed read-only in a separate process with that release's lib first on its path; null when either cannot be computed or no project is named). `cloudStartChanged` is true when any entry has a changed part, a changed step or a null. Both are empty and false when the seat is up to date. No other key changes.

### Relay: compose refuses a session id where it needs the session name

- `cloud_relay.py compose --session <value>` refuses a session id, a value that starts with exactly `session` followed by an underscore (case-sensitive), with the new token `session-id-not-name` (exit 1). The result carries `session` (the value given) and `message`, which says the relay addresses a cloud session by its name, `issue-<n>-<hash>`, and to read the name from the lane's `cloudSessionName` in the launch ledger. Nothing is written to the relay's state file.
- Before, such a value composed, and the relay's send to it failed late as `relay-send-failed` ("no agent reachable"), which read as a dead relay.
- Every other value accepted before still composes: an `issue-<n>-<hash>` name, and any other non-empty single-line value. `session-name-invalid` is unchanged.

### Showrunner: four practice lines from the field

- **A degraded builder-note read.** `skills/showrunner/reference/wave-watch.md`: on `builder-note-unavailable` the advisor reads the comments of the issues the event names (`unreadIssues`, or every watched cloud lane's issue when it names none) by hand at once, and answers any builder note inside the builder's 15-minute reply window, because a note may be waiting unseen.
- **No bring-current while a review is open.** `rubric/native-stacks.md` widens "a layer is not rebased while its review loop is open" to "not brought current, by merge or rebase", and `skills/showrunner/reference/merge-train.md`'s bring-current step says the same: a merge mid-review breaks the review session with `view-head-anchor-mismatch`.
- **"Best effort" for pattern checks.** `skills/showrunner/reference/issue-contract.md` § The DoD bar: a DoD bullet that asks a pattern check to refuse open-ended input says "best effort" and names the scan at filing, so a review does not chase completeness to its round ceiling.
- **The cloud check is the advisor's.** `skills/adopt-version/SKILL.md` step 4: re-running the cloud check (`lib/cloud_check.py` `start` and `judge`) after an adoption is the advisor's own item, never owner input; only pasting new setup text needs the owner.
- No command, result key or file shape changes.

### Refusals: a sandbox-named route

- A refusals entry's non-null `route` is now valid with `refusedBy: sandbox` as well as `refusedBy: hook` (`lib/command_refusals.py`, `ROUTE_REFUSED_BY`). The cloud sandbox's own refusal message names a step ("split into plain commands"); an implementer that recorded it as that entry's `route` lost its whole run (`native-result-invalid` on the native implementer, `native-result-refusals-invalid` on native write admission), and the work order had to be collected by hand.
- A non-null `route` on a `permission` entry is still refused, now with `refusals[i].route needs refusedBy hook or sandbox` (was `refusals[i].route needs refusedBy hook`): an auto-mode classifier denial stays a stop. Every other refusals check is unchanged.
- The entry shape every implementer and fixer order carries (`ENTRY_SHAPE`, and its copy in `agents/implementer.md`) now says `route` is the route a hook's or the sandbox's own refusal message named. The stop rule's one exception is unchanged.

### Seat map: a timed-out liveness probe seats the vendor and says so

- The composition liveness probe behind the seat map's live-vendor set (`lib/preflight_probe.py`) still runs each cell's no-op with a 120-second timeout, now named `PROBE_TIMEOUT_SECONDS`. A cell whose probe runs past it is no longer read as dead: it counts live, carries `timedOut: true` in its `cells` entry, and its detail reads `probe timed out after 120s; not proven live`. A loaded vendor serving long dispatches therefore still fills its seats instead of leaving the panel empty until someone composes it by hand with `--live-vendors`.
- Every such cell, panel or non-panel (`nonPanelLiveCells`), adds one seat-map degradation with the new constraint `liveness-timeout` (home: `liveness_cache.LIVENESS_TIMEOUT_CONSTRAINT`), naming the vendor, model and effort and saying the seat rests on a timed-out probe, not proven live. If the vendor really is down, the seat's own dispatch fails and the review's retry ladder handles it as for any seat.
- A liveness receipt holding a timed-out cell is never cached, so the next compose probes again rather than replaying the guess for the receipt's TTL.
- A probe that fails outright (a non-zero exit, or the CLI failing to start) still reads not live, with its `liveness-cell` note, exactly as before. `probe_command` results gain an optional `timedOut: true` key on a timeout; the `run` preflight's go/no-go is unchanged and still fails a timed-out probe.

### Cloud check: the dependency hook on the launch branch

- `cloud_check.judge` now runs `cloud_setup_text.branch_hook_gap` on this machine's `HEAD`, the commit a launch starts from. When it finds a gap, the check fails on a new part, `hook`, placed after `pin` and before `calibration`. The failure names the gap token, a plain sentence about it and the fix step.
- A project with the dependency hook (item 19) off, or one whose committed hook is the one configure writes, passes as before. A checked part that reads no gap leaves `results.dependencyHookMatches` true.
- `cloud_check.judge` results gain `results.dependencyHookMatches` (None when the report was unread) and a top-level `dependencyHookGap` (the gap token, or None).
- A commit or repository that cannot be read gives `commit-unreadable`. Hook settings that cannot be read give a new token, `settings-unreadable`. Any other unexpected failure in the test reads as `commit-unreadable`, so the check fails closed.
- The failed-check marker carries the `hook` part, and it forces only readiness's `dependencyHook` condition to false. A marker written by an earlier plugin's reader forces `setup` instead, which is the fail-closed direction.
- `cloud_ready.readiness` gains the result key `dependencyHookGap`, the gap token its hook test found, or None.
- The place call (`launch_place.route`) gains `hookGap`, the gap token for a `dependency-hook` placement and None for every other reason.
- The launch report's words and fix step for `dependency-hook` name the gap when the call carries one. A call without one, such as a record from an earlier launch's ledger, keeps the generic words. Lanes whose gaps differ each print their own fix step; lanes that share a gap print it once.
- A failed `hook` part ends the fix step with "check again", so the owner re-runs the check once the hook files are committed and pushed.
- The words for each gap have one home, `cloud_dependency_hook.GAP_TEXT`, which the check's message and the launch report both read.

### Cloud setup check: a failed check pauses the account instead of switching cloud builds off

- **For an owner.** A failed or unread cloud check no longer switches cloud builds off. The cloud-builds setting (item 15) is the owner's intent and only the owner's switch writes it. The failed check leaves its failed-check marker, and that marker pauses cloud launches on that Claude account only, until a check passes; other accounts are unaffected. The check's message and the launch report say cloud builds are paused for the account and resume by themselves once a check passes, and the "Still on your machine" line names what the check failed on in the same words. A passing check clears the marker and builds go back to the cloud from the next launch, with no word from the owner.
- **For an advisor.** `cloud_check.judge` no longer takes `set_fn`, and its result's `settingSwitchedOff` is always `False` (the key stays). The `setting` failed part is no longer produced; a marker an earlier plugin wrote with it is still read, and its part is named as an older check step. `cloud_check._switch_off`, `_SWITCHED_OFF` and `_UNREAD_STILL_ON` are gone.
- `cloud_setup.switch_message` loses the kind `check-failed` and gains `on-paused`. `cloud_setup.REASON_CHECK_FAILED`, `SWITCH_OFF_FIX` and `STILL_ON_REPAIR` are removed. The paused wording has one home in `cloud_setup`: `PAUSED_PARTS`, `PAUSED_RESUME`, `paused_failure`, `paused_parts`, `PAUSED_LINE_ON` and `PAUSED_LINE_WORD`; the check, the settings write, the place call and the launch report all read it from there.
- Switching cloud builds on while the account's last check failed now succeeds. `project_config.set_item` returns the `on-paused` message, which names what the check failed on (or says only that it failed, for a damaged marker). A missing setup record still refuses with `cloud-setup-missing`.
- `launch_place.route` reads the failed-check marker for an account with no setup record when the build was pointed at the cloud, so an account whose first check failed carries `failedCheck` and reads "This account's last setup check failed on ...", not "no cloud setup". `cloud_ready.readiness` is unchanged.
- The launch report ends with one paused line when a build the cloud was meant for fell back because of a failed check. The "Still on your machine" line for such a build clears once a passing check has cleared the marker, on the same day too.
- The marker write retries when the store lock is held: five tries, 0.2 seconds apart. A marker that still cannot be saved is reported as "not paused": `markerWritten` is false and the message says cloud launches on this account are not paused, and to say "turn cloud builds off" until the check passes.
- A project a check already switched off stays off until the owner says "turn cloud builds on" once.

## 0.46.1

### Before you upgrade

Check these in a consuming project when it adopts 0.46.1. Each step names the note it comes from.

- **After switching.** **An advisor launching an adoption (a premise with `adoptsBranch`) on an issue with an earlier cloud lane that started a session passes the builders' account's session listing with `--cloud-sessions-file`; without it the launch refuses `adopt-original-session-unread`, unless every such lane ended as a refusal or was recorded stopped on a handover. Nothing else is owed.** See [Launcher: an adoption onto a live original cloud builder is refused](#launcher-an-adoption-onto-a-live-original-cloud-builder-is-refused).
- **After switching.** **An advisor building a PR or stack sheet for an open PR whose body lists a `[costly]` or unlabelled deviation with no line under What we're accepting gets a refusal naming each one; the PR's builder labels it or carries its text into What we're accepting, then the sheet builds.** A harmless build deviation stays in the PR body's build record and no longer gets its own merge-sheet card; a costly one keeps its card until its fix lands, and doubt sorts costly. See [Build deviations: only costly ones are accepted on the merge sheet](#build-deviations-only-costly-ones-are-accepted-on-the-merge-sheet).
- **After switching.** **Advisors stop hand-building review records to get a merge sheet for a PR that had no review run.** Such a PR, typically an advisor-vetted dependency bump, gets no merge sheet: the advisor posts its vet receipt and owner half on the PR, and the owner merges it with their own click. See [Showrunner: a PR with no review run gets no merge sheet](#showrunner-a-pr-with-no-review-run-gets-no-merge-sheet). **Superseded in the next release:** every PR now gets a review before its vet; see [Showrunner: every PR gets a review before its vet](#showrunner-every-pr-gets-a-review-before-its-vet).
- **After switching.** **An advisor answering a cloud builder on another account prints the whole composed `relayMessage` and sends exactly that text; nothing else is owed.** A changed answer is composed again, and `cloud_relay.py check`'s `say` sentence for `relay-text-mismatch` no longer says the relay changed the text. See [Relay: the advisor sends exactly the text it was shown](#relay-the-advisor-sends-exactly-the-text-it-was-shown).
- **After switching.** **Nothing is owed, except that a consumer that reads a review record's `status` with a closed set of values must accept `awaits-owner` and treat it as `not-reviewed`.** See [Review record: `awaits-owner` when only owner calls are left](#review-record-awaits-owner-when-only-owner-calls-are-left).
- **After switching.** **Nothing is owed.** A cloud build's implementers and review seats are now told that credential-like text is redacted in a cloud session, and a review record flags a recorded field that arrived redacted. See [Cloud builds: credential-like text is redacted, and the review record says so](#cloud-builds-credential-like-text-is-redacted-and-the-review-record-says-so).
- **After switching.** **Nothing is owed.** Every implementer order now tells the implementer to create and edit files only with the host's Write and Edit tools, so fewer orders stop on a refused shell write. See [Implementer orders: the file-write rule rides every order](#implementer-orders-the-file-write-rule-rides-every-order).
- **After switching.** **Nothing is owed.** An orchestrator that knows no fixer was dispatched for a pending fixer order can pass `rule --fixer-not-dispatched`, and a ruling then re-renders that order at the next attempt; without the flag a ruling leaves an emitted order alone, as before. See [Review rulings: a late ruling re-renders a fixer order nobody has picked up](#review-rulings-a-late-ruling-re-renders-a-fixer-order-nobody-has-picked-up).
- **After switching.** **Nothing is owed.** An orchestrator that closes a review session before its loop ends can write the session's record with `review_record_session.py write ... --abandoned "<why>"`; a write without the flag is unchanged. See [Review record: an abandoned session writes its own record](#review-record-an-abandoned-session-writes-its-own-record).
- **After switching.** **Nothing is owed.** A native implementer's isolated worktree now gets a link to the build worktree's installed dependency folders (`node_modules`), so `npx --no-install <bin>` and `npm run <script>` work there; `enroll` reports it under a new `dependencies` key and `close` removes the link before collecting. See [Native implementer: enroll links the installed dependencies](#native-implementer-enroll-links-the-installed-dependencies).
- **After switching.** **Nothing is owed.** `open` prints one more field in its `agent` object, `launchPrompt`, and the native implementer and the native fixer are dispatched with it. See [Native dispatch: open prints a launch prompt](#native-dispatch-open-prints-a-launch-prompt).
- **After switching.** **Nothing is owed.** In a cloud session on Linux whose calibration turns on `localSockets`, the review's host-seat fixer runs as a native fixer subagent in the build worktree. See [Review fixer: the cloud localSockets route](#review-fixer-the-cloud-localsockets-route).
- **After switching.** **Nothing is owed.** A review's staleness check no longer reports a verify command that opens with a shell keyword (`if [ -x … ]; then …`) as "no longer resolves: if"; it checks the first word that names a program, and reports a command it cannot read as not checked rather than stale. See [Review: the verify-command check skips shell keywords](#review-the-verify-command-check-skips-shell-keywords).
- **After switching.** **Nothing is owed.** The wave watch now watches a terminal cloud lane again once the advisor sends it a fix order (`vet not-ready`, or a relayed fix order composed with `--fix-order`), until the lane's next ending; and a partial comments read names the issues it could not read. See [Wave watch: a cloud lane sent a fix order is watched again](#wave-watch-a-cloud-lane-sent-a-fix-order-is-watched-again).
- **After switching.** **Nothing is owed.** A cloud lane's repeat handback or park after a fix order is recorded in the launch ledger even when it reads exactly like the lane's earlier one, so the ledger alone closes the watch the fix order re-opened. See [Launch ledger: a repeat outcome after a fix order is recorded](#launch-ledger-a-repeat-outcome-after-a-fix-order-is-recorded).
- **After switching.** **Nothing is owed.** A builder's scoped single-reviewer pass after a handback now ends with a review record written on the head it reviewed. See [Workhorse: a scoped pass after a handback writes a review record](#workhorse-a-scoped-pass-after-a-handback-writes-a-review-record).
- **After switching.** **Nothing is owed.** The plugin now approves, without a permission prompt, its own review-loop and build helper scripts when called as one plain `python3 [-B] <plugin root>/lib/<name>.py …` command; every other form still goes to the normal permission path. See [Hooks: the plugin approves its own review-loop scripts](#hooks-the-plugin-approves-its-own-review-loop-scripts).
- **After switching.** **Nothing is owed.** The review-code and workhorse skills now write their calls to those nine scripts as one plain line with the real plugin root and session folder, so a loop that follows the skill text gets the hook's approval; the session's first `next` (it carries `--verify-command`) and the `run-verify` and `rule` verbs still meet the normal permission check. See [Skills: helper calls are written in the form the hook approves](#skills-helper-calls-are-written-in-the-form-the-hook-approves).
- **After switching.** **Nothing is owed, except that a project whose test files must carry a directive comment in a longer form keeps that rule written where the test lens reads it: CLAUDE.md, the calibration, or a check in the repository.** See [Review: a break-it test is written in the project's own directive form](#review-a-break-it-test-is-written-in-the-projects-own-directive-form).
- **Before switching.** **Fold or finish the `run-verify` an orchestrator mid-review has in flight.** The driver now runs the verify gate (`round_driver.py run-verify`) and a hand-written `run-verify` landing is refused at `advance` as `verify-landing-not-driver-written`; a `ci-exact-head` claim and the hand-`submit` path are unchanged. See [Verify: the driver runs the gate and lands its own result](#verify-the-driver-runs-the-gate-and-lands-its-own-result).
- **After switching.** **Nothing is owed.** The worktree guard now checks the program inside `bash -c`, `sh -c`, `zsh -c` and `eval` as commands, one level in, and refuses one it cannot read. See [Worktree guard: a quoted shell program is read as commands](#worktree-guard-a-quoted-shell-program-is-read-as-commands).

### Review: a break-it test is written in the project's own directive form

- A break-it test the test lens supplied in JavaScript or TypeScript with a bare directive comment (a marker the project requires to carry more, such as a reason) was extended to the project's required form when the fixer committed it. The committed file then differed from the one the loop ran, the kept check read `changed`, and the review ended `cannot-certify`.
- `break_it.CONTENT_RULES` now states the rule once: the fixer commits the content byte for byte, the review keeps the test only when it is unchanged, so every marker or directive comment the project's own rules require on a test file (in CLAUDE.md, the calibration, or a check the project runs over its tests) is written in its full required form. The test role's panel order renders it after the run rules, and the paragraph added to `agents/test-role.md` § Break-it tests says the same.
- The keep check is unchanged: kept still means byte-unchanged, or for Python, JavaScript and TypeScript the body match. No command, result key or file shape changes.

### Workhorse: a scoped pass after a handback writes a review record

- Workhorse §12 (`skills/workhorse/SKILL.md`) sends a fix inside an already-reviewed surface to a scoped single-reviewer pass. That pass now ends with `review_record.py write` on the head it reviewed, and the new record relists every finding the earlier record listed, with its outcome, plus the scoped pass's own. §12's table says so in the scoped-pass row.
- Before this, the vet row "the checks ran on the final commit", which reads only the latest record, held every fix round that followed §12 to the letter on a missing record.
- No command, result key or file shape changes.

### Launcher: an adoption onto a live original cloud builder is refused

- A fix leg launched onto a PR whose cloud builder had handed back could meet that builder again: the original session can wake on PR activity after its handback is recorded, and then two builders push to one branch.
- `launcher.py launch` now refuses an adoption (a premise with `adoptsBranch`, local or cloud) when an earlier cloud lane in the launch ledger for the same issue started a session that the listing shows live. It refuses `adopt-original-session-live` with `originalSessions` (each with `launchId`, `cloudSessionName`, `cloudSessionId`, `sessionStatus`, `statusBucket`), or `adopt-original-session-unread` when the listing or a read it needs cannot be used, with `failedRead` naming it (`ledger`, `recover-state`, `listing-not-given`, `listing-file`, `listing-json`, `listing-shape`, or `listing-incomplete`, which also carries `launchIds`). Both land before any worktree, cloud command or child exists, are recorded as a refused lane at stage `original-session`, and carry a `remedy`.
- `launch` gains `--cloud-sessions-file <path>`: the builders' account's session listing, recorded at launch time. It accepts a `list_sessions` result (`{"data": [...], "has_more": ...}`), a `get_session` result (one session object, optionally wrapped as `{"ccr": {...}}`), or a JSON array of such results. A row is not live when its session status contains `ARCHIVED`, its `archived` is true, or its `status_bucket` contains `FAILED`; every other listed row is live, unknown states included. A session missing from the listing counts as gone only when the file is exactly one `list_sessions` page with `has_more: false`, read with no cursor, whose rows run newest-created first and which holds a row of the lane's own cloud environment (`environment_id`) created at least 600 seconds after the lane started, to allow for clock skew. A lane whose session id was never confirmed is never proven gone by absence.
- A lane whose latest outcome is `refusal` (its builder refused at intake and built nothing) is skipped, so `cloud_recover.py relaunch-refusal` keeps working, and so is a lane `cloud_recover.py assess` recorded `stopped` on a handover. A plain handback is not a handover. With no earlier cloud lane for the issue, or every one skipped, no listing is needed and the launch proceeds as before.
- A NOT-READY on a PR whose original cloud builder is still listed live goes to that session by message as the fix order (relayed when the builders' account is another), and a new fix leg is launched only when that session is archived, gone from a complete listing, failed, or recorded stopped on a handover. See `skills/showrunner/reference/orchestration.md` § Adoption mechanics.

### Build deviations: only costly ones are accepted on the merge sheet

A deviation is costly when a promised check did not run, or work bypassed its owner engine, whatever caused it; otherwise it is harmless. The grounding seat not running sorts harmless by name, and the prompt-file pointer, the cloud fixer route, an unreadable host model, a classifier stop and cloud platform limits sort harmless only when the costly test does not apply. Cloud platform limits are the cloud session's own channel limits (no session messages, no comment deletion, no GraphQL reads), never a build check that could not run there. Doubt sorts costly. Every deviation, either class, keeps a bullet under `### Disclosed degradations` in the build record, opening with `[costly]` or `[harmless]`; a bullet with no label reads costly. Only a costly one gets a consequence line under `## What we're accepting`. The merge sheet's `lib/pr_sheet.py` reads acceptances only from that section, and stops at the first `<!-- superheroes:build-record -->` marker line at column 0 after that heading, so a harmless deviation listed only in the build record needs no accounting entry and no card. The omission floor's third row, in CONVENTIONS `§10.7` and its three copy-holders, now reads "every **costly disclosed degradation**". The sheet build also reads the body's degradations list (under `<!-- superheroes:degradations -->`) and refuses, naming the bullet, a `[costly]` or unlabelled deviation whose text after its label appears in no What we're accepting line; a `[harmless]` one never needs a line, and a body with no degradations section is not checked. A body written before the labels reads every deviation as costly.

### Showrunner: a PR with no review run gets no merge sheet

- Duty 6 of the showrunner charter (`skills/showrunner/SKILL.md`, the merge policy's one home) gains one rule: a PR that had no review run, typically a dependency bump the advisor vets directly in place of a review-crew run where the project allows that, gets no merge sheet, and the advisor never hand-builds a review record to make one. The advisor posts its vet receipt and owner half on the PR and tells the owner the PR is theirs to merge with their own click; it executes no merge for such a PR on a chat word. `skills/showrunner/reference/owner-decisions.md` § Delivery mechanics (batch 3) and `theme/review-template.md` (beside `pr_sheet.py build`'s `--record` requirement) point to it.
- Review discipline is unchanged: whether a project's dependency PRs may skip review-crew stays that project's owner's call, and a review record the driver mandate owes for a disclosed skip is still written.
- No command, result key or file shape changes.
- **Superseded in the next release.** The rule above is retired: see [Showrunner: every PR gets a review before its vet](#showrunner-every-pr-gets-a-review-before-its-vet).

### Relay: the advisor sends exactly the text it was shown

- `skills/showrunner/reference/wave-watch.md` § "Another account", steps 2 and 3: the answer text never carries a shell-evaluated value the advisor has not seen expanded (a `$(date -u …)` time inside a heredoc is run first and written in as text); the advisor prints the whole composed `relayMessage`, never a truncated view such as `head` or the message id alone, and sends exactly that text; a change after compose means writing a new answer file and composing a new message, never editing the composed one. Step 4 adds that `check` sees only the relay's send against the stored text, so a mismatch does not say which step changed it.
- `cloud_relay.py check`'s `say` for `relay-text-mismatch` names only what it compares: "The relay's send of message `<id>` differs from the stored text (first difference at character `<n>`); this check sees only that send, so it cannot tell which step changed the text; it was not delivered." With `headerDropped: true` it reads "The relay's send of message `<id>` is the stored text with its header line dropped; it was not delivered." Verdicts, result keys and `firstDifference` are unchanged.

### Review record: `awaits-owner` when only owner calls are left

- A review record whose only open lines are findings left for the owner now reads `awaits-owner` instead of `not-reviewed`, and its summary's first line reads "reviewed; N findings wait for your decision" with their ids (a count only, in a compacted summary). For the owner: the review itself is complete, and what is left is their decision on those findings.
- It needs nothing else open: every line of the record's `whatIsMissing` is a finding left for the owner, so the same record without those findings would read `reviewed`. Any other open line (a missing review, CI not green on the final commit, an undecided finding, an unread raw output, no planned reviewer covering the final commit) keeps `not-reviewed`. A withheld path or raw output, or reviewers that covered an earlier commit beside one that covered the final commit, change nothing here, because they do not keep a record from `reviewed` either.
- It never clears a gate. The merge sheet builder, the vet's review-record checks and every other reader treat it exactly as `not-reviewed` until the owner rules; once the findings are ruled (`ownerRulings`) the record reads `reviewed`. `lib/review_record.py` gains `REVIEWED`, `NOT_REVIEWED`, `AWAITS_OWNER`, `STATUSES` and `cleared(status)`, true only for `reviewed`.
- No key, flag, or refusal reason changes.

### Cloud builds: credential-like text is redacted, and the review record says so

- A cloud session replaces credential-like text (API keys, tokens, private keys) before a file is written or a comment posted, so a test fixture holding a whole key failed before it tested anything. The instruction to build such a value at runtime from pieces, and to describe such text in a finding rather than quote it, now lives in the dispatch preamble every engine review dispatch is fed (`CREDENTIAL_TEXT_RULE` in `lib/engine_dispatch.py`), `rubric/review-base.md`, `agents/test-role.md`, `agents/implementer.md` and `skills/workhorse/reference/cloud.md`. It is a request in the prompt text, best effort; nothing enforces it.
- The review record carries `transitDamage.redactedFields` (the path of each recorded field whose text holds `[REDACTED`) and a `Transit damage:` summary line. An earlier record carrying only redacted fields is listed under `earlierRecordsNotChecked` with the reason `redacted text`. A record with no redacted field is unchanged.

### Implementer orders: the file-write rule rides every order

- The review fixer's file-write rule has one home now, `command_refusals.FILE_WRITE_RULE` in `lib/command_refusals.py`. It tells the seat to write files only through the host's own Write and Edit tools, never a shell command that writes a file.
- `dispatch-write` appends it to every staged write prompt, after the refused-command rule (`command_refusals.ORDER_TEXT`) and before the result contract, on every engine.
- The native implementer preamble (`lib/native_engine.py`) carries it as its rule 4; the refused-command rule, the result and the deadline rules move to 5, 6 and 7.
- The fixer order template (`rubric/orders/dispatch-fixer.md`) fills the same sentence from the constant through the `{{FILE_WRITE_RULE}}` placeholder; its rendered text is unchanged apart from line wrapping.
- No key, flag, or refusal reason changes.

### Review rulings: a late ruling re-renders a fixer order nobody has picked up

- `round_driver.py rule` takes a new flag, `--fixer-not-dispatched`. Without it, a ruling on a pending `dispatch-fixer` attempt whose orders are already emitted leaves the order alone: the attempt is never stopped and its batch never reshaped.
- With the flag, and when the driver sees no pickup evidence (no store, landing or bare-payload file for a fixer slot at the attempt, and no commits past the order's emission head), `rule` re-slices the batch through the same ruling filter and re-emits the order at the next attempt in one commit with the ruling. The next `next` hands out that order, and the superseded attempt can no longer be recorded: `record-result` and `record-missing` refuse it `attempt-not-pending`, and a hand `submit` echo for it no longer matches.
- When the re-slice empties the batch, the fixer pending is dropped and the session settles as it does when a ruling empties the batch before emission.
- A render or commit refusal during the re-emission refuses the whole `rule` with state unchanged and `fix-batch.json` restored. If the session process dies between the re-render and its commit, run the same `rule` again.
- Every `rule` on an emitted attempt returns a new result key, `fixerOrder`. Not reshaped: `{reshaped: false, attempt, reason}` with `reason` `dispatch-not-ruled-out`, `fixer-landed` or `fixer-committed`. Reshaped: `{reshaped: true, attempt, supersededAttempt, reason, commitCheck}` with `reason` `reshaped` or `batch-emptied` and `commitCheck` `clean` or `unreadable` (git could not tell, which does not block the re-emission).

### Review record: an abandoned session writes its own record

- `review_record_session.py write` takes a new flag, `--abandoned "<reason>"`, for a session the orchestrator closed before its loop ended. Without it nothing changes.
- Two new refusals: `review-session-not-abandonable` (the session ended; write its record without the flag) and `review-session-abandon-reason-missing` (the reason is blank). `review-session-not-terminal` is still the refusal for an unfinished session written without the flag.
- The record reads `not-reviewed` and can never read `reviewed`. Its `whatIsMissing` carries the line "session abandoned: ...", and a finding still open reads undecided ("still open when the review loop ended").
- `checked` carries the reason and a line that findings in seat results recorded but never folded appear only in the raw findings files.
- A new optional account key, `abandoned: {"reason": ...}`, admits an empty `reviewers` list: a session abandoned before any seat result lists no reviewer. An account without the key still needs at least one reviewer.

### Native implementer: enroll links the installed dependencies

- `native_engine.py enroll` now links each installed dependency folder of the build worktree (`break_it.DEPENDENCY_DIRS`, today `node_modules`) that the base does not track into the isolated worktree, through the one helper `break_it._link_dependencies`. A caller that reads the enroll result finds a new key, `dependencies`, beside `ok` and `head`: `{"linked": [...]}` lists exactly the links that exist.
- `dependencies` carries a `note` when the helper declined or nothing was linked: `dependency-link-unsafe` and `dependency-link-failed` (the helper's reasons, which never refuse enroll), `already-present` (every installed folder is already in the tree because the base tracks it) and `none-installed` (the build worktree has no dependency folder). A link made cleanly has no `note`.
- `close` removes that link before `git add -A`, only when the base does not track the path and the link resolves to the build worktree's own folder; a path the base tracks, or a link resolving elsewhere, is collected as before. An unlink failure forfeits `native-collect-failed`.
- The break-it guard (`_link_dependencies`) gains two checks, which also apply to a break-it run: a dependency folder that is itself a link into another part of the checkout is `dependency-link-unsafe`, and the entries of a `.bin` directory are scanned like package links, so one that links into the checkout outside the dependency folder is `dependency-link-unsafe` too.
- A new result key (`dependencies`, with its `note` tokens). No flag or refusal reason changed; `native-collect-failed` now also covers an unlink failure.

### Native dispatch: open prints a launch prompt

- `native_engine.py open` prints `agent.launchPrompt`: one sentence that points the subagent at `agent.promptPath` ("Read the file `<promptPath>` in full with the Read tool before doing anything else, then follow it exactly: it is your whole work order."). The standard dispatch path for the native implementer, and for the native fixer with the emitted order file's path, is that sentence as the subagent's prompt; the order is never re-emitted inline.
- A new key in the printed `agent` object. No flag or refusal reason changed.

### Review fixer: the cloud localSockets route

- In a cloud session on Linux whose calibration turns on `localSockets`, the claude write channel refuses `engine-config:sandbox-access-unsupported-platform`, so the review's host-seat fixer runs as a native fixer subagent in the build worktree (no worktree isolation), dispatched with the pointer prompt, writing its own payload landing and its own commit as the fixer order says. It is never a native implementer order.
- No key, flag or refusal reason changed; the reason above is the existing one the channel already gave.

### Review: the verify-command check skips shell keywords

- `lib/repo_doctor.py` check 5 resolves the verify command's first word in command position that names a program. It skips shell keywords (`if`, `then`, `!`, `{`, …), builtins with their arguments (`[`, `[[ … ]]`, `test`, `cd`, …), `VAR=value` prefixes and redirections; after `command`, `exec` or `time` and their options it checks the program they run (`command -v` only queries, so it is skipped). A quoted operator such as `";"` is an argument, not a command separator. A program word with a `/` resolves as an executable file under the project root, not the caller's directory.
- When no word can be read as a program (a `case` construct, a program word only the shell can read such as `$PY` or `"python3"`, an unclosed quote), the result's new `unchecked` list says so and the message carries it as a note. It is never drift, so it adds nothing to `signal_hash` and asks for no re-run of review-init. While a note stands, `nudge_acked` reads false so the note is shown, and drift the owner already acknowledged is left out of the message.
- A command whose real program is absent still reports "verify command no longer resolves: <program>". The check fails safe: when the command quotes or escapes a word or carries a comment, or an assignment (`export PATH=…` included) or `cd`, `pushd`, `popd`, `source` or `.` comes before the program, an unresolved program reads as not checked ("… does not resolve here, but …"), never as stale.

### Wave watch: a cloud lane sent a fix order is watched again

- A terminal, started cloud lane whose handback or park is recorded is watched again, exactly like a live cloud lane, from the moment it is sent a fix order until its next ending. A fix order is a `vet not-ready` amendment, or a fix-order relay to the lane's session composed with the new `cloud_relay.py compose --fix-order` and read delivered (or a may-hold-text verdict) by `check`; the window opens at the message's compose time (`sentAfter`), not at the check, so a re-check moves nothing. A `reoutcome` amendment, or a vet `ready` or `parked-blocker`, closes it.
- The window is the fix order to the lane's first handback, stop or park (a superseded park does not count). Endings and notes from before the fix order are not re-reported; the closing ending fires `lane-terminal` as a live lane's does; nothing about the lane surfaces after it. A refused, never-started or local lane is never re-opened, and a lane passed `--ignore-launch` is not re-added.
- A reopened lane's `cloudLanes` entry carries `reopenedAt` and `reopenedBy` (`vet-not-ready` or `fix-order-relay`). Its stale clock starts at the fix order.
- A new degradation token, `fix-order-unavailable`, discloses an unreadable relay state; only `vet not-ready` amendments re-open lanes meanwhile.
- A comments read that was partial adds a result key, `unreadIssues` (`[{"launchId", "issue"}]`, absent when nothing went unread), on `run`, `watch_arm` and `loop` results.
- A not-ready lane whose fix goes to a fresh launch is now passed `--ignore-launch` (or its vet recorded `ready` or `parked-blocker` when done), or the watch keeps waiting on the old lane.
- No ledger record kind changes; `cloud-relay.json` gains one optional key, `fixOrder`.

### Launch ledger: a repeat outcome after a fix order is recorded

- `launch_ledger.record_outcome` on a terminal lane still records a repeat outcome as a `reoutcome` amendment, and still skips one identical (same outcome and evidence) to an amendment already recorded (`recorded: "amendment-existing"`). When the lane holds a `vet not-ready` amendment, only amendments at or after the newest one (by `ts`, ties included) count for that check, so a repeat that answers a fix order is written (`recorded: "amendment"`) and closes the reopening the wave watch reads from the ledger.
- That `reoutcome` is stamped no earlier than the `vet not-ready` it answers, so a clock stepped back cannot record a closer older than the fix order. An amendment whose `ts` is not a finite number is neither a fix order nor a match for this check.
- A lane with no `vet not-ready` amendment, and every other amendment kind, keeps the whole-history check. No key, flag or refusal reason changed.

### Verify: the driver runs the gate and lands its own result

- `round_driver.py run-verify --session-dir D [--timeout SECONDS]` (default 3600) runs the session's bound verify command (`{baseRef}` bound to the pinned base) under `bash -c` in the repository root, with stdin closed and stderr merged into stdout, and writes the `run-verify` landing itself. It works on the pending `run-verify` step and on the concurrent gate while `dispatch-audits` is pending (`payload.verify`).
- The landing payload is `{result, exitCode, outputSha256, outputPath, command, ranBy: "round-driver"}`: exit 0 is `pass`, any other exit `fail`, a run past the timeout `timeout` (`exitCode` is `null`). An unconfigured command (absent, empty or `none`) runs nothing and lands `{result: "none", ranBy: "round-driver"}`. The captured output is in `landing/run-verify/_verify-output.a<K>.<token>.log`, and `outputSha256` is the hash of exactly those bytes.
- The landing and a `run-verify`/`landed` journal row (`round`, `attempt`, `payloadSha256`) are written in one commit. `state.json` and its state hash do not change. While the command runs the verb holds an exclusive claim file, `landing/run-verify/_verify-claim.a<K>.json`; a claim whose process is gone is taken over and reported as `staleClaimTakenOver: true`. The session lock is held only to read the slot and to publish, so `next`, `advance` and the auditors are not blocked by the run.
- The verb answers one JSON object, `{ok: true, result, round, attempt, landingPath, outputPath, payloadSha256}`. A refusal answers `ok: false` and exits 0, with one of `run-verify-not-pending`, `run-verify-already-landed`, `run-verify-locked`, `run-verify-in-progress`, `run-verify-claim-failed`, `run-verify-no-bash`, `run-verify-spawn-failed`, `run-verify-output-unwritable`, `run-verify-publish-lock-held` or `run-verify-slot-moved`; a refusal after the claim was taken releases it, and nothing lands.
- `advance` folds a non-CI `run-verify` landing only when the journal holds the driver's `landed` row for that round, attempt and payload hash, on the bare-payload route and the durable seat-record route alike (the check sits in the one `submit` chokepoint). Otherwise it refuses `fold-refused` with `verify-landing-not-driver-written` in `detail` (it is the `reason` at `submit`); the step stays pending and the state hash is unchanged. A journal that cannot be read refuses the same way.
- A `ci-exact-head` claim is still written by the orchestrator and is still checked against the fetched run at the fold. A hand `submit` is not subject to the new check.

### Hooks: the plugin approves its own review-loop scripts

- A new PreToolUse(Bash) hook, `hooks/plugin_scripts_allow.py` (the fourth hook on the Bash matcher in `hooks/hooks.json`, after the iPhone approver and before the native fence), prints `permissionDecision: "allow"` for one plain call: `python3 [-B] <plugin root>/lib/<name>.py [args…]`, where `<name>` is one of the 9 scripts in `APPROVED_SCRIPTS`: `round_driver.py`, `break_it.py`, `review_store.py`, `grounding_stage.py`, `mode_reconcile.py`, `calibration_resolve.py`, `size_count.py`, `order_lint.py` and `dispatch_guard.py`. The worktree guard's classifier still has the last word: a call it denies gets no decision from this hook.
- For `round_driver.py` the first argument must be one of the verbs in `ROUND_DRIVER_VERBS`: `next`, `submit`, `record-result`, `record-missing`, `advance`, `correct-fixer-refusals`, `attest`, `checkpoint`.
- What still goes to the normal permission path: any other plugin script; the driver verbs `run-verify` and `rule`; a `round_driver.py` call carrying `--verify-command`, `--break-it-interpreter` or `--records-path` in any argparse spelling (in full, with `=value`, or as a prefix abbreviation such as `--verify` or `--br`); any compound or variable form (`;`, `&&`, `||`, `|`, `&`, a redirect, `$VAR`, `$(…)`, a backtick, a backslash, a glob or brace outside quotes), including the skills' own `ROOT_DIR=…; python3 -B "$ROOT_DIR/…"` form; and any other program, a relative path or a path with `..`.
- A listed script writes only its own fixed file names under a session or store directory its caller names. `review_result.py`, whose `write --path` replaces a caller-named file, is not on the list.
- For `round_driver.py`, the call must name its session folder once, as `--session-dir`, and that folder's `loop-state.json` must still match the stamp the driver wrote beside it (`loop-state.mirror.json`); a hand-edited state file, an abbreviated or repeated `--session-dir`, or a relative one with no working folder gets no decision.
- It applies in every session where the plugin is enabled, local and cloud, on Claude Code only. It is not wired on Codex (`hooks/hooks-codex.json` still wires nothing).
- It is a best-effort check over the command text, not a parse of what Bash will run: every doubt (an unbalanced quote, an expansion character, an operator, an unlisted path, an internal error) ends in no decision, never in an allow. It never denies and never asks.
- An approved `round_driver.py` call can run break-it tests whose command text comes from a review finding, so approving the driver approves that text running; the hook does not read it.
- No command, flag, result key or file shape changes; a project's own allow rules and permission mode are unaffected.

### Skills: helper calls are written in the form the hook approves

- The review-code and workhorse skills (and their `reference/` files) used to show the nine approved scripts as `ROOT_DIR="${CLAUDE_PLUGIN_ROOT}"` plus `python3 -B "$ROOT_DIR/lib/<name>.py" … --session-dir "$SESSION_DIR"`, often over several lines, which the hook sends to the normal permission check. They now show each call as one line, `python3 -B <plugin root>/lib/<name>.py <verb> <args…>`; `skills/review-code/SKILL.md` § Auto-Fix Loop states the rule once.
- Placeholders: `<plugin root>` is the resolved plugin root the session bootstrap prints as "Plugin root (absolute)", `<session dir>` is the literal session folder, and any other `<…>` is a value the agent fills in. The agent writes the real paths into the line and sets no shell variable that feeds the call.
- Still on the normal permission path by design: the session's first `round_driver.py next` (it carries `--verify-command`, and `--break-it-interpreter` when calibration sets it), the `run-verify` and `rule` verbs, and every script not on the hook's list. In `reference/setup.md` the calibration and storage calls are one line each, with the value they print placed in a quoted literal for the unchanged parsing lines.
- No command, flag, result key or file shape changes; only how the skills write the calls. `lib/tests/test_skill_helper_call_form_2158.py` renders every call form in the skill text and checks it against the hook's `decide`.

### Worktree guard: a quoted shell program is read as commands

- For `bash`, `sh` and `zsh` given `-c` (option clusters such as `-lc` and `-ec`, `-o`/`-O` values and `--` included), and for `eval`, the guard checks the program text one level in, the same way it checks a top-level command. So `bash -c "git checkout -- ."` and `eval "git checkout -- ."` are refused in a dirty tree, and `bash -c "echo hi"` stays allowed.
- A program the guard cannot read is refused whatever the tree holds. That covers a variable, a `$(...)` or backtick substitution, a backslash escape, a nested quote, a `-c` with no program, a command word inside the program that comes from a variable, an option or script word before `-c` that comes from a variable, and a second level of `-c` or `eval`. The refusal names the next step: run the program's commands as plain commands, or pass the program as one single-quoted string.
- Inside a program, an `exec`, `command` or `builtin` with any word holding `$`, a backtick or a backslash is refused the same way, `command -v "$TOOL"` included; `command -v git` stays allowed.
- Leading shell words and environment assignments are skipped in any order (`then LC_ALL=C bash -c ...`) before the guard reads the command word.
- A known wrapper (`timeout`, `env`, `nohup`, `nice`, `sudo`, `xargs` and the like) before a `bash`/`sh`/`zsh` `-c` is refused as an unreadable program. `find -exec`, another interpreter's `-c` and a script file are not read.
- A lone `git checkout <x>` sent to another repository (`git -C <dir>`, `--git-dir`, `--work-tree`, or a `GIT_DIR`/`GIT_WORK_TREE` assignment) is refused whatever either tree holds, a clean one included, at top level and inside a program, because the guard cannot tell whether `<x>` is a path there. A `--detach` checkout of one operand with no path after it is allowed here or there, because git takes no path after `--detach`, and so is `git -C . checkout main`. The refusal names the route: `git -C <dir> switch <branch>` or `git -C <dir> switch --detach <commit>`.
- Some harmless commands are refused too, whatever the tree holds, each with a next step: inside a program, any program the guard cannot read (such as `bash -c "cd $DIR && make"`), `command -v "$TOOL"`, and a wrapper before the shell (such as `timeout 5 bash -c …`); outside one, `command -v eval`, a setup line such as `eval "$(ssh-agent -s)"` or `eval "$(brew shellenv)"`, and a wrapper followed by the bare word `eval` (such as `timeout 600 make eval` or `time python3 -m pytest -k eval`). A program fed to a shell on its input (`echo '…' | bash`, `bash <<< '…'`) is not read.

## 0.46.0

### Before you upgrade

Check these in a consuming project when it adopts 0.46.0. Each step names the note it comes from.

- **After switching.** **Nothing is owed.** An advisor driving a merge train reads the base branch's protection first. Where it requires pull requests to be up to date before merging, every PR is still brought current before its merge, with no admin bypass. Where it does not, a vetted PR outside a stack is no longer re-synced and re-tested after an unrelated merge: it is current when GitHub reports no conflict and nothing merged since its last sync touched its files. `main`'s post-merge run stays the union check in both cases. See [Merge train: what "current with its base" means](#merge-train-what-current-with-its-base-means).
- **After switching.** **Nothing is owed.** An implementer order that names a bite-proof now carries the record format inline, and an order that names one while the plugin's bite-proof rubric cannot be read is refused at open. See [Implementer orders: the bite-proof record format rides inline](#implementer-orders-the-bite-proof-record-format-rides-inline).
- **After switching.** **Nothing is owed.** The certification loop's leftovers are gone: dead helpers in the review-loop libraries (`_write_interim_receipt`, `_pending_step`, `_row_matches_ruling_id`, six re-export aliases in `round_driver.py`, `load_records`, `blocking_findings_from_dimension_results`, and unused constants), with no caller anywhere; the keep-or-retire list's review-loop section stops calling it the certified review loop.
- **After switching.** **Nothing is owed.** An engine call in plugin code that left stdin open now fails CI, and a caller that passes an inherited `stdin=` or `input=None` to the helper gets a `ValueError`. See [Engine CLI calls: one stdin chokepoint](#engine-cli-calls-one-stdin-chokepoint).
- **After switching.** **Re-run the claude conformance probe before the next wave's `preflight-entry`.** A claude probe result taken before the upgrade records no config dir and is refused as `probe-config-dir-unrecorded:claude`. See [Preflight: the claude probe runs under the launch's config dir](#preflight-the-claude-probe-runs-under-the-launchs-config-dir).
- **After switching.** **Nothing is owed.** A caller that reads a `dispatch-write` write forfeit now also finds `dirtiedPaths` on the "forfeited twice" result, and both write-forfeit disclosures say whether the timeout cut the engine off and whether work landed. See [Dispatch: both write forfeits name what landed](#dispatch-both-write-forfeits-name-what-landed).
- **After switching.** **A project whose guardian config file is unreadable or not valid UTF-8 now sweeps as `degraded` and loses benching until the file is fixed; nothing else is owed.** See [Guardian: an unreadable or non-UTF-8 config is degraded](#guardian-an-unreadable-or-non-utf-8-config-is-degraded).
- **After switching.** **Nothing is owed.** Guardian's hotspots lens stops ranking `.tsx`/`.jsx` files on lizard's complexity figures, which lizard mis-measures in JSX. Those files now read unmeasured, so a TSX-heavy project's hotspot list gets shorter and the sweep lists the hotspots lens as degraded with the count of unmeasured files. See [Guardian: TSX/JSX complexity reads unmeasured](#guardian-tsxjsx-complexity-reads-unmeasured).
- **After switching.** **Advisors who build PR or stack sheets put each acceptance the owner would weigh up as its own Accept item, and give the "What you're accepting" fold's `ifLeft` as a list of routine notes; nothing is owed for existing sheets, and a string `ifLeft` builds exactly as before.** See [PR sheet: the fold keeps only routine notes, as a list](#pr-sheet-the-fold-keeps-only-routine-notes-as-a-list).
- **After switching.** **An advisor building a PR or stack sheet passes `--pr-body <number>=<file>` for every covered PR and gives `accounting` for every acceptance those bodies list (item, fold line, leftover or Canon), and the build refuses a sheet that misses one; a sheet built earlier shows the not-checked line where it said nothing to accept.** See [PR sheet: every PR-body acceptance is accounted for](#pr-sheet-every-pr-body-acceptance-is-accounted-for).
- **After switching.** **A project whose calibration names a Python launcher and whose repository root has a lockfile or requirements file writes and pastes new setup text once** (the cloud check reports the setup text out of date, because the stamp gains the fill step). Nothing is owed for any other project. See [Cloud setup: the setup text fills the launcher's dependency caches](#cloud-setup-the-setup-text-fills-the-launchers-dependency-caches).
- **After switching.** **Nothing is owed.** A review finding about a PR body is now fixed in a staged copy and copied onto the PR by the review itself after it converges, and the fixer order forbids every GitHub write. See [Review: a PR-body finding is fixed in a staged copy](#review-a-pr-body-finding-is-fixed-in-a-staged-copy).
- **After switching.** **Nothing is owed.** Every review seat's order, on every engine, now carries one standing rule: a seat reviews by reading and never runs the project's own files, and a fixer runs only the commands its order names. The light-lane reviewer, the grounding seat, the brief check and the spec checks, whose prompts the order renderer does not write, get the review rule through the dispatch preamble every engine review dispatch is fed, and a native host grounding seat through its order. It is a request in the prompt text; nothing enforces or checks it. See [Review seats: one standing rule, review by reading](#review-seats-one-standing-rule-review-by-reading).
- **After switching.** **Nothing is owed.** Two dead pieces of the plugin are gone: `identifiers.py`'s retired content hash and `model_registry.escalate()`'s step to another vendor at the top of a ladder. See [Retired: the identifiers content hash and the cross-vendor escalation step](#retired-the-identifiers-content-hash-and-the-cross-vendor-escalation-step).
- **After switching.** **Nothing is owed.** A fixed Python, JavaScript or TypeScript break-it finding's test now counts as kept when its fixture and assertions appear unchanged in a file the final diff carries, at any path, so a formatter run or a move of the test no longer parks the review with `changed` or `missing`. A `breakItKept` row can now read `kept` with reason `body-match`, or `unresolved` with one of the new reasons below. See [Break-it tests: the keep check matches a test by what it checks](#break-it-tests-the-keep-check-matches-a-test-by-what-it-checks).
- **After switching.** **Nothing is owed.** A break-it finding that the owner or advisor ruled out of scope through the `rule` verb, and that a round's audit then cleared, no longer parks the review for want of a kept test; it reads `ruled-out-of-scope` and the review record lists it as a ruling. An `out-of-scope` disposition with no clearing audit now runs the keep check, where before it read `not-required`. A `run-verify` payload may also carry `via: "ci-exact-head"` with the CI run's evidence when the local verify command cannot run; a payload without `via` folds as before, and `ci` or `reason` without `via: "ci-exact-head"` is refused. See [Break-it tests: a ruled-out test is exempt](#break-it-tests-a-ruled-out-test-is-exempt) and [Verify: CI on the exact head can stand in](#verify-ci-on-the-exact-head-can-stand-in).
- **After switching.** **Nothing is owed, except that a consumer that reads refusals entries with a closed key set must accept `route`.** An implementer may take the one route a hook's own refusal message names, and the entry then carries it. See [Refusals: a hook-named route](#refusals-a-hook-named-route).
- **After switching.** **Nothing is owed.** The worktree guard no longer refuses a `git checkout --ours|--theirs` or `git restore` of paths the merge left unedited because of the merge's staged changes elsewhere. See [Worktree guard: a merge in progress](#worktree-guard-a-merge-in-progress).
- **After switching.** **Nothing is owed.** A heredoc body in a few exact command shapes is no longer scanned for commands. See [Worktree guard: text that only names a command](#worktree-guard-text-that-only-names-a-command).
- **After switching.** **Nothing is owed.** Every worktree guard refusal text now ends with the exact command or tool to use next. See [Worktree guard: every refusal names its next step](#worktree-guard-every-refusal-names-its-next-step).
- **After switching.** **Nothing is owed.** A desktop-started session's automatic checkpoint runs while the session is off screen, and the mod writes `<id>.skip` beside the notes. See [Automatic checkpoint: a desktop-started session counts as attended off screen](#automatic-checkpoint-a-desktop-started-session-counts-as-attended-off-screen).
- **After switching.** **Nothing is owed.** An orchestrator that wants the review loop to cross-check a review fixer's reported refusals against the fixer subagent's transcript passes `--fixer-transcript <path>` on `record-result`, `advance` or `submit`; without it every fixer row journals `refusalCheck: unobserved` and nothing is refused. A fixer that committed and wrote no landing is now refused `fixer-committed-unlanded`: re-dispatch the order so it lands. See [Review fixer: Write/Edit only, every refusal reported, and the landing always written](#review-fixer-writeedit-only-every-refusal-reported-and-the-landing-always-written).
- **After switching.** **Nothing is owed.** The showrunner charter's board duty now says a new issue files only on the owner's word. See [Showrunner: the board duty names the filing rule](#showrunner-the-board-duty-names-the-filing-rule).
- **After switching.** **Nothing is owed.** The wave watch stops reporting a cloud park once the same lane posts a note after it, or edits its progress comment to a resumed phase more than 300 seconds after it, `cloud_relay.py check` reads every send attempt of a relayed answer (a send with the header line dropped reads `relay-text-mismatch` with `headerDropped: true` at the end of the wait unless an exact send succeeded), and one answered note can be ignored by id with `--ignore-event LAUNCHID:builder-note:COMMENTID`. See [Wave watch: a superseded park, the relay check, and one answered note ignored by id](#wave-watch-a-superseded-park-the-relay-check-and-one-answered-note-ignored-by-id).
- **After switching.** **Nothing is owed.** `lib/stack_check.py list` now falls back to GitHub's REST stacks API where a cloud session's proxy refuses GraphQL, a new `lib/stack_merge.py` merges a stack's top layer over REST, and a second pass that sees a changed stack snapshot now refuses `order-mismatch` on both transports. See [Stacks: membership and merge through REST in a cloud session](#stacks-membership-and-merge-through-rest-in-a-cloud-session).
- **After switching.** **Nothing is owed.** A cloud advisor can now launch a build that depends on another pull request, and the wave watch can resolve its repository, where the cloud proxy refuses GraphQL. See [Cloud: the dependency gate and the watch's repository read work through REST](#cloud-the-dependency-gate-and-the-watchs-repository-read-work-through-rest)
- **After switching.** **Nothing is owed.** An advisor in a cloud session gets the wave watch's open-PR list and cloud lanes' activity age, and can launch an upper stack layer, where the proxy refuses GraphQL. See [Cloud: the watch's PR list and activity read, and the upper-layer launch, work through REST](#cloud-the-watchs-pr-list-and-activity-read-and-the-upper-layer-launch-work-through-rest).
- **After switching.** **Nothing is owed.** Owners see fewer already-fixed leftover cards: a finding an audit raised, which the review then fixed and audited under its own key, is recorded fixed and no longer left for the owner. See [Review: a finding an audit raised is audited under its own key](#review-a-finding-an-audit-raised-is-audited-under-its-own-key).
- **After switching.** **Nothing is owed.** An advisor with two or more PRs waiting can draft their vets in parallel with the new `vet-drafter` agent, which runs on the advisor's own model; the advisor still checks each draft, posts the receipt and writes the slot. See [Vetting: the vet-drafter drafts vets in parallel](#vetting-the-vet-drafter-drafts-vets-in-parallel).
- **After switching.** **A project that lists setup commands and declined the dependency hook before this release may have no setup inputs (item 18) stored, so a lockfile change does not make the cloud check report the setup text out of date.** Set item 18 through configure, or run the hook offer again and answer, then write and paste new setup text. See [Configure: the hook offer saves the detected inputs on either answer](#configure-the-hook-offer-saves-the-detected-inputs-on-either-answer).
- **After switching.** **Nothing is owed for a project with the dependency hook (item 19) off.** A project with it on, whose launch branch lacks the committed, registered hook, now launches on the owner's machine with reason `dependency-hook` until the hook files are committed and pushed on that branch. A project with the dependency hook on sets item 17, 18 or 19 again to rewrite the script, then commits and pushes it. See [Cloud readiness: the dependency hook on the launched commit](#cloud-readiness-the-dependency-hook-on-the-launched-commit).
- **After switching.** **Nothing is owed for a project without the plugin pin hook.** Its setup text, stamp, cloud check and readiness read as before. A project that wants a plugin release to reach cloud builds by one pin commit instead of a paste runs `cloud_plugin_pin.py write --cwd .`, commits and pushes the hook script, the settings entry and the pin file, then writes and pastes new setup text once, because the stamp then covers the setup steps and the startup-loaded plugin parts, and then runs the cloud check. See [Cloud setup: the plugin pin hook](#cloud-setup-the-plugin-pin-hook).
- **After switching.** **An advisor that put a PR-tied collector item in a "What you're accepting" item or a leftover's text by number must move it to `collectorItems`, because such a sheet input is now refused when that card has no options.** See [PR sheets: a PR-tied decision rides its PR's sheet](#pr-sheets-a-pr-tied-decision-rides-its-prs-sheet).
- **After switching.** **Nothing is owed.** A review record that read CI red because an older cancelled run of a check was still listed beside a newer run of it now reads the newer run. See [Review record: CI reads each check's latest run](#review-record-ci-reads-each-checks-latest-run).
- **After switching.** **Nothing is owed.** A stack launched once on its parent issue is now cleaned up as one lane; a PR that links an issue holding its own lane is cleaned up exactly as before, unless the PR also links a sub-issue of that issue, in which case it is a layer of the stack. See [Cloud cleanup: a stack launched on its parent issue cleans up as one lane](#cloud-cleanup-a-stack-launched-on-its-parent-issue-cleans-up-as-one-lane).
- **After switching.** **Nothing is owed, and there is no setting to change.** A JavaScript project's break-it tests run when the reviewed checkout has `node_modules` installed; a build worktree with no `npm install` records them not-run. See [Break-it tests: a JavaScript test reaches the installed dependencies](#break-it-tests-a-javascript-test-reaches-the-installed-dependencies).
- **After switching.** **Nothing is owed.** A builder that continues or retries an order can pass the order's original base, and items an earlier attempt already committed then count as delivered instead of forfeiting `items-undelivered`. See [Dispatch: a continuation counts an earlier attempt's delivered items](#dispatch-a-continuation-counts-an-earlier-attempts-delivered-items).
- **After switching.** **Nothing is owed.** A review panel keeps its Claude seats when a session's start event omits the model: compose reads the model from the session's own transcript instead of reading it as unknown. See [Review panel: the host model falls back to the session transcript](#review-panel-the-host-model-falls-back-to-the-session-transcript).

### Review: a finding an audit raised is audited under its own key

- A finding an audit raised (`discharged-but-new-issue`, in `newIssues`) used to settle `left-for-owner` when a later fix round re-raised its parent, fixed both, and the later audit ruled only on the parent. It now rides that later audit as a target of its own: `payload.targets[]` gains a row with the same fields as a batch target plus `spawnedFrom` (the parent's key), and every target's `roundFindings` lists it so the parent's auditor can attribute its repair.
- An audit that discharges the rider records it `fixed` at the audits fold, and the review record reads it `fixed` like any audited fix. Any other ruling, a missing result, an unauthenticated one, no independent auditor or an ambiguous one leaves it with no disposition, and the end-of-loop settle leaves it for the owner as before.
- A rider is never part of the fix list, the audit-stall breaker's outcomes or the PR-body audited check. A round that audited a rider records `spawnedAudits` (`{id, spawnedFrom, ruling}`), and a rider not discharged records a `spawned-audit-not-discharged` decision in place of `not-discharged`.
- `state.auditSpawned` (`{child key: parent key}`) is new and optional; a session without it audits as before. The state version does not change.

### Vetting: the vet-drafter drafts vets in parallel

- New agent `agents/vet-drafter.md` (`superheroes:vet-drafter`), `model: inherit`, tools `Read, Grep, Glob, Edit, Write, Bash`. It writes `draft-receipt<ordinal>.md` and `draft-slot<ordinal>.md` to the draft directory the advisor names and posts nothing.
- `skills/showrunner/reference/vetting.md` § Parallel vets says when to use it, how ordinals are assigned and recorded, the dispatch inputs (the installed plugin root among them, so the drafter reads the vet contract from the installed plugin and never from the PR branch), that the dispatch carries no model override, that the drafter writes every advisor-only act (a misses-log or collector append, a filing) as proposed, for the advisor to make, and that the verdict, the posting and the slot write stay the advisor's. On Codex the advisor vets serially.
- The agent file joins the cloud setup text's plugin inventory (`lib/cloud_setup_text.py` `_plugin_inventory` stamps each agent file), so a project with the plugin pin hook sees the cloud check report its setup text out of date once, as after any release that changes an agent file.

### Stacks: membership and merge through REST in a cloud session

- `lib/stack_check.py list` takes a new flag, `--transport auto|graphql|rest`, default `auto`. `auto` reads by GraphQL and re-runs the whole read through REST (`GET /repos/{o}/{r}/pulls/{pr}` and `GET /repos/{o}/{r}/stacks/{n}`) only when the first GraphQL call is refused by the cloud proxy, a non-zero exit carrying `HTTP 403` and `use the REST API`. Any other GraphQL failure refuses as before, and a read is never mixed across transports.
- New file `lib/stack_merge.py` with verbs `merge --repo <owner/name> --top <top PR> --sha <top head sha> [--poll-timeout S] [--poll-interval S]` and `poll --repo <o/r> --top <n> --uuid <u> --sha <sha>`. `merge` sends `PUT /repos/{o}/{r}/pulls/{top}/merge-async` pinned to the top head's sha and polls the request; it exits 0 only when GitHub reports `status: merged`. Otherwise it returns `merged: false` with a `reason` (`merge-request-refused`, `merge-response-unreadable`, `head-mismatch`, `merge-failed`, `merge-enqueued`, `poll-timeout`, `bad-argument`, `gh-unavailable`); `poll` resumes a `poll-timeout`.
- `rubric/native-stacks.md` names the REST calls that create a stack (`POST repos/{o}/{r}/stacks`) and grow one (`POST repos/{o}/{r}/stacks/{n}/add`) for an advisor in a cloud session, with the read-back through `lib/stack_check.py list`. No helper wraps them.
- The two-pass membership check now also compares the stack snapshot between passes on both transports: a second pass whose stack number, size, base, or the queried pull request's position, head or base changed refuses `order-mismatch`.
- No existing key, flag or refusal reason changes; local steps are unchanged.

### Cloud: the dependency gate and the watch's repository read work through REST

- `lib/stack_check.py`'s `read_pr_vet_state` (the launcher's dependency gate) and `resolve_repo_slug` (the launcher and the wave watch) now re-read through REST (`GET /repos/{o}/{r}/pulls/{pr}`, `GET /repos/{owner}/{repo}`) when `gh pr view`/`gh repo view` is refused by the cloud proxy. Any other failure refuses as before, and a REST failure after the refusal refuses `stack-unreadable` with detail `graphql refused; rest: …`.
- The proxy-refusal test now matches `HTTP 403` with or without parentheses (the `gh pr view` shape has none).
- No key, flag, or refusal reason changes.

### Cloud: the watch's PR list and activity read, and the upper-layer launch, work through REST

- `lib/stack_check.py` gains `list_open_prs`, the one read of the open-PR list: it reads `gh pr list --state open --limit 1000` and re-reads `GET /repos/{owner}/{repo}/pulls?state=open&sort=created&direction=desc` page by page, stopping at the first 1000 rows, only when the proxy refuses GraphQL. The wave watch's open-PR list and the launcher's base-PR lookup for an upper stack layer read through it. `lib/gh_pages.py`'s `read` takes an optional `limit`.
- The wave watch's cloud activity read re-reads through REST on the same refusal: the issue (`GET …/issues/{n}`), its timeline, the pull requests whose body closes it with a closing keyword and that target the default branch or are a layer of a native stack, and the branches whose name carries the issue number with their head commit's committer date.
- The REST activity read reads unavailable where REST cannot establish what GraphQL reads: a manually linked pull request on the issue's timeline, a closing reference from another repository, a pull request whose stack membership cannot be read, more than 10 closing pull requests or more than 50 matching branches, or any failed read. A REST read never reports a list, an age or a base PR from a failed read.
- No key, flag, or refusal reason changes.

### Review fixer: Write/Edit only, every refusal reported, and the landing always written

- The fixer order (`rubric/orders/dispatch-fixer.md`, filled by `lib/round_orders.py`) gains three lines. The fixer creates and edits files only with the host's Write and Edit tools, never a shell command that writes a file. It never rewrites a committed break-it test (a formatter, an autofix, a commit hook), and it reports a commit hook that rewrites one. It writes its landing (a host seat) or its result (an engine seat) last on every ending.
- `lib/observed_refusals.py` reads refused tool calls from a Claude Code subagent transcript, best effort over the closed `MARKERS` list of Claude Code refusal messages. On Claude Code the transcript is `agent-<agentId>.jsonl` under the config dir's `projects/*/*/subagents/`, found by the agent id the subagent dispatch returns.
- `lib/round_driver.py` takes a new flag, `--fixer-transcript <path>`, on `record-result`, `advance` and `submit`. A refusal the transcript shows that the fixer payload's `refusals` leaves out refuses `fixer-refusals-unreported`, carrying `unreported` and, off the hand path, a `correction` command. A transcript that cannot be read refuses `fixer-transcript-unreadable`.
- A new verb, `correct-fixer-refusals --session-dir <dir> --refusals-file <json list> [--fixer-transcript <path>] [--attempt N] [--occurrence N]`, rewrites only the landed payload's `refusals`, journals `fixer-refusals-corrected`, and returns `next`, the exact `record-result` (or `--supersede --expect-sha256`) command to resume. It runs from the session's own repo root and refuses `correction-not-fixer-phase`, `correction-session-repo-unknown`, `correction-outside-session-repo`, `correction-refusals-invalid` and `landing-missing`, besides the two refusals above.
- A fixer slot with no landing while HEAD has commits past the order's emission head refuses `fixer-committed-unlanded` (with `commits`) on `record-result`, `record-result --sweep`, `advance` and `record-missing`. The driver does not rebuild which findings a commit fixed from git, so the recovery is to re-dispatch the order so it lands.
- Every recorded or accepted fixer row journals a new field, `refusalCheck`: `checked` when a transcript was read and showed nothing unreported, `unobserved` when none was passed.
- No existing key or flag changes. A consumer owes nothing, except that an orchestrator that wants the cross-check passes `--fixer-transcript`.

### Merge train: what "current with its base" means

- Showrunner duty 6's merge precondition "a branch current with its base" now follows the base branch's protection. Where the branch requires pull requests to be up to date before merging (a ruleset's `required_status_checks` with `strict_required_status_checks_policy`, or classic protection's `required_status_checks.strict`), the PR is brought current before every merge and the advisor never uses an admin bypass to skip that. Where it does not, a PR outside a stack is current when GitHub reports no conflict and nothing merged into the base since its last sync touched its files; otherwise it is brought current first. A failed read counts as requiring up-to-date PRs.
- `skills/showrunner/reference/merge-train.md` § A merge train's "green" carries the two `gh api` reads (the rulesets read with `--paginate`) and says `main`'s post-merge run stays the union check in both cases; the no-re-sync saving applies only where the branch does not require up-to-date PRs and never covers a stack, which stays current as `rubric/native-stacks.md` § How a stack stays current says.
- The charter eval case `s7-merge-word-scope` now states that its `main` does not require up-to-date PRs; its grader is unchanged.
### Implementer orders: the bite-proof record format rides inline

- `dispatch-write` and the native engine's `open` insert a `## Bite-proof record format` block into the staged prompt when the authored order (every verbatim implementer-template copy masked) names a bite-proof. The block is cut at dispatch time from the plugin's bite-proof rubric: the record's shape and the three disclosures owed when a proof cannot be produced. An order that names none is staged as before.
- New refusal: when an order names a bite-proof and the rubric cannot be read or its format markers are not found exactly once, `dispatch-write` returns terminal `unrunnable` with detail `bite-proof-format-unreadable`, and native `open` refuses with reason `bite-proof-format-unreadable`. Nothing is dispatched.

### Engine CLI calls: one stdin chokepoint

- `engine_adapter.run_engine_cli(argv, run=None, **kwargs)` runs an engine CLI (`codex`, `cursor-agent`, `claude`) with stdin closed. Without `input=` the child's stdin is `subprocess.DEVNULL`; with `input=` (a string, including empty) the text is piped in and stdin is not set. It raises `ValueError` before calling `run` for any `stdin=` other than `subprocess.DEVNULL`, for `input=None`, and for `stdin=` together with `input=`. `run` defaults to `subprocess.run` and its result is returned unchanged.
- `engine_authz.implementation_dispatch_allowed`, `engine_detect.probe`, `cloud_relay._call` and `preflight_probe.probe_command` spawn through it. Each keeps its `run=` seam and its `except Exception`, so a refusal reads as a failed probe.
- `plugins/superheroes/lib/tests/test_engine_cli_stdin_census.py` scans the shipped Python and fails on a spawner call in a file that holds an engine argv source when the call neither starts with a non-engine literal argv nor passes `input=` or a `stdin=` other than `None`, `0` or `sys.stdin`. A call that carries `**kwargs` and no explicit `stdin=` or `input=` fails too. `engine_adapter.py` and `engine_dispatch.py` are exempt by name.

### Preflight: the claude probe runs under the launch's config dir

- `conformance_probe.py run` stamps `configDir` on its result: the `CLAUDE_CONFIG_DIR` the claude child was pinned to, as the dispatch journaled it (a probe whose dispatch never opened records `null`), and `null` for every other engine. The schema stays `conformance-probe/2`; the key is additive.
- `preflight-entry` gained `--config-dir <dir>`, the dir the launch will spawn builders with; omitted, it is this process's own resolved dir. A claude record taken under a different dir is refused as `probe-config-dir-mismatch:claude` (the two paths are compared exactly as written, so a differently spelled path to the same dir is refused too; re-run the probe with the launch's spelling), and one with no `configDir` as `probe-config-dir-unrecorded:claude`. The owner's `--launch-without claude --owner-word` still covers claude, whatever dir it ran under.
- A claude fail reason and the pass evidence name the dir as `configDir=<dir>`.

### Dispatch: both write forfeits name what landed

- The `dispatch-write` "forfeited twice (timeout or unreadable)" result gains `dirtiedPaths`, in the shape the `worktree-dirtied-by-attempt` result already carries (`status`, `paths`, `headMoved`, `truncated`, or `status: indeterminate` with a `reason`). Before, a second attempt that timed out after its edits landed returned no list of what changed.
- Both write-forfeit `disclosure` strings now end with what landed: `The timeout cut the engine off and its report is missing.` when the attempt's detail is a `timeout-*` token, then `Work landed: <n> path(s) changed (see dirtiedPaths); verify them before re-ordering.`, `No paths landed.`, or `Whether work landed could not be read (dirtiedPaths: <reason>); inspect the worktree.` The keys `reason`, `detail`, `attemptDetail` and `attempts` are unchanged.

### Guardian: an unreadable or non-UTF-8 config is degraded

- `guardian_sweep.read_config` returns `configStatus: "degraded"` with a `configNotes` entry `guardian-config unreadable (<error type>)` when the guardian layer exists but cannot be read (a permission error, a directory or a dangling symlink at the path, an I/O error) or is not valid UTF-8. Before, an unreadable layer read as `healthy` with benching authority kept, and a non-UTF-8 layer raised `UnicodeDecodeError` out of the sweep. An absent layer, an empty or provenance-only layer, and a layer with no `guardian-config` fence stay `healthy`.
- The guardian cadence write in `core_md` returns `{"action": "refused", "reason": "guardian-layer-not-utf8"}` (`GUARDIAN_CADENCE_REASON_UNDECODABLE`) on a non-UTF-8 layer instead of raising.

### Guardian: TSX/JSX complexity reads unmeasured

- `lib/guardian_lens_hotspots.py` no longer passes `.tsx`/`.jsx` files to lizard. Each tracked one gets a digest record `{"unmeasured": true, "reason": "jsx-unreliable"}` and a `collectorErrors` entry `{"collector": "lizard", "path": …, "kind": "jsx-unreliable"}`, and `coverageGaps` gains one line counting them. When every JS-family file is `.tsx`/`.jsx`, lizard does not run and `complexityCoverage.javascript` reads `not-collected`.
- When any tracked `.tsx`/`.jsx` file exists, `collect()` returns `partial` with a reason that counts them, so the sweep report shows the gap in `degradedLenses`. When that is the only gap, the result also carries `permanentBoundary: true`, so it can seed a baseline. When a language also failed, the reason names both and `permanentBoundary` is not set.
- A `.tsx`/`.jsx` file measured by an earlier sweep produces no `new`, `worsened` or `resolved` drift and no red line once it reads unmeasured. The collector version is unchanged.
- The lizard install guidance (`guardian_tools.INSTALL_COMMANDS`) pins `pip install lizard==1.24.0`. `.js`, `.ts`, `.mjs` and `.cjs` figures are unchanged.

### Retired: the identifiers content hash and the cross-vendor escalation step

- `identifiers.py` drops `content_hash`, `STABLE_FIELDS` and `_normalize_body` (no non-test caller; `work_item_slug` stays), and `model_registry.escalate()` at the top of a vendor's ladder returns `None` instead of the next vendor's first rung (its one caller already treats `None` as no escalation).

### Cloud setup: the setup text fills the launcher's dependency caches

- `cloud_setup_text._fill_lines(cwd, root, clone)` returns the fill step's script lines, or `[]`. The step exists only when the project's core record names a Python launcher (`breakItInterpreter` when set, invalid meaning none; else the launcher the `verifyCommand` runs) and the repository root has a lockfile or `requirements*.txt`. A verify command carrying an environment assignment or an `env` word, a launcher that is a single bare Python interpreter word (a longer launcher such as `python3 -m uv run python` does get the step), and any read or parse failure each give no step.
- The step runs the launcher once as `<launcher> -c pass` in the project's clone, after the setup commands and before the project's tool steps, and logs exactly one line: `dependency fill ok`, `dependency fill FAILED: <launcher> -c pass exited <code>`, or `dependency fill skipped: no clone in …`.
- The step never changes the setup script's exit status: a failed or skipped fill leaves it what it would have been without the step.
- The stamp gains the entry `setup-dependency-fill`, holding the step's lines, in a project that has the step and a stamp. A project without the step keeps its setup text and stamp byte for byte.

### PR sheet: the fold keeps only routine notes, as a list

- `theme/review-template.md` § The items narrows the fold rule: an acceptance with its own consequence for the owner to weigh (a change near access or identity, a cost or CI-time trade, a shift in what gets tested where, an advisor craft call open to veto) is its own Accept item with a short title and `ifLeft`; only routine notes with nothing to weigh (size against the estimate, tests only, a heads-up about something already ruled) fold into the one "What you're accepting" item, and doubt keeps a disclosure its own item.
- `pr_sheet.py build` takes an item's `ifLeft` as a non-empty string (one paragraph, as before) or a list of at least 1 non-empty strings, shown as a bulleted list, one bullet per note. An empty list, or an empty or blank note, is refused with `items <id>: ifLeft must be a non-empty string or a list of at least 1 non-empty strings`; an empty string `ifLeft` now refuses with that line too, in place of the generic "needs an id ... and non-empty text" line.

### PR sheet: every PR-body acceptance is accounted for

- `pr_sheet.py build` takes `--pr-body <number>=<file>` for every PR the sheet covers (the PR's number on a pr sheet, every `prs[].number` on a stack), the file holding the PR's body as `gh api repos/<owner>/<repo>/pulls/<n> --jq .body` prints it. No acceptance a body lists under its `What we're accepting` heading becomes a card on its own: the advisor keeps its curation, and the build checks that the input accounts for every one.
- A build with no body for a covered PR is refused with `PR #<n> has no body: give --pr-body <n>=<file> with the PR's body (gh api repos/<owner>/<repo>/pulls/<n> --jq .body), so the build can check that the input accounts for its What we're accepting`, and `--pr-body names PR #<n>, which the sheet does not cover` for one the sheet does not cover. A value that is not `<PR number>=<file>`, a PR named twice, and a file that cannot be read as UTF-8 are refused too, and `--pr-body` on `index` is a usage error. The API's `build(..., bodies=None)` reads no body: it makes no accounting check, ignores `accounting` and sets no `nothingListed`.
- Each acceptance has a bullet id, `<PR number>:<10 hex>`, which comes from the PR, the acceptance's text and its place among identical ones. A bullet added above the others leaves every other id as it was, so the ids you have written into `accounting` stay right. A first build with no `accounting` is refused with one line per bullet, each naming the id and the start of the text.
- The input's `accounting` is an object of bullet id to one of four targets, and a bullet takes exactly one: `{"item": "<id>"}` (its own Accept item in `items`), `{"fold": "<id>", "line": <n>}` (line n, counted from 1, of that item's `ifLeft` list), `{"leftover": "<key>"}` (the leftover card it restates; the key names exactly one left-for-owner finding) or `{"canon": "<entry id>"}` (a Canon entry the `summary` cites, written `YYYY-MM-DD-xxxxxxxx-N`). A fold line with no bullet accounted to it is allowed.
- The build refuses, collecting every problem and naming the bullet by id and the first 80 characters of its text:
  - `PR #<pr>'s acceptance <id> ("<text>") is not accounted for: give accounting "<id>" one of item, fold with line, leftover, or canon`
  - `accounting "<id>" (PR #<pr>: "<text>") is accounted for more than once: give exactly one of item, fold, leftover or canon`
  - `accounting "<id>" (PR #<pr>: "<text>") must be an object with exactly one of item, fold with line, leftover or canon`, for a value that is not an object, names none of the four, carries another key, or has `line` without `fold` or `fold` without `line`
  - `accounting "<id>" (PR #<pr>: "<text>") names item "<x>", which is not in items`, `names fold "<x>" line <n>, which is not a line of that item's ifLeft list`, `names leftover "<k>", which names no one left-for-owner finding in leftovers`, and `names canon "<c>", which is not a Canon entry id (YYYY-MM-DD-xxxxxxxx-N) cited in the summary`
  - `accounting key "<id>" names no acceptance in the covered PR bodies`
  - `accounting must be an object of bullet id to where that acceptance is accounted for`
  - `the input repeats key "<key>"`, for a key an `--input` JSON object writes twice (an acceptance written twice under `accounting` would otherwise collapse to one)
- A sheet with no card says one of three things about the covered PR bodies, read from the sheet on the page (the accepting line and the app-bar count), the chat prose and the index row. `prSheet.nothingListed` (true, or absent) records that every body was read and lists no acceptance; only a sheet that carries it says "nothing to accept". `prSheet.canonAccounted` (a non-empty list of Canon entry ids, sorted and distinct, or absent) records that every body was read, they list at least one acceptance and every listed acceptance is accounted to a Canon ruling; the page line and the prose line say it was checked and all covered by Canon rulings, naming the ids, and the app bar and index row say it without them (`pr.acceptingCanon`, `pr.acceptingCanonCount`, `index.acceptingCanon` in `sheet-words.json`). The two fields never appear together, and each id in `canonAccounted` must appear in `whatChanged.summary` (a plain substring check; the build checks the Canon id grammar); both readers refuse a sheet that breaks either. A sheet with neither field says it was not checked against the PR body (`pr.acceptingUnchecked`, `pr.acceptingUncheckedCount`, `index.acceptingUnchecked`).

### Review: a PR-body finding is fixed in a staged copy

- A finding citing `SUPERHEROES_PR_BODY.md` now passes compile without being in the git diff. In PR mode the driver stages the body under `<session>/pr-body/` (`original.md`, `staged.md`), the fixer order names a copy in its round's landing dir, and the audit order names the staged and original files. The fixer order forbids every GitHub write; a refused one rides the fixer's `refusals` into the review record.
- The audit fold records `prBodyAudited` on the audit round when every target of that round cleared. After a `converged` terminal, `pr_body_stage.py publish --session-dir D --pr N` copies the staged body onto the PR only when it equals the audited bytes and the live body is still the original, then reads it back. It writes `pr-body/published.json` for every outcome, refusals included.
- The review record's `checked` list gains one sentence saying whether the fix was copied or why not. Branch mode and sessions without `pr.json` stage nothing.

### Review seats: one standing rule, review by reading

- `round_orders.render_order` adds a `## What you may run` block to every seat order it renders (finder, scoped finder, gap sweep, verifier, synthesis, auditor and fixer), from one home in `round_orders.py`; on the `--review-only` path, a hand-composed verifier or synthesis order ends with the same block, printed from `round_orders.seat_rule_block` (see `skills/review-code/reference/verification-pass.md`). The dispatch preamble (`engine_dispatch.ANTIHIJACK_PREAMBLE`), which every engine review dispatch is fed, carries the review seat's rule from the same home in place of its old "you MAY read files and run read-only commands" sentence, so the light-lane reviewer, the grounding seat (`--pr-body-path`), the brief check (`--mode brief-check`) and the spec checks, whose prompts the renderer does not write, get it too; a rendered review order fed through an engine carries it twice, in the preamble and in its own block, with the same words. A hand-rolled review or brief-check engine call, the fallback for when the runner is unavailable, writes the same preamble to the top of its prompt file with the command `skills/review-code/reference/auto-fix-loop.md` gives. The grounding seat's hand-composed order ends with the rule block printed from `round_orders.seat_rule_block`, so a native host grounding seat, which the preamble never reaches, carries it too (`skills/review-code/reference/grounding-seat.md`). A review seat may read, list and search files, including with read-only inspection commands, never runs the project's own files, scripts or tests, and names a run it needs for the driver, which runs the project's declared verify command. A fixer runs only the commands its order names, plus the reads and searches its work needs and the staging its commit needs.
- The rule names no program or command. Engine argv, tool sets and sandboxes are unchanged, and no record check is added: a seat can still break the rule, and nothing checks afterwards.

### Break-it tests: the keep check matches a test by what it checks

- The keep check (`break_it.check_kept`, `breakItKept`) matches a break-it test by its normalised body, at any path in the final diff, when the committed file at the test's path is missing from the head (`not-in-head`), is not in the final diff (`not-in-diff`) or has other bytes (`sha256-differs`). The body match applies to Python, JavaScript and TypeScript break-it tests only. Python is compared by syntax tree (quotes, line breaks, parentheses, comments and blank lines drop out; decorators, indentation, tuple commas and `# type:`, `# noqa` and similar directive comments stay). JavaScript and TypeScript (`.js`, `.jsx`, `.mjs`, `.cjs`, `.ts`, `.tsx`, `.mts`, `.cts`) are matched by tokens: quotes, semicolons, trailing commas, line wrapping and arrow-function parentheses drop out, comments stay (so an added `// @ts-ignore` or a removed `// @ts-expect-error` reads changed), and statement ends are modelled (a line break after `return`, `throw`, `break`, `continue` or `yield` ends the statement). A test in any other language must still be byte-identical at its own path. The test's title may differ; in JavaScript and TypeScript that is the first string of an `it`, `test` or `describe` call at statement start whose name the file takes from the test framework.
- The test must be found exactly once among the files the final diff carries, at module level, with its imports binding the same way and nothing outside it rebinding its names or adding module-level test setup, and it must pass there. Every comparison the check cannot make reads not kept. Every other `check_kept` outcome reads as before.
- The `break-it-run/1` record gains `content`, the test file's text. A record without it keeps the byte-exact check.
- A `breakItKept` row can read `kept` with reason `body-match`, or `unresolved` with `body-unparseable`, `body-empty`, `match-ambiguous`, `binding-conflict`, `host-setup`, `command-unmapped` or `command-selects-tests`. A test found at its own path runs the command the loop ran, unchanged; a test found at another path runs that command with the path replaced.
### Refusals: a hook-named route

- The refused-command stop rule (`lib/command_refusals.py`, `STOP_RULE`) gains one exception: when the refusing guard's or hook's own refusal message names a route, an exact command or tool to use instead, the agent may take exactly that route, once, and records it as that refusal's `route`. Every other form, and every auto-mode classifier denial, stays a stop.
- A refusals entry gains an optional `route` key: a non-blank string, or null when no route was taken. A non-null `route` is valid only with `refusedBy: hook`; `refusals_fault` refuses any other value with `refusals[i].route` and a non-null `route` on a `permission` or `sandbox` entry with `refusals[i].route needs refusedBy hook`.
- A schema-channel engine (codex, cursor) always emits `route`, null when unused. The marker channel and the native implementer may omit it. A consumer that reads refusals entries with a closed key set must accept `route`; the review record's refusals line shows a taken route beside its refusal.

### Worktree guard: a merge in progress

- During a merge (`MERGE_HEAD` present), `git checkout --ours|--theirs <paths>` and `git restore --ours|--theirs <paths>`, and `git restore --source=<x> <file>` for exact indexed files, are judged only on the paths they name. Each is allowed when every named path is unedited since the merge, meaning its content equals what the merge itself wrote or it matches the index; the merge's staged changes elsewhere no longer count against it. A merge state the guard cannot read still refuses.

### Worktree guard: text that only names a command

- A heredoc body is read as text, not as commands, only when the heredoc is the whole command, its delimiter is quoted (`<<'EOF'`), and it is fed to `cat >`, `cat >>` or `tee` writing a file, to `gh issue|pr ... --body-file -`, or to `git commit -F -`; the same holds for the whole `git commit -m "$(cat <<'EOF'` ... `)"` and `gh issue|pr ... --body "$(cat <<'EOF'` ... `)"` message argument. Any other heredoc, and anything that runs in a shell or an interpreter, is read as commands, so a body line that names a discard is refused.

### Worktree guard: every refusal names its next step

- Each worktree guard refusal text ends with the exact command or tool to use next, which is the route the stop rule's exception lets an agent take.
### Automatic checkpoint: a desktop-started session counts as attended off screen

- The mod runs the automatic checkpoint only in an attended session. A session now also counts as attended when the desktop app started it: at `session.start` the mod reads `CLAUDE_CODE_ENTRYPOINT` (`claude-desktop` or `claude-desktop-3p`) and requires that `CLAUDE_CODE_CHILD_SESSION` is unset or empty. Before, the desktop app's Code tab hosted the session as an SDK host and dropped its surface from the roster when the page stopped showing it, so an off-screen desktop session never checkpointed. An interactive session, or one with the desktop surface on the roster at the check, is attended as before.
- A headless `claude -p` builder that a launcher starts from inside a desktop session inherits the desktop entrypoint, but the harness sets `CLAUDE_CODE_CHILD_SESSION` on every shell child of a session, so the child marker excludes it and it stays unattended. Any other entrypoint (a terminal, a cloud session) does too.
- The check fails closed: an entrypoint that is unset, not a string or outside the two desktop spellings, any non-empty child marker (including `0`), or an environment read that throws all read as not desktop-started, and the session starts normally.
- When the mod declines to run at a fill at or above the heads-up line (the trigger minus the heads-up tokens), it writes `<checkpoint dir>/<session id>.skip` with `at`, `reason` (the decision's reason, such as `headless` or `below-trigger`), `tokens`, `trigger`, `surfaces` (the roster, or `null` when unreadable), `isInteractive` and `isDesktopStarted`. It writes once per change of reason or of which side of the trigger the fill is on, and a run or a fill below the heads-up line clears that memory. A failed write is noted and retried at the next measure. The record is reaped with the notes, after `NOTES_MAX_AGE_DAYS`.
- The compaction CLI (`lib/compaction_directive.py`, vocabulary `lib/compaction_cli.json`) gains a `skip --session-id <id>` verb: the record JSON on stdin, written atomically, answering `{"ok": true, "path": ...}`, or refusing with `session-id-invalid`, `empty-record` or `config-dir-unresolved`.

### Break-it tests: a ruled-out test is exempt

- Before the loop certifies `converged`, a break-it finding whose test the keep check would otherwise demand is exempt when two things hold. The finding's effective decision is an `out-of-scope` ruling from the driver's `rule` verb whose provenance names `ruledBy` and `ruledAt`, and a round's audit cleared the finding (`discharged` or `discharged-but-new-issue`).
- Its `breakItKept` row reads `ruled-out-of-scope`, with `reason`, `ruledBy` and `ruledAt`. The review record lists the finding as a ruling, "ruled out of scope: <reason> (ruled by <who>, <when>)", never as fixed, and the `break-it-kept` decision counts it separately.
- Anything less still requires the test kept: a ruling with no clearing audit, an audit with no ruling, or an unattributed ruling runs the keep check. An `out-of-scope` disposition with no clearing audit runs the keep check too; before, any non-fixed disposition read `not-required`.

### Verify: CI on the exact head can stand in

- A `run-verify` payload may carry `via: "ci-exact-head"` with `ci: {workflow, runId, headSha, conclusion}` and a non-empty `reason` naming why the local verify command cannot run. `result` must be `pass`. A payload with `via` absent or `"local"` folds as before, and `ci` or `reason` without `via: "ci-exact-head"` is refused.
- A malformed claim is refused at the shape guard with a reason starting `ci-verify-shape:`.
- The stand-in must be the project's declared CI workflow (`ciWorkflow` in the project's calibration). With no readable declaration the driver refuses with `ci-verify-workflow-unconfigured` before fetching anything; a claimed `workflow` that is not the declared one is `ci-verify-workflow-mismatch`.
- Before the fold, the driver fetches the run (`gh api repos/{owner}/{repo}/actions/runs/<runId>` in the repository root) and refuses the submit with `ci-verify-run-unreadable` (the head or repository root is unresolved, the fetch failed, or a field is missing), `ci-verify-sha-mismatch` (the run's `head_sha` differs from the claimed `headSha` or from the head the fold verifies, or its `id` differs from `runId`), `ci-verify-workflow-mismatch` (its `name` differs from `workflow` or from the declared `ciWorkflow`) or `ci-verify-conclusion-mismatch` (it is not `completed`, its conclusion differs from the claimed one, or it is not `success`), checked in that order. The refusal is not terminal and the pending step is kept, so a corrected resubmit folds.
- The check sits at the one submit chokepoint, so hand `submit`, the bare-payload `advance` and the durable-seat `advance` all get it. The durable-seat assembly carries `via`, `ci` and `reason`.
- A passing verify fold records the round key `verifyVia`: `{"via": "local", "command"}` for a local run, or the CI evidence with its `reason`. The receipt's disclosures carry a `verify-via-ci (round N): …` line for a CI round, and the review record adds a "Verify in round N: CI workflow … run … on … passed, in place of the local verify command (…)" line to what it checked.

### Review panel: the host model falls back to the session transcript

- The session-start hook now exports two more variables on every start beside `SUPERHEROES_HOST_MODEL`: `SUPERHEROES_SESSION_TRANSCRIPT` (the session transcript's absolute path) and `SUPERHEROES_SESSION_TRANSCRIPT_FROM` (the file's size in bytes at that start). A value the hook cannot vouch for is exported empty. The host-model export is unchanged, including the clear on every start.
- `seat_map.py compose` takes `--session-transcript` and `--session-transcript-from`, which `review-code` passes from those variables. The start event's model wins whenever it names one; only when it names none does compose read the model from the transcript, and `host-model-unknown` fires only when neither names one.
- Only a main-chain assistant turn written at or after the recorded start counts, so a resumed or copied transcript's history, a subagent turn or a `<synthetic>` entry never stands in for the live model.
- The launcher drops all three variables from every child it spawns, so a child session derives its own host model and never inherits a parent's.
- With a Claude host the known `hostFamily` keeps native host seats eligible downstream; maker-family exclusions are unchanged (a `claude` implementation engine still keeps anthropic off the panel). No new receipt key; no consumer owes anything.

### Showrunner: the board duty names the filing rule

- Duty 2 of the showrunner charter (`skills/showrunner/SKILL.md`, "Board hygiene — file and wire") gains one sentence: a new issue files only on the owner's word, at every tier, with the layer sub-issues of a stack the one exception, and the advisor reads `skills/showrunner/reference/owner-decisions.md` § The tiers and the filing rule before filing one. The rule itself is unchanged and still lives in that section; a resumed advisor seat now meets it in the charter it reads.
- No command, result key or file shape changes.

### Wave watch: a superseded park, the relay check, and one answered note ignored by id

- A cloud park no longer fires `lane-terminal` when the same lane has later builder activity in the same comments read: a builder note posted (`created_at`) strictly after the park was posted, whether or not the note is recorded answered, or its progress comment edited (`updated_at`) more than 300 seconds (`PARK_SUPERSESSION_GRACE_SECONDS`) after the park with a phase that reads resumed (no word beginning `park` or `stop`, unless a word begins `resum`). A progress edit seconds after a park, or with a parked or stopped phase, is not a resume. A handback or stop is never superseded, a park at or after the latest activity still fires, and a superseded park does not fall back to an older ending. A builder edits its progress comment before posting a park, and first on resuming with a phase that says it resumed; `note-answered` on the park comment is still how recovery stops reading it as a park.
- `cloud_relay.py check` reads `delivered` when some send of the message's exact text, to the session's name or to `<session name> [<ref>]`, carries `success: true` and no send of this message carries altered text (any altered send reads `relay-text-mismatch`, whatever else succeeded); a failed attempt no longer ends the check early. At the end of the wait it reads `relay-send-unconfirmed` when an exact send still has no result, `relay-send-failed` when every exact send failed, and `relay-silent` when there was none. A header-dropped send (the message's text with its header line removed) reads `relay-text-mismatch` (`headerDropped: true`) at the end of the wait unless an exact send succeeded. Re-running `check` later re-reads the relay's record.
- `--ignore-event LAUNCHID:builder-note:COMMENTID` (a positive decimal id) on `run` and `loop`, or a `(launchId, "builder-note", commentId)` item in `ignore_events`, suppresses that one note on that lane for that invocation. Every other note still fires. Every non-refusal result given a note ignore carries `ignoredNotes`, the sorted comment ids; without one the key is absent. `LAUNCHID:builder-note` with no id is still refused (`ignore-event-invalid`), and `note-answered` is unchanged.

### Cloud readiness: the dependency hook on the launched commit

- Cloud readiness (`lib/cloud_ready.py`) has a seventh condition, `dependencyHook`, placed before `calibration` in `CONDITION_ORDER`. When both fail, the owner is told to bring the hook onto the branch first, because a re-paste cannot finish while the clone lacks the registered hook. Its reason is `dependency-hook`: "The branch this build starts from doesn't carry the dependency hook, or a setup file the build adopts can't be shown unchanged since the hook ran (it changed, or it is a link), so the cloud could build it with out-of-date dependencies."
- With item 19 not exactly `true`, or item 17 empty or unset, nothing changes: the condition is true and git is never read for it.
- With the hook on, the condition is true only when the commit the cloud session starts on carries the hook. The script holds exactly the bytes `cloud_dependency_hook.script_text` writes for the stored commands and inputs (an unset item 18 reads as an empty list), as a regular file. `.claude/settings.json` is a regular file whose JSON registers the hook command as an enabled startup `SessionStart` command hook, by the same rule the script's record mode applies; `disableAllHooks: true` fails it.
- The launch checks `baseCommit`, the commit the session starts on, never `adoptsHead`: an adopted head is checked out only at builder intake, after the start-of-session hook ran. For an adoption, every setup input listed in item 18 must also be identical at `baseCommit` and `adoptsHead`. A commit, file or entry that cannot be read is not ready.
- `cloud_ready.readiness` gains the keywords `commit` (the commit the session starts on; the checkout's `HEAD` when None) and `adopted` (the adopted head). `launch_place.route` passes `premise["baseCommit"]` and `premise["adoptsHead"]` when it calls the real readiness; an injected `readiness_fn` is called as before.
- `cloud_dependency_hook.branch_gap(repo_root, commit, commands, inputs, adopted=None)` returns None or one of `commit-unreadable`, `script-missing`, `script-differs`, `settings-not-registered`, `adopted-inputs-differ` and `adopted-input-not-a-file`; a listed input that is a symlink, or sits under a symlinked folder, returns the last one, and its remedy is to point both the setup command and item 18 at the regular file itself, with no link in between. `cloud_setup_text.branch_hook_gap(cwd, root=None, commit=None, adopted=None)` is the reader readiness calls; it returns None without reading git when the hook is off.
- The `Still on your machine` line re-reads the condition on the checkout's `HEAD`, and for an adoption also compares the listed inputs at `HEAD` with the adopted head, so it clears once the hook, and any adopted dependency change, is on the checked-out branch. The input files stay out of the setup stamp, so a changed lockfile still asks for no re-paste.
- The generated script reads its arguments and `CLAUDE_CODE_REMOTE` with defaults, so an inherited `nounset` (`SHELLOPTS=nounset` or `set -u` in a parent shell) no longer ends it with an unbound-variable error. The script's bytes change, so a project with the dependency hook on rewrites it by setting configure's item 17, 18 or 19 again (any set re-syncs the hook files), then commits and pushes it. Until the branch a cloud build starts from carries the rewritten script, cloud readiness reads `dependency-hook` for that launch, because the branch check compares the script's exact bytes.

### Cloud setup: the plugin pin hook

- A project can commit the plugin pin hook (`lib/cloud_plugin_pin.py`, verbs `write`, `remove` and `status`): a start-of-session script, its settings entry and a pin file naming one plugin commit. The cloud check and readiness then read the plugin the cloud runs from the pin, and a release reaches cloud builds by a new pin commit. A project without the hook keeps every output it had.
- `cloud_check.report` carries an optional `pluginCommit`: the 40-hex commit of the plugin directory the session runs, or None when that directory is not a git checkout or git does not answer. A report that lacks the field is still read.
- `cloud_check.judge` results gain `pinMatches` (None for a project without the hook) and the failed-parts list gains `pin`. With the hook valid, `pin` replaces `version`: it fails unless the report's `pluginCommit` equals the pin's commit and the pin's version is this machine's. With the hook broken, `pin` fails and `pinMatches` is false.
- `cloud_ready.readiness` gains the condition `pluginPin`, placed after `version` in `CONDITION_ORDER`, with the reason `plugin-pin`, and a `pluginPin` result key holding `state` (`absent`, `valid` or `broken`; None where the reader returned before reading it), `reason` and `version`. The pin is read on the commit the cloud session starts on. A version the cloud reported keeps precedence over the pin. With nothing reported, a valid pin makes `version` true and `cloudVersion` the pin's version, and `pluginPin` is true only when that version is this machine's; a broken pin, or one that cannot be read, makes `pluginPin` false. A failed check's `pin` part forces `pluginPin` false.
- `launch_place.REASONS` gains `plugin-pin`, and the launch report and the `Still on your machine` line render it; the line clears once readiness reads `pluginPin` true.
- `cloud_setup_text.compose` results gain `pluginPin` (true when the hook is valid) and refuse a broken hook as `plugin-pin-broken`; an unreadable plugin part is refused as `plugin-inventory-unreadable`. With the hook valid, `stamped_files` gains `setup-steps` (the setup text's fixed install and fetch steps, with the plugin source, commit and subdirectory replaced by placeholders) and `setup-plugin-inventory` (each skill's frontmatter, each agent file and the plugin's hooks file), and the setup text writes a stamp even with no calibration files and no setup commands. A release that changes neither entry leaves the stamp unchanged.

### Configure: the hook offer saves the detected inputs on either answer

- configure's cloud setup sitting (`skills/configure/reference/set-up.md` § 6, the dependency hook offer) and its item 19 tune row (`skills/configure/reference/view-and-tune.md`) save the offer's detected `inputs` as item 18 whether the owner accepts or declines the hook. Before, only a yes saved them, so a decline left item 18 unset and the input files out of the stamp, though the offer says a change to them makes the cloud check ask for a re-paste. Accepting is unchanged. No code or result shape changed.

### PR sheets: a PR-tied decision rides its PR's sheet

- `lib/pr_sheet.py build` takes a new optional input key, `collectorItems`: a list of `{number, title, why, context, options, ifLeft, recommendation}`, all required. `number` is the collector item's number (an integer, 1 or more, unique), `options` is a list of at least 1 option whose ids are `a`, `b`, `c` in order (`"none"` and an empty list are refused), and `recommendation` is `{text, reason, optionId}` with `optionId` required. Each entry is built as one option card after the `items` cards, so the merge verdict covers it like any other card. The sheet's data shape is unchanged.
- `build` now refuses a card that has no options and whose shown text (question, context blocks, recommendation) sends the owner to a list item by number: "decision item 1435" (also "collector item", "list item"), "item 1435 on your list" (also in or from, the list or the collector), and "collector" followed by a hash and the number (also "collector number 1435", "collector entry 1435"). The scan is best effort. A card with its own options is never refused for mentioning a number. The problem names the card's input location, `leftovers <key>`, `items <id>` or `closesSpec`.
- `theme/sheet-words.json` gains three `pr` words, `collectorKind`, `collectorOption` and `collectorRecommendation`, after `closureReceipt`.
- `skills/showrunner/reference/owner-decisions.md` § Delivery mechanics and `theme/review-template.md` § The items now say that a PR-tied collector item is a `collectorItems` card with the per-item spine and its collector number, never only in the chat and never inside a "What you're accepting" card. The recap gets a bare-line rule: a recap, morning or reminder line that names a decision carries its one-line context, never only its number and the recommended letter.

### Review record: CI reads each check's latest run

- A check run that a newer run of the same check superseded no longer reads red. A check is the same name, app, workflow, event, head branch and pull request (two pull requests sharing one head commit never replace each other's checks); a workflow that re-runs on one commit (a cancelled run, then a rerun) leaves its older check runs listed, and only the newest run of each check is read. A check whose newest run is cancelled still reads red, and a different check's success never covers a failed one.
- A check run whose identity cannot be established is not reduced: one with no name, id or app, or a GitHub Actions run whose suite maps to no workflow run on the commit. It is read as it is, so a failure on it still reads red.
- The reduction applies to the whole paged check list, so a superseded run on one page and its replacement on another resolve the same way.

### Cloud cleanup: a stack launched on its parent issue cleans up as one lane

- When a merged or closed PR's linked issues hold no cloud lane, `cloud_cleanup.py plan` reads each linked issue's parent issue and looks for the lane there (`--launch-id` naming a lane on a parent issue is accepted the same way). A parent in another repository is not a parent. A parent link that cannot be read, or is not an issue address, refuses `issue-unreadable` and nothing is sent or deleted; `no-cloud-lane`, `lane-mismatch` and `lane-ambiguous` keep their meanings.
- A plan carries `viaParent: true` when its lane came from a parent issue, and also when the PR links the lane's issue together with one of that issue's sub-issues; the key is absent for any other lane found on a linked issue.
- The archive request goes once per lane across all its layers. A later layer's plan carries the request recorded on an earlier layer (its `request.pr` names that layer), with `archiveText: null` and `alreadyDelivered: true` once delivered, and `record ... --outcome pending` on another layer refuses `request-in-progress`, `request-uncertain` or `request-delivered` while the lane's request is held.
- A `pending` or `uncertain` request is settled with `record --pr <the request's pr>`. The `branch` step is unchanged: it deletes only the PR's own head branch, for each layer.
- The archive request for a stack lane waits until every sub-issue of the lane's issue is closed. Until then the plan carries `archiveText: null` and `archiveHeld`: `stack-open` with `openLayers` (the open sub-issue numbers), or `stack-unreadable` when the sub-issues could not be read or there are none, and a `stack-unreadable` hold is retried by re-running `plan` later. `record ... --outcome pending` then refuses `archive-held`, and a hold never refuses the plan: `branch` still deletes each layer's own branch. The plan of the last layer to close carries the archive text. A PR that links both its sub-issue and the lane's parent issue counts as a layer of the stack (`viaParent: true`) and follows the same rules; a PR that links one issue, or several none of which is a sub-issue of the lane's issue, behaves as before. When a PR's other linked issues cannot be read, the plan never refuses: its archive is held only while the lane's issue has a sub-issue that is not closed, or while its sub-issues cannot be read, and its branch step runs.

### Break-it tests: a JavaScript test reaches the installed dependencies

- A break-it test runs in a copy that holds the tracked files plus a symlink to the reviewed checkout's installed `node_modules` (`DEPENDENCY_DIRS` in `lib/break_it.py`), so an `npm test -- <file>` or `npx vitest run <file>` test resolves the project's dependencies. A head that tracks its own `node_modules` keeps it; nothing replaces it.
- No tracked file of the reviewed checkout is written. A test may write untracked cache files inside the linked directory, such as vite's `node_modules/.vite-temp`; those land in the reviewed checkout's dependency tree. A block path under `node_modules/` is refused `path-escapes`.
- A run whose program is `npm`, `npx`, `pnpm` or `yarn`, whose copy's `package.json` declares dependencies, and whose reviewed checkout has no installed `node_modules`, is recorded not-run (`module-not-found`) and launches nothing, so it never reads `passed` or `failed`. Any other run without `node_modules` runs as written and is read by the run-time setup-failure signature.
- A `node_modules` with a package that links back into the reviewed checkout's tracked files (a workspace or `file:` package) is never linked: the run is recorded not-run (`dependency-link-unsafe`). A link or scan that fails is recorded not-run (`dependency-link-failed`).
- A review seat's sanitized-view notice says the view holds tracked files only, with no installed dependencies, and that the review loop's break-it runner runs JavaScript tests itself.

### Dispatch: a continuation counts an earlier attempt's delivered items

- `dispatch-write` and the native `open` take an optional `--items-base-sha <the order's original base>`. It is journaled as `itemsBaseSha` in the `run-opened` record, only when given.
- The declared-item check (`--expect-item`, `--expect-items-file`) diffs against `itemsBaseSha` when the record has one, and against the attempt's `baseSha` otherwise, so an item an earlier attempt committed counts as delivered and an item no attempt delivered still reads missing.
- The flag is refused at open, with nothing opened, as `items-base-sha-invalid` (not a full lowercase commit id) or `items-base-sha-not-ancestor` (it does not resolve, or it is not an ancestor of the attempt's base); `dispatch-write` also refuses `items-base-sha-mismatch` when a continuation of an opened run passes a different one. Without the flag nothing changes.

## 0.45.0

### Before you upgrade

Check these in a consuming project when it adopts 0.45.0. Each step names the note it comes from.

- **After switching.** **Pass `--landing-dir <the order's landing directory>` on a review fixer's `dispatch-write` on the claude engine.** A run opened before the upgrade continues without it. See [Dispatch: the claude write fixer lands its own payload](#dispatch-the-claude-write-fixer-lands-its-own-payload).
- **Before switching.** **Finish every `dispatch-write` run in flight.** A write run opened before the upgrade and admitted after it forfeits `native-schema-unreadable`, because the declared write schema gained `refusals`. See [Orders: a refused or denied command is a stop](#orders-a-refused-or-denied-command-is-a-stop).
- **Before switching.** **Finish or restart every review session in flight.** A review opened before the upgrade restarts once: its first driver command answers `session-from-earlier-version`, and Setup runs again into a fresh session folder. See [Review: the post-fix diff comes from git](#review-the-post-fix-diff-comes-from-git).
- **After switching.** **Nothing is owed for an existing PR or stack sheet input.** An advisor that wants to keep a craft finding off the owner's sheet now gives it a `craftDeterminations` entry in place of a `leftovers` entry. See [PR sheet: craft determinations and the Decided for you list](#pr-sheet-craft-determinations-and-the-decided-for-you-list).
- **After switching.** **Review seats now get the project's `CLAUDE.md` by absolute path.** A project that pastes `CLAUDE.md` into a review seat's prompt by hand, as a stopgap, can drop the paste. See [Review seats: CLAUDE.md by absolute path](#review-seats-claudemd-by-absolute-path).
- **After switching.** **A project names its CI workflow through configure (item 16, `ciWorkflow`).** Until it does, a review record reads CI green only when at least one GitHub Actions run on the final commit succeeded and no run on it is unfinished. A project whose CI is not GitHub Actions never reads CI `green` on a review record (it reads `none` once its checks finish clean), and naming a workflow in `ciWorkflow` cannot change that. See [Review record: CI green needs the project's CI workflow](#review-record-ci-green-needs-the-projects-ci-workflow).
- **After switching.** **Advisors trim PR and stack sheets by the "judge before you build" rule; nothing is owed for existing sheets.** See [PR sheet: judge before you build](#pr-sheet-judge-before-you-build).
- **After switching.** **Pass `--size-base-ref <base branch>` on every new implementer `dispatch-write` run.** A run opened before the upgrade continues with the flags it opened with: adding the ref to its continuation refuses `size-inputs-mismatch`. Without the flag, a build that merges its base branch in mid-build still reads that branch's lines as its own and can read its tripwire crossed when it is not. See [Dispatch: the size fold counts from the merge base](#dispatch-the-size-fold-counts-from-the-merge-base).
- **After switching.** **Nothing is owed for a check that could not run.** A caller that reads break-it `failed` exit codes or verifier drops sees fewer of them. See [Review: a check that could not run never dismisses a finding](#review-a-check-that-could-not-run-never-dismisses-a-finding).
- **After switching.** **A PR body no longer carries an owner-run database or Keychain command block.** Such a block goes in a committed file on the branch and the body tells the owner to run the file (`bash <path>`) rather than paste its lines; `vet_slot.py handback` refuses a shell block that names a database tool or a Keychain read otherwise. See [Handback: owner-run commands live in a file](#handback-owner-run-commands-live-in-a-file).
- **After switching.** **A project whose cloud builds need its own setup commands lists them through configure (item 17, `cloudSetupCommands`), then writes and pastes new setup text.** A step added by hand under the setup text's marker line is lost the next time setup text is pasted, and a project with no list gets the same setup text as before. See [Cloud setup text: project setup commands](#cloud-setup-text-project-setup-commands).
- **After switching.** **A project that lists setup commands has the files they depend on (item 18, `cloudSetupInputs`) in the setup text's stamp, so changing a lockfile makes the cloud check report the setup text out of date; write and paste new setup text.** A project that already lists commands has no item 18 until it sets one or lists commands again after clearing them, so its stamp is unchanged until then. See [Cloud setup text: setup inputs join the stamp](#cloud-setup-text-setup-inputs-join-the-stamp).
- **After switching.** **A project that lists setup commands can add the dependency hook (item 19, `cloudDependencyHook`) through configure, then commits and pushes the two files it writes and writes and pastes new setup text.** Turning the hook on or off changes the stamp, so the cloud check reports the setup text out of date until new setup text is pasted. A project that does not opt in has the same stamp and setup text as before. See [Cloud setup text: the dependency hook](#cloud-setup-text-the-dependency-hook).
- **After switching.** **Nothing is owed.** An attended session that runs subagents now gets its automatic checkpoint at the next idle measurement above the trigger, where a subagent's turn used to hold it off. See [Checkpoint: a subagent's turn never holds the automatic checkpoint](#checkpoint-a-subagents-turn-never-holds-the-automatic-checkpoint).
- **After switching.** **Nothing is owed.** A launch whose premise adopts a branch (`adoptsBranch`, `adoptsHead`) now refuses before launch when the adopted head does not descend from `baseCommit`; bring the adopted branch current with its base and launch again. See [Launcher: an adoption whose head is not on its base is refused before launch](#launcher-an-adoption-whose-head-is-not-on-its-base-is-refused-before-launch).
- **After switching.** **Nothing is owed.** A review orchestrator records its rulings on a round's findings before the `next` call that emits the fixer order. See [Review: rulings land before the fixer order](#review-rulings-land-before-the-fixer-order).
- **After switching.** **Paste new setup text and say "check again" in each project with cloud builds, as after any upgrade.** The check fails a cloud session where git resolves no commit identity, and the `git-identity` launch ruling reads `git var`, so a builder on an environment that sets only the `GIT_AUTHOR_*`/`GIT_COMMITTER_*` variables does not park. See [Cloud check: a commit identity](#cloud-check-a-commit-identity).
- **After switching.** **Nothing is owed.** A cloud builder keeps a progress comment on its issue, and the wave watch reads it before calling a quiet cloud lane stale. See [Wave watch: a cloud builder's progress comment](#wave-watch-a-cloud-builders-progress-comment).

### Wave watch: a cloud builder's progress comment

- A cloud builder keeps one progress comment on its issue and edits it in place. Its first line is `Builder progress (cloud build).` (`PROGRESS_HEADER` in `lib/cloud_builder.py`), then `Phase:`, `Now running:`, `Started:`, `Expected: <N> minutes` and, when there is lost work, `Lost work:`. `cloud_builder.py progress` composes the text and `cloud_builder.py edit` replaces an existing comment's body.
- The wave watch reads that comment from the issue comments it already reads, with no extra request. When a started cloud lane has one (created at or after the lane's start; the most recently edited wins), the comment alone decides `lane-stale`: stale when its last edit is older than its stated expected time plus `LIVENESS_QUIET_WINDOW_SECONDS`, or dated in the future. An expected time over 240 minutes counts as 240, and a missing or malformed one counts as zero.
- A lane with no progress comment keeps the activity rule unchanged. A `lane-stale` entry decided by the comment carries `progressAgeSeconds`, `progressExpectedSeconds` and `phase` in place of `activityAgeSeconds`; a `cloudLanes` entry carries the same three keys when a progress comment was read.
- The first check on a quiet cloud lane is a relayed status ping: a message asking the builder to update its progress comment. The advisor starts a helper session to read the lane only after about 15 minutes with no answer. See `skills/showrunner/reference/wave-watch.md` and `skills/workhorse/reference/cloud.md`.

### Orders: a refused or denied command is a stop

- A command that a permission denial, a hook refusal, a sandbox refusal or the harness's own safety checks stopped, or one held for an approval nobody answers, is a stop for the agent that met it, and the agent reports it instead of retrying it in another form. The rule and the shape of a refusals entry have one home, `lib/command_refusals.py`; no order keeps a copy.
- Four orders carry the rule: the fixer order (both branches), every `dispatch-write` prompt, the native preamble, and `agents/implementer.md`.
- Four result channels accept a `refusals` list and refuse a malformed one: the host-seat fixer payload (optional), the native write result schema (required, may be empty), the foreground report grade, and the native `result.json` (optional). On `dispatch-write` a blank string forfeits `native-result-refusals-invalid`, and a shape or enum fault forfeits `native-result-schema-invalid`. A valid list rides on the terminal `dispatch-write` result and on every native `close` result, forfeits included.
- Refusals are shown in two places: the review record's `commandRefusals` (each entry tagged with its round, with a "Refusals met" line in the summary; absent when there are none) and a refusals column in the build record's dispatch provenance. `commandRefusals` is separate from the record's `refused`, which lists findings the loop did not take in.
- At vet, the advisor reads each refusal and names as a finding any refusal followed by the same act in another form. The vet receipt's triggered-fields table has the row.
- The worktree guard was not taught more spellings of a delete. A list of spellings never closes, so the stop rule is carried by the orders instead.

### Review: rulings land before the fixer order

- `skills/review-code/SKILL.md` (the loop's step 3) and `reference/round-driver.md` § Owner and advisor rulings now tell the orchestrator to record every `rule` on a round's folded findings before its next `next` call, which emits the fixer order. A ruling recorded after the order is out reached only the next order, so the fixer built the old direction once and the next round reworked it.
- No driver change: a late ruling is still accepted and carried into the next order, as the backstop.

### Dispatch: the claude write fixer lands its own payload

- `engine_dispatch.py dispatch-write` takes `--landing-dir`, one review landing directory (`<session>/round-<N>/landing/<phase>`). The claude write child's file tools are confined to the working directory, so a host-seat fixer could not write its payload into the session folder outside it; the flag grants that one directory and nothing else.
- The open refuses `engine-config:sandbox-landing-dir-invalid` for a directory that is not an absolute, glob-free, existing landing-layout directory, and `engine-config:sandbox-landing-dir-denied` for one that overlaps a path the sandbox denies. A continuation that names a different directory refuses `engine-config:sandbox-landing-dir-mismatch`. A run opened without the flag is unchanged, and other engines ignore it.

### Checkpoint: a subagent's turn never holds the automatic checkpoint

- A subagent's `turn.start`, a background agent's especially, left the session marked busy after the main turn ended, so the automatic checkpoint never fired in an attended session that ran subagents, until Claude Code compacted the session itself without fresh notes.
- Only the main turn now marks the session busy or binds the checkpoint turn. The checkpoint fires at the next idle measurement above the trigger whatever subagents are running. Headless builder sessions are unchanged.

### Launcher: an adoption whose head is not on its base is refused before launch

- A premise that adopted a branch whose head was not on its `baseCommit` launched, spent a lane, and only then failed at the cloud intake with `adopted-head-not-on-base`.
- `launcher.py launch` now refuses it first, with `premise-adopts-head-not-on-base`, before any lane, worktree, cloud command or child exists, for cloud and local launches alike. The result carries `ancestry` (`not-descendant`, or `undecidable` when the adopted head is not present in the launching checkout, the checkout is shallow, or git could not answer) and a `remedy` that names the fix; a layer above the bottom is told to bring the adopted branch current with the layer below.
- The cloud intake's `adopted-head-not-on-base` is unchanged and stays as the second line. `compose` and `preflight` do not run the check.

### PR sheet: judge before you build

- `theme/review-template.md` § The items gains the rule: before building a sheet, the advisor reads the project's Canon, settles a leftover as a `craftDetermination` in place of a card only on one of three grounds (another card on the same sheet carries its consequence; a fix in another layer of the same stack, named in the ground, removed it; a Canon entry, cited by id, answers it), keeps doubt as a card, cites a Canon-covered acceptance once in the `summary` in place of an item, puts up an item only for a call that passes Test 2 and names its ground, and folds disclosures with no choice into one item with a single Accept (not a call, so the item bar does not apply). `skills/showrunner/reference/owner-decisions.md` § Delivery mechanics points to it. § Decided for you and the vet receipt's row "No leftover skipped the owner's review" name the same three grounds, so an entry on one of them no longer holds the vet.
- A finding carried from an earlier review record across several later reviews now carries ` (carried from the earlier review record)` once. Before, the suffix repeated once per carry. A reason already written with the suffix repeated keeps it; later carries add no more.

### Review: the post-fix diff comes from git

- The driver derives the post-fix diff itself, from `git diff <pinned baseRef>...<fix-fold head>`. A `headDiff` or `headDiffPath` a fixer submits is a cross-check against that derivation, and submitting none is allowed.
- A supplied diff that differs from git's (line endings aside) stops the round with `head-diff-mismatch`. Git unable to read the head beside a supplied diff stops it with `head-diff-unverifiable`. A `headDiffPath` that cannot be read is recorded as `supplied-unreadable` and git governs on a hand `submit`; on the durable-record path `record-result` refuses `head-diff-unreadable` at record time, and the remedy is to omit the optional `headDiffPath` or replace it with a readable absolute path, then record again.
- Each round and its receipt row gain `headDiffCheck` (`match`, `mismatch`, `none-supplied`, `supplied-unreadable`, `unverifiable` or `no-repository`), and `headDiffSource` reads `git` whenever the driver derived the diff.
- A fix round with no supplied diff audits its fixes instead of running a wider panel.

### PR sheet: craft determinations and the Decided for you list

- A PR or stack sheet input takes the optional key `craftDeterminations`. A key names a left-for-owner finding the way a `leftovers` key does, and a value is `{ground, reason}`, both non-empty strings. The shape is in the docstring of `lib/pr_sheet.py`.
- A sheet takes the optional field `prSheet.decidedForYou`, one entry for each determination. An entry is no card, and the page lists it below the cards with one control, **Make this mine**. A sheet with no determinations is unchanged byte for byte.
- `pr_sheet.py build` refuses a determination with no ground, a key that names no left-for-owner finding or more than one, and a finding that has both a `leftovers` entry and a determination.
- A carried sheet keeps the earlier sheet's entries. `build` refuses a carry that adds a determination, changes one, or turns one back into a `leftovers` card. Make each of those changes on an unsigned republish.
- **Make this mine** stores an ordinary answer at `answers/<entry id>`. Any document stored there other than a well-formed null answer counts as taken back. While an entry is taken back, Merge is locked and a held Merge is cleared, and `pr_state` reads the PR as `needs-you`. A saved take-back beats a saved Merge after "done".

### Review seats: CLAUDE.md by absolute path

- The panel, verifier, synthesis, gap-sweep, audit and scoped-finder orders name the project's `CLAUDE.md` through the new placeholder `CLAUDE_MD_PATH`: the absolute path into the live checkout when the project has a `CLAUDE.md` at its root, or `(this project has no CLAUDE.md at <repo root>)` when it has none. Before, they named it by the bare relative path `CLAUDE.md`, which the sanitized view strips, so external-engine seats rarely read it.
- The sanitized view's notice no longer says only that stripped config's absence is not a finding: it adds that a `CLAUDE.md` or calibration file the instructions name by an absolute path sits outside the view and is readable there, and that such a path is never listed in the investigated array.
- The fixer order is unchanged; it runs in the live checkout, where the relative path opens.

### Review records: an owner ruling counts on an organisation-owned repository

- An `ownerRulings` entry no longer needs its comment to read `author_association: OWNER`. On an organisation-owned repository the owner's own comments read `MEMBER`, so every chat ruling a finding cited stayed a card with the reason `the ruling's comment is not the owner's`, and the owner was asked again. That reason is gone.
- The ruling still counts only when its link is a comment permalink in the PR's own repository, the comment read is that comment on that issue, its body is a standard chat-ruling record, and the words sit in its quoted block. A chat-ruling record posted by any account counts; the vet reads the link.

### Dispatch: the size fold counts from the merge base

- `engine_dispatch.py dispatch-write` takes a new optional flag, `--size-base-ref <ref>`, the branch the build merges from. With it, the fold counts from the newer of `--size-base` and the merge base of `HEAD` and that ref, so a mid-build merge of the base branch adds nothing to `sizeTripwire.tripwireCount`; a ref older than `--size-base` never moves the count back past it.
- A run opened with the flag journals `baseRef` in `sizeTripwireInputs`, and its `sizeTripwire` gains `baseRef` and `countedFrom` (the commit the count ran from). A continuation that passes a different ref refuses `size-inputs-mismatch`.
- `--size-base-ref` without `--size-base` and `--size-line` refuses `size-inputs-incomplete`; a ref that is not a commit refuses `size-base-unresolvable`, as an unresolvable `--size-base` already did. A ref that stops resolving by fold time folds `status: "indeterminate"` with `reason: "size-base-unresolvable"`. A ref that already contains any of the build's own commits (the build's own branch, its pushed `origin/<branch>` even one push behind, `HEAD`, or a base branch that merged one of the build's commits), meaning its merge base with `HEAD` has the oldest commit of `git rev-list --first-parent --reverse <base>..HEAD` in its history, folds `status: "indeterminate"` with `reason: "size-base-ref-contains-head"`, never a short count. A fast-forward of the base branch into a build with no commits of its own reads the same way.
- Without the flag nothing changes.

### Review: a check that could not run never dismisses a finding

- A break-it run whose output shows a missing command or module reads `not-run`, never `failed` or `passed`, at any exit code. The reason `module-not-found` is new, and `command-not-found` now also covers a run that exits 127 or prints `command not found`, even when the signature was printed early in a long output.
- `verification.apply_verdicts` returns a new `notExecuted` list, and the round `verify` record carries it. A REFUTED whose reason or evidence shows a check that did not execute is kept as an unverified PLAUSIBLE finding, not dropped.
- New decision kind `verifier-not-executed`, recorded once per kept finding.

### Review records name a grounding seat the loop did not run

- A review record for an auto-fix loop review whose seat map composes the grounding seat now lists it under `seatsNotRun` as `{name, reason: "no-loop-phase", why}`. Before, the record left it out. A record with no such seat has no `seatsNotRun` key.
- The entry does not park the PR, does not make the record read not reviewed, and does not hold it at vet. The vet reads the PR body's claims against the diff by hand and says so in its receipt.
- A hand-written account of a loop review should carry `notRunReason: "no-loop-phase"` on its `grounding-seat` row (planned, not run, no run directory, no commit). The writer refuses the field anywhere else.

### Handback: owner-run commands live in a file

- `vet_slot.py handback` has a new refusal token, `owner-command-in-body`. It refuses a body that holds a fenced `bash`, `sh`, `zsh`, `shell`, `console`, `shell-session`, `sh-session`, `shellsession`, `terminal`, `shell-script`, `ksh`, `fish`, plain-text (`text`, `txt` or `plaintext`) or no-language block, nested in a list or a blockquote too, whose code names `mongosh`, `mongo`, `mongodump`, `mongorestore`, `psql`, `pg_dump`, `pg_restore`, `mysql`, `mysqldump`, `redis-cli` or `sqlite3`, or names `security find-generic-password` or `security find-internet-password`. The refusal names the block.
- These pass: other fences, inline code, a shell comment (unless it holds a `$(…)` or backtick substitution), and a block wholly inside an HTML comment.
- A shell block that only mentions a tool, such as `pytest -k psql`, `brew install mongosh` or `echo mongosh`, is refused too. Move it into the file or reword it. The check reads what a block names, not how it is run, and over-refusing is the accepted direction.
- The body tells the owner to run the file (`bash <path>`) rather than paste its lines, because a pasted block can run differently in the owner's shell.
- `write` and `check` are unchanged.
- Known residual: a tool reached only through an alias, a function or a variable (`$DB`) passes. The review panel and the vet remain the backstop.

### Review record: CI green needs the project's CI workflow

- The record's `ci` field has two new keys: `workflow` (the declared CI workflow, or `null`) and `read` (one line saying how the state was reached).
- `ci_state` reads `none` where it read `green` from third-party statuses alone, and takes the workflow runs and the declaration as two more arguments.
- `_check_data` returns three parts: the check runs, the combined status and the workflow runs.
- Configuration item 16, `ciWorkflow`, holds the name of the project's CI workflow.
- With no workflow declared, an unfinished workflow run on the commit reads `pending`, and only workflow runs whose `head_sha` is the commit count; `_check_data` keeps only workflow runs whose `head_sha` is the commit read.

### Cloud setup text: project setup commands

- Configuration item 17, `cloudSetupCommands`, holds an ordered list of one-line shell commands. Its refusals on `set` are `setup-commands-not-a-list`, `setup-command-empty`, `setup-command-multi-line` and `setup-command-secret-shaped`. `[]` clears it.
- `setup-command-secret-shaped` is the setup text's own secret scan and no stricter rule: an entry is refused exactly when that scan refuses it. A credential never goes in a listed command; put it in the cloud environment's variables and reference it as `$NAME`. The scan catches obvious pastes and is not a guarantee.
- With the list unset, the setup text, its stamp and every result key are what they were before.
- With the list stored as `[]`, the stamp and every result key are what they were before, and the setup text removes `cloud-setup-stamp` (it already did so when it places calibration files), so a stamp an earlier list left does not survive a re-paste.
- With a list, the setup text runs each command once, in order, in the project's clone, after every other step and before the marker line. It logs `setup command <n> ok` or `setup command <n> FAILED`, and the first failure skips the rest.
- The stamp covers the list under the key `setup-commands`, in both storage modes, so a changed list reads as out of date until new setup text is pasted.
- A project that keeps its calibration in the repository and lists commands now gets a stamp, and its setup text logs `calibration: 0 of 0 files written` when it writes it.
- The compose result's `calibration` gains `setupCommands` (the number of commands) when the list is not empty, and has no such key otherwise.
- `compose` refuses `setup-commands-malformed` when the stored value is not a valid list, and `setup-commands-unreadable` when the project's calibration cannot be read for it.
- The setup message (`cloud_check.py setup-text`) no longer tells the owner to add steps by hand under the marker line; it points to item 17.

### Cloud setup text: setup inputs join the stamp

- Configuration item 18, `cloudSetupInputs`, holds a list of repository-relative file paths the setup commands depend on. Its refusals on `set` are `malformed-value` (the value is not a list) and `setup-input-unsafe-path` (an entry is not a plain repository-relative path). `[]` stores an empty list.
- Turning item 19 on, or setting item 17 or 18 while it is on, refuses `setup-input-secret-shaped` when a stored item 18 entry is shaped like a secret (the setup text's own scan), so no hook file carries it. When a set fails after the hook files changed (a refused sync, a failed config write or read-back), the hook files are reconciled to the stored items 17, 18 and 19, never to bytes saved before the set, so a failed set cannot undo another set's stored update; stored commands or inputs a hook-writing sync would refuse get the hook turned off (files removed) instead. The result names it under `dependencyHookResynced`, `dependencyHookResyncFailed` and `dependencyHookRemovedInvalid`.
- Setting item 17 to a non-empty list fills item 18 when item 18 was never stored. The fill is the files directly in the repository root whose names are in the plugin's lockfile list or match `requirements*.txt`, sorted, and the `set` result gains `inputsFilled` with them. It is `[]` when the root holds none, and it never overwrites a stored list, including a stored `[]`. A detected name item 18 would refuse (such as `requirements dev.txt`) is left out of the list. If the fill's write or read-back fails, item 17 stays stored, the result gains `inputsFillFailed` with the reason instead of `inputsFilled`, and item 18 stays unset. When the repository root cannot be resolved (git failing) the fill is skipped, item 17 stays stored, and the result carries `inputsFillFailed: "repo-root-unavailable"` with no `inputsFilled`. When the root resolves but is not itself a git checkout (a configured plain directory), the fill is skipped the same way and the result carries `inputsFillFailed: "not-a-git-checkout"`.
- A project with setup commands and a stored item 18 gets stamp keys `setup-inputs` (the list), `setup-input/<path>` (each listed file's bytes) and `setup-input-missing/<path>` (a listed path that does not exist), so a changed list, a changed file or a deleted file reads as out of date until new setup text is pasted.
- `compose` refuses `setup-inputs-malformed` when the stored list fails validation, and `setup-inputs-unreadable` when a listed path exists but is not a readable regular file, when the repository root cannot be found, or when the project's calibration cannot be read for item 18.
- A project with no setup commands has the same stamp and setup text whatever item 18 holds, and item 18 is not read.
- A project that already lists setup commands has no item 18 until it sets one or lists commands again after clearing them, so its stamp is unchanged until then.

### Cloud setup text: the dependency hook

- Configuration item 19, `cloudDependencyHook`, holds `true` or `false`; only an exact `true` turns the hook on. Item 19 is read only when item 17 lists commands.
- With item 19 `true` and at least one command in item 17, configure writes `.claude/settings.json` with one `SessionStart` entry (a `command` hook with a 600-second timeout) and the script `.claude/hooks/superheroes-cloud-dependencies.sh` (new). Other entries in the settings file are left as they are. Setting item 19 `false`, or clearing item 17, removes the entry (and the settings file when nothing else is in it) and the script. A change to item 17 or 18 while the hook is on rewrites the script. A script left behind by an earlier opt-in is removed by the next set of item 17, 18 or 19.
- The `set` result gains `dependencyHook` (`action`, `reason`, `changed`: the repository-relative paths written or removed) when the hook files were synced. The owner commits and pushes the files, because a cloud session starts from the pushed repository.
- The script keeps a hash of the command list and each listed input's size and bytes in `superheroes-cloud-setup-hash` under the clone's `.git`, and its log in `superheroes-cloud-setup.log` there; neither is in the working tree.
- In a cloud session (`CLAUDE_CODE_REMOTE=true`) the script computes the hash, ends at once when it equals the recorded one, and otherwise runs the commands in order with their output in the log, recording the hash after the last one succeeds. A failed command prints one line and the script ends with exit 0, so the next session tries again. The script never fails the session. Outside a cloud session it does nothing.
- `--record <fingerprint>` is the script's record mode: it records the current hash without running the commands. It works without `CLAUDE_CODE_REMOTE`, because the setup script may run without it. It exits 2 with one line, and records nothing, when the fingerprint is not the one the script was written for, when it cannot name its state file, has no sha256 tool or cannot read an input, or when the state file cannot be written. Every other path exits 0.
- With the hook on, the setup text ends the commands step with a record step that runs only when every command succeeded: it runs the clone's script in record mode with the fingerprint of the commands and inputs and logs `dependency hook recorded` or `dependency hook record FAILED`, or logs `dependency hook not in the clone: commit and push it` when the clone has no script. A missing script or a failed record withholds the stamp and ends the setup non-zero, so the hook files must be committed and pushed before the setup text is pasted, or the setup does not finish.
- With the hook on, the setup text does not carry the check that compares each listed input in the clone with what the text was written for, because the inputs are not in the stamp and the hook reconciles them at session start.
- Stamp exception: the files item 18 lists join the stamp exactly when item 17 is a non-empty list, item 18 is stored and item 19 is not `true`. With the hook on, changing a listed file leaves the stamp and the setup text unchanged. Turning item 19 on or off changes the stamp. With no setup commands, items 18 and 19 change nothing.
- The compose result's `calibration` gains `dependencyHook: true` when the hook is on, and has no such key otherwise.
- `cloud_dependency_hook.py offer --cwd .` prints the question configure asks before the hook is added (`action`, `message`, `commands`, `inputs`, `inputsSource`: `stored` or `detected`). It exits 1 with a refusal on stderr: `no-setup-commands` when item 17 lists none, and also `repo-root-unavailable` and `setup-inputs-malformed`.
- `set` refuses item 17, 18 or 19 with `dependency-hook-unwritable` and a `detail` (`repo-root-unavailable`, `settings-unreadable`, `hook-files-unwritable`, `invalid-arguments`, `settings-hooks-disabled` for `disableAllHooks: true` in `.claude/settings.json`, or `settings-secret-shaped` for a credential already in `.claude/settings.json`) when the hook files cannot be brought to the state the new values call for, and nothing is stored. A project that never opted in, with no root and nothing to sync, still sets item 17 and gets no fill. If a write fails after the files were synced, the files are put back to the state of the stored values; if the write held and only the read-back fails or differs, the synced files stay (they match what was written) and the result carries `dependencyHook`.

### Cloud check: a commit identity

- The cloud check's report gains `identity`, `{"author": bool, "committer": bool}`: whether git in the session's repository resolves an author and a committer identity, read with `user.useConfigOnly` so a guessed identity never counts. The report carries no name or email.
- `judge` gains `results.identityPresent` and the failed part `identity`, reported after `reviewer`. Its fix line names `GIT_AUTHOR_NAME`, `GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME` and `GIT_COMMITTER_EMAIL`, filled in with this machine's name and email (or "your name" and "your email" when none resolves). The values appear only in the returned message, never in the failed-check marker, the setup record or the calibration. A passed check's message gains the line "It has a git identity to commit with." A report that carries no identity (the fallback line, or an older plugin's report) still fails on `identity`, but its message never claims the session has no identity and never prints the variables fix.
- A report without `identity`, from an older cloud plugin, stays readable and fails on `identity` as well as on `version`. `REPORT_FIELDS` is unchanged.
- The `git-identity` launch ruling reads `git var`. Its cascade names the `GIT_AUTHOR_*`/`GIT_COMMITTER_*` variables first, and its missing-identity test is `git -c user.useConfigOnly=true var GIT_AUTHOR_IDENT` or `GIT_COMMITTER_IDENT` failing, never an empty `git config` answer. `launch_doctrine.git_identity(cwd)` is the one implementation, and the cloud check calls it. Every composed launch carries this text.
- The setup text writes no identity step. The platform's own signed identity is the default. A project that wants another author sets the four variables on its cloud environment, and those commits most likely show as Unverified. `git config` inside a cloud session is refused by the session's permission classifier as persistence.
- Recovering a stack in the cloud takes one adoption launch per layer, bottom first, each layer brought current with the one below before its launch (`skills/showrunner/reference/orchestration.md` § Adoption mechanics).

## 0.44.0

### Before you upgrade

Check these in a consuming project when it adopts 0.44.0. Each step names the note it comes from.

- **After switching.** **A project with cloud builds on needs new setup text in each cloud environment.** The cloud keeps the plugin version its setup text was made at, so once the advisor's seat runs 0.44.0, every build it sends to the cloud runs on the owner's machine until the owner pastes new setup text for 0.44.0 into each account's environment and the advisor checks again (say "setup text", then "check again"). A project without cloud builds has nothing to do.
- **After switching.** **Before each cloud launch, put the launching checkout on its base, pushed.** A cloud launch now refuses when the checkout is off its base; on `main`, a `git pull --ff-only` right before the launch is enough. See [Launcher: cloud launch](#launcher-cloud-launch).
- **After switching.** **Every leftover in a PR or stack sheet input now needs its spine.** Before building a sheet, give each left-for-owner finding a `leftovers` entry with `why`, `context` and `options` (each leftover option's consequence for this finding, or `"none"`). An input written for the old shape is refused, naming each finding. See [PR sheet: leftovers carry the decision spine](#pr-sheet-leftovers-carry-the-decision-spine).
- **After switching.** **A project that turns on `localSockets` still cannot run claude write dispatches off macOS; `localPorts` now can.** A cloud (Linux) build with `localPorts` on opens; one with `localSockets` on still refuses `engine-config:sandbox-access-unsupported-platform`, though in a cloud session on Linux a builder's implementer orders do not reach that refusal, because they run on the native engine (the channel itself still refuses). See [Claude write sandbox: localPorts opens on Linux](#claude-write-sandbox-localports-opens-on-linux).
- **After switching.** **In a cloud session on Linux, a `localSockets` project's implementer orders run as native subagents through `native_engine.py`, and `route` decides it.** The builder runs `native_engine.py route --cwd <build worktree>` before each implementer order; `native` sends it through the native engine, any other engine keeps `dispatch-write`. See [Native implementer engine](#native-implementer-engine).
- **After switching.** **A project whose verify command names no Python launcher can now set `breakItInterpreter` through configure so its Python break-it tests run.** Without it, a verify command such as `pytest -q`, `uv run pytest`, `make test`, `tox` or `poetry run pytest` leaves those tests not-run, and a review whose fixer fixes a break-it finding parks with certification withheld. See [Break-it tests: a calibrated Python launcher](#break-it-tests-a-calibrated-python-launcher).

### PR sheet: leftovers carry the decision spine

- `pr_sheet.py build` refuses a left-for-owner finding with no `leftovers` entry. An entry is `{why, context, options, ifLeft?, recommendation?}`; `why` and `context` are required non-empty strings, and `ifLeft` replaces the reviewer's consequence text on the card.
- A leftover's `options` is `"none"`, a list of options, or an object giving each of `keep-it`, `fix-in-a-follow-up` and `fix-before-merge` its consequence for this finding. The bare `"leftover"`, which showed the generic consequences, is refused.
- A leftover card's context is now three sections, Why it's yours, What happened and If left, in that order, so its card id changes; sheets already published keep their old cards until republished.

### Claude write sandbox: localPorts opens on Linux

- The unsupported-platform refusal now names only `localSockets` off macOS; the token `engine-config:sandbox-access-unsupported-platform` and the result keys are unchanged.
- A Linux run with `localPorts` journals `access.localPorts: true` and writes `network.allowLocalBinding: true`.

### Native implementer engine

- `native_engine.py` takes five verbs. `route --cwd` returns `ok`, `engine`, `reason` and, for `native`, `why`; `open` returns `ok`, `terminal`, `runDir`, `deadlineAt` and `agent` (`subagent_type`, `model`, `isolation`, `run_in_background`, `promptPath`); `enroll` returns `ok` and `head`; `wait` returns `ok`, `resultPresent`, `deadlinePassed` and `secondsLeft`; `close` returns `ok`, `terminal`, `signal` or `reason`, `forfeited`, `engine`, `bounds`, `servedModel`, and on success `itemCheck` and `collected` (`files`, `patchSha256`).
- A native run's `run-opened` record carries `engine: "native"`, `bounds`, `effectiveEffort` (always null, because the host's subagent dispatch takes no effort), `expectedServedModel` and `deadlineAt`, and no `claudeWriteSandbox`. The run also journals `native-enrolled`, `native-collecting` and `run-closed` records.
- Close tokens, in check order: `native-deadline`, `native-not-enrolled`, `native-binding-mismatch`, `native-worktree-not-isolated`, `native-base-mismatch`, `native-model-unread`, `native-model-mismatch`, `native-result-invalid`; then `items-undelivered`, `item-evidence-unavailable:<cause>`, `native-collect-failed`, `native-collect-incomplete`, `native-collect-interrupted` and `journal-write-failed`. `needs_context` and `blocked` close unforfeited.
- A new PreToolUse hook, `implementer_fence.py`, runs on the `Bash` and `Edit|Write` matchers. It acts only on a `superheroes:implementer` subagent: it records the binding on a native run's enroll command and fences only an implementer enrolled that way (install and network commands, a closed run, a passed deadline). Every other agent, the builder included, is untouched.

### Review record: carried leftovers are re-checked against the head

- A review account (and the full lane's extras file) takes an optional `carriedChecks` list. A left-for-owner finding carried from the earlier record is marked `fixed` only when its check says `fixed`, names the head the record describes as `checkedHead` and a fix commit in that head's history, and gives evidence; every other case keeps it left-for-owner and says why. Each check is listed under the record's new `carriedRechecks`. See `skills/review-code/reference/review-record.md`.

### Break-it tests: a calibrated Python launcher

- `core.md` takes an optional `breakItInterpreter` key: a string naming the launcher break-it tests run under, such as `scripts/pinned-python` or `uv run python`. It is split like a shell would split words and never run through a shell. Absent or `null` means not set, and the launcher is read from the verify command as before.
- `review_code_config.py` output gains `breakItInterpreter`: `null` when not set, the stored string verbatim when it is a string (valid or not), and `""` for any other type, so it fails closed.
- `round_driver.py next` takes `--break-it-interpreter <text>` on a fresh state only; an existing session refuses it `break-it-interpreter-not-fresh-state`. The value, an empty string included, becomes the session's `breakItInterpreter`.
- A break-it run can now be recorded not-run with the new reason `interpreter-key-invalid`: the key is set but is not a valid launcher. It never falls back to the verify command. `interpreter-unavailable` (the launcher failed its readiness probe) and `interpreter-unresolved` (no key, and none found in the verify command) are unchanged.
- A run record's `interpreter`, for a multi-word launcher, is the shell-joined prefix, such as `uv run python`.
- `core_md.py` gains the verbs `break-it-interpreter` (read) and `write-break-it-interpreter` (write, or clear with `--clear`). Read the write result's `action`: only `written` or `noop` means saved. See `skills/configure/reference/view-and-tune.md` and `skills/review-code/reference/auto-fix-loop.md` § Break-it tests.

### Review record: an owner ruling given mid-build reaches the record

- A review account (and the full lane's extras file) takes an optional `ownerRulings` list of `{key, url, words}`, and a decision can now be cited as the new `owner-ruling` kind, with `ref` `{url, words}`.
- A ruling counts only when the writer reads its link as the repository owner's comment, in the PR's own repository, and that comment is a standard chat-ruling record holding the words (see the next bullet). Otherwise the finding stays, or becomes, left-for-owner and the sheet still shows it as a card.
- Only a standard chat-ruling record counts (composed by `lib/canon.py ruling-record`), with the words matched inside its quoted block. A ruling typed as a plain comment, even from the owner's account, is asked again at merge.
- A leftover the owner ruled on during a build no longer comes back on the sheet, provided the ruling's link resolves. See `skills/review-code/reference/review-record.md`.

### Review record: survives the cloud egress, and an unreadable one names where

- The record's JSON writes `/` as `\/`, so a cloud session's URL rewrite cannot change it. Records already posted read as before.
- `read`'s `review-record-unreadable` detail now names the comment and character offset of the break with an excerpt, after the URL it already gave; the reason token and keys are unchanged.

### Fix audit: a same-round fix or a revert is not an unnamed change

- A fix audit that reports a change its finding does not name now clears the fix when the auditor attributes every such change to the review's own record: `unnamedChangeFixes` names findings raised in the same round outside the fix batch (not skipped, ruled out of scope or refuted), and `unnamedChangeReverts` names an unnamed change an earlier audit of the review reported and this fix undoes. The driver checks each id and ref against that record.
- An unnamed change with no claim, or with a claim the record does not bear out, still refuses as before, and an owner ruling that allows the change works as before.
- Audit results take the two optional members `unnamedChangeFixes` and `unnamedChangeReverts` (lists of strings). An audit entry gains `reportedUnnamedChange`, and, when attributed, `attributedChange`, `sameRoundFixes` and `revertedChanges`; the round gains `auditAttributedChange`.
- A review no longer stops at the owner gate when a fix round also fixed a small same-round finding or reverted such an edit.

### Guardian: the coupling lens keeps a baseline past a flat Python layout

- A repo with a flat Python layout (no `__init__.py` under any Python source root) and collectable JS/TS now has its coupling baseline saved on the first sweep. Drift and the JS module-count cliff run against it from the next sweep on. The degraded line naming the Python half still shows on every sweep.
- Any other degradation (a missing tool, a Python file that will not parse, a cliff) is still transient: a transient partial on a first sweep saves nothing, as before.
- The lens's `collectorVersion` is unchanged, so repos that already hold a coupling baseline keep it.

### Launcher: one phone per named iPhone size

- A premise may carry `iphoneModels`, a non-empty list of distinct simulator device-type names (`"iPhone 17"`, `"iPhone 17e"`), valid only beside `"iphoneCheck": true`. Otherwise the launch refuses `premise-iphone-models-invalid`.
- Before it makes anything, the launcher reads `xcrun simctl list devicetypes -j`. A name the inventory lacks refuses `iphone-model-unknown` (with `unknownModels`), and an unreadable inventory refuses `iphone-models-unreadable`. Both refuse at stage `iphone-models`, with no worktree, no phone and no child made.
- It then makes one phone per name, in order, named `superheroes-<launchId>-<n>`. A create that fails is skipped. The launch record keeps `iphoneId` (the first phone) and adds `iphoneIds` (every phone made).
- The builder gets `SUPERHEROES_IPHONE_IDS` (every phone, comma-joined, the first being `SUPERHEROES_IPHONE_ID`) beside `SUPERHEROES_IPHONE_ID`, only when sizes were named and at least one phone was made.
- `iphone_check.py preflight` checks every handed phone, and its `ready` result adds `phones`. `render` refuses a check object whose evidence comes from more than one phone, so the pilot renders one check object per phone.
- The fold's lane view carries `iphoneIds` (a legacy record reads `[iphoneId]`). The reap deletes every one, with one result and one `evidence`/`reap` amendment per phone. A caller that reads the reap's `phones[]` now gets one entry per phone.
- At vet, a piece's `phone` must be among the record's phones, and a launch that named sizes needs a complete check for every size.
- Launches without `iphoneModels` behave exactly as before.

### Hooks: the plugin approves its own iPhone commands

- A third `PreToolUse` command on the `Bash` matcher, `hooks/iphone_allow.py`, runs after the worktree guard. It approves (`permissionDecision: "allow"`) only one plain call, `python3 [-B] <plugin root>/lib/iphone_check.py <verb> …`, where the verb is `preflight`, `boot`, `open`, `drive`, `shot`, `read`, `judge` or `render`. A `drive` call needs an AXe step after `--` that is `tap`, `type`, `button`, `swipe` or `describe-ui`. `judge` may read its step as `judge < <file>`.
- It never denies. Any other command gets no decision from it, so the normal permission flow applies, and the worktree guard still denies what it denies. Direct `axe` calls are not covered.
- It is wired on Claude Code only. The Codex hooks file stays empty.
- A pilot call gets the approval only when it writes the absolute plugin root, one call per command, with no `$ROOT_DIR` variable and no chaining.

### Launcher: cloud launch

- A cloud launch now refuses unless the launching checkout is on a named branch whose local head and whose tip on `origin` are both the premise's `baseCommit`. The new refusal reasons are `launch-cloud-checkout-unreadable`, `launch-cloud-checkout-off-base`, `launch-cloud-checkout-branch-not-on-remote` and `launch-cloud-checkout-remote-unchecked`. Each refusal result carries `checkout`, `checkoutBranch`, `checkoutHead` and `baseCommit`, and `remoteBranchHead` once the remote was asked. These refusals do not fall back to the owner's machine. Put the checkout on the base, pushed, and launch again.

### Adopt-version: before- and after-switching upgrade steps

- `lib/adopt_version.py plan` adds `upgradeSteps` to each `transitionSections` entry: one
  `{line, text, marked, when}` per "Before you upgrade" bullet, `when` being `before-switching` or
  `after-switching`. An unmarked bullet reads `before-switching`. No new refusal.
- adopt-version's step 4 holds only on before-switching owner items. After-switching items are owed:
  step 6 writes an `owed:` line next to the taken-up line, and step 8 names them.

### Canon: a pull request of its own

- Canon may now have a pull request of its own. `rubric/canon-contract.md` § Writing a ruling and
  the showrunner charter's duty 8 used to say Canon never gets one. Now a ruling made inside a
  piece of work still rides that work's pull request. A ruling the advisor holds goes into a
  Canon-only pull request (only Canon's paths change) whenever no pull request of the advisor's own
  is coming soon, and whenever the owner asks for one. It merges on a sheet like any other. The
  held comment (`superheroes:canon-held`) still carries a held ruling until it is committed. No CLI,
  result key or refusal changes.

### Review: a changed calibration file is shown to reviewers, and the record lists what they could not read

- In the cleaned copy a review dispatch builds with `--diff-base`, a changed regular file under exactly `.claude/superheroes/` (a project's calibration, such as `core.md`) is now in full and kept in the review patch. Every other `.claude/` path, a lookalike folder, a case variant, a symlink, and a deleted or renamed-away calibration file stay withheld, as before. A brief check (no `--diff-base`) shows none. The view's result gains `calibrationShown` (the paths shown, or `null` without `--diff-base`); `diffWithheldCount` no longer counts them. The six `sanitizedView` receipt keys are unchanged.
- The review record gains `withheldFromReviewers`: each changed path no outside reviewer could read in full, `[]` when none, `null` when the changed files were not read. It never changes the record's status. The vet reads each listed file by hand (`skills/showrunner/reference/vet-receipt.md`, the review record checks).

### Cloud builders: fixed handback, stop and park comments; recovery can answer `parked`

- A cloud builder posts its handback, stop and park on the issue under one fixed first line each: `Builder handback (cloud build).`, `Builder stop (cloud build).`, `Builder park (cloud build).` (`cloud_builder.py terminal --kind handback|stop|park --text-file <file>`; refusals `kind-invalid`, `text-empty`). The cloud's own footer is tolerated.
- `wave_watch.py` reports `lane-terminal` for a cloud lane as soon as one of those comments is on its issue, not after the quiet window. Several lanes ending together are all reported.
- `cloud_recover.py assess` has a new verdict, `parked` (evidence `builder-stop` or `builder-park`), when the lane's newest terminal comment is an unanswered stop or park newer than anything the builder pushed since. The result gains `parkComment` (the comment's id, url, kind and time) and `parkRead` (`ok`, `failed`, or `null` when not read). A `parked` lane is never recovered: repair a stop, answer a park. Any doubtful read falls back to the answers it gave before.
- Builders on an older plugin still post free-form endings, which the quiet alarm still catches. Builders pick up the headers once the cloud environment runs 0.44.0's setup text (the first step above).

### Publishing a sheet: stage its title

- `lib/sheet_title.py stage --sheet <sheet.json> --project <project> [--slug <slug>] --out <folder>/review-template.html` writes the page with its `<title>` set from the sheet: a PR sheet reads `<project> PR #<number> review sheet`. Publish the staged page and pass no `title`. `theme/review-template.md` § Publishing a sheet adds the step. A sheet published before titles were set keeps "Review sheet" until it is republished.

### Removed: the handback gate and orphaned review code

- `lib/handback_gate.py` and its hook `hooks/handback_receipt_gate.py` (never switched on) are deleted, with about a dozen uncalled functions from the review redesign (some of them in `lib/loop_plan_common.py`, which stays). The gate had allowed every command for several releases. A project that wired the hook in its own settings removes that entry.

### Review-code: a round with nothing left to verify, and break-it runs on the project's interpreter

- A round whose verification leaves no findings now journals the decision kind `synthesis-no-survivors` and sends no `dispatch-synthesis` order; the round folds as if the grouping were empty. Before, it still sent a synthesis order.
- A break-it record's `breakItRun` gains `interpreter`. When `breakItInterpreter` is not set (see [Break-it tests: a calibrated Python launcher](#break-it-tests-a-calibrated-python-launcher)), Python break-it tests now run under the launcher the project's `verifyCommand` names, not a `python` on the PATH. A run that cannot use it ends `outcome: not-run` with the new reason `interpreter-unavailable`, or `interpreter-unresolved` when the verify command names no launcher.
- A fixer order may name a break-it test file that does not exist yet, as long as it resolves inside a root; the fixer runs the record's `run` command with its `interpreter`.
- A verifier phase accepted by hand with nothing to verify no longer adds a planned-reviewer row to the review record.

### Guardian: the ledger records the sweep's decisions

- Each entry in the dispositions JSON may carry a `ledger` object: `disposition` (`filed`, which needs a non-empty `issue`; `accepted` or `declined`, which need a non-empty `reason`; or `triaged-out`), plus optional `issue`, `reason` and `reraiseWhen`. Any other key is refused, and a `degraded` entry cannot carry one.
- With no `ledger`, a `rejected` entry writes a `triaged-out` record with the entry's reason, and a `validated` entry writes nothing.
- `commit-ledger` now writes the sweep's decisions as ledger records, keyed by the surfaced `id` (no longer `ledgerJoin`). Its result gains `decisions` (applied) and `decisionsSkipped` (each with `id`, `from`, `to` and `reason`); an illegal move is skipped and reported, never written.
- `guardian_ledger.write` takes an optional `recompute` callable, with the failure reasons `recompute-failed` and `invalid-records`. `guardian_collect.run_tool` results gain `truncated`, true when the output hit the collector cap. The lenses now also collect on very large repos.

### Cloud checks: an account's recorded environment

- `cloud_environment.py compare` matches an account whose cloud setup record is ready against its recorded environment id, without reading the `/remote-env` picker: `action: matched, reason: recorded`, or `action: mismatched, reason: recorded-differs` with `environment` the recorded id. The new `--moving` flag restores the picker comparison, for when the owner moves an account to another environment.
- So the owner picks an environment only at an account's first setup, or when moving it. A later "check again" reads `cloud_setup.py read` and, when `ready: true`, uses the record's `environment` (`skills/configure/reference/set-up.md` § 6).

## 0.43.0

### Before you upgrade

Check these in a consuming project when it adopts 0.43.0. Each step names the note it comes from.

- **Before switching.** **Finish or abandon every review session opened under 0.42.0.** The certificate machinery retired with this release, and no way back is kept. A review in flight either finishes on 0.42.0 before you upgrade, or restarts once on 0.43.0: its first driver command answers `session-from-earlier-version`, and you run Setup again into a fresh session folder. An engine review run opened before the upgrade reads its result schema as changed, so re-dispatch it. See [Review: what retires](#review-what-retires) and [Review record](#review-record).
- **Before switching.** **The earlier plugin version is not kept runnable after this release.** Downgrading under these changes is not supported. See [Review: what retires](#review-what-retires).
- **After switching.** **After upgrading, run configure once.** `rubric-version` moves from 11 to 13, so each project's review profile reads as behind until configure refreshes it.
- **After switching.** **Do the Risk and trust sitting right after adopting.** The owner of an existing project does the risk sitting with the advisor. It is one conversation that sets how much review each kind of change gets. The project keeps working before the sitting, but until then every change's risk is unclear: every change gets the full lane, the micro lane is unavailable, and every leftover with a real consequence comes to the owner. The sitting lives in configure (view-and-tune's "Set up Risk and trust"). See [Configure: Risk and trust](#configure-risk-and-trust), [Review: the lane follows Risk and trust](#review-the-lane-follows-risk-and-trust) and [Review record](#review-record).
- **After switching.** **After upgrading, record the project's adoption day once:** `lib/review_learning.py adopt --cwd <project> --date <today, UTC>`. Review escapes and the reviewer seats' records count only from that day. See [Review: learning from escapes](#review-learning-from-escapes).
- **After switching.** **Cloud builds are optional.** Nothing changes for a project until the owner opts in through the setup sitting ("set up cloud builds" with the advisor) and switches on configure's Cloud builds item. Once, on each account the builders run on, open Claude Code in the repository root and accept the trust prompt, so the advisor's relay can answer cloud builders. Before the first cloud lane enters a batch, re-arm any watch loop or sweep that was armed from an older build. If the repository's ruleset has extra approval for unattributed changes on, a cloud-built pull request can be refused at merge, and neither the owner nor the advisor can give the approval it asks for, because the pull request is opened under the owner's name. Turning that option off clears it (`skills/showrunner/reference/merge-train.md` § When the repository refuses a cloud-built merge). See [Configure: cloud builds setting](#configure-cloud-builds-setting), [Cloud builds: the setup sitting](#cloud-builds-the-setup-sitting), [Showrunner: answering a cloud builder through the relay](#showrunner-answering-a-cloud-builder-through-the-relay) and [Launch ledger: cloud lanes](#launch-ledger-cloud-lanes).
- **Before switching.** **Update a project's own scripts or checks that call these.** A check that looks for the certificate's files or words now looks for the review record ([Review: what retires](#review-what-retires)). Findings built by hand now carry `consequence` and `consequenceKind`, and a caller that wants an unfixed finding settled as `ruling` supplies `decidedBy` ([Review record](#review-record)). A reader that matches the wave watch's two older event classes now takes `ATTENTION_EVENTS` into account ([Showrunner: builder notes in the wave watch](#showrunner-builder-notes-in-the-wave-watch)). `project_config.py --item threatModel` is now `--item riskAndTrust` ([Configure: Risk and trust](#configure-risk-and-trust)). A `shot` call passing `--page` or `--where` now takes `--run-dir` and `--token` ([Pilot: iPhone screenshot labels](#pilot-iphone-screenshot-labels)).
- **Before switching.** **If the advisor logged go-words or collector dispositions into Canon from a project memory, drop that memory.** The Canon write helper now refuses them and names where each belongs. See [Canon: the write helper and the chat-ruling record](#canon-the-write-helper-and-the-chat-ruling-record).
- **Before switching.** **On an open PR whose body keeps a DoD table or another marked section between the `advisor-vet` and `build-record` markers, move it below the build-record marker.** Until then the advisor's slot write refuses. See [Vet slot: builder content in the slot span refuses](#vet-slot-builder-content-in-the-slot-span-refuses).

### Review record

- Every review on the full, light and micro lanes and review-code's review-only exit now writes one review record, kept as a new marker-tagged comment on the PR for each review session (earlier ones are never edited, and each reviewer's raw output sits in its own linked comment), and read back with the record writer's `read --pr <n>` verb. The full lane builds its account from the review session.
- The findings contract gains a required, nullable `consequence` member, and the record spells the five outcomes as `fixed`, `shown-wrong`, `craft`, `left-for-owner`, `ruling`. Callers that build findings by hand must now emit `consequence` (null is allowed).
- The findings contract gains a required, nullable `consequenceKind` (`code-quality` or `real`). Callers that build findings by hand must now emit it (null is allowed); a finding whose kind is not `code-quality` counts as a real consequence.
- A finding that states no consequence is refused at compile: it is recorded as a compile drop with the reason `no stated consequence` and never enters the review. A caller that sends findings without a `consequence` will see them dropped.
- When a review loop ends, every finding it took in has an outcome. A finding with only a code-quality consequence is decided as `craft`, recorded for the owner's veto. A finding with a real consequence that is left unfixed comes to the owner as `left-for-owner`, unless an on-record decision settles it as `ruling` (an active Canon entry, a recorded residual, or a settled sheet answer). Severity never decides this: a Minor finding with a real consequence comes to the owner, and a code-quality-only Important one is decided as craft.
- The Nit readout cap now collapses only Nits whose kind is `code-quality`, and records each collapsed one as `craft`. A Nit with a real consequence stays in the readout however many there are.
- An out-of-scope ruling no longer settles a finding on its own. With no on-record decision it now comes to the owner as `left-for-owner`; a caller that counted such findings as `ruling` will see them as `left-for-owner`.
- `rule` accepts an optional `decidedBy` (`{kind: canon|residual|sheet-answer, ref}`) to name the decision a ruling rests on, and refuses a malformed one with `ruling-decided-by-malformed`. A caller that wants a ruling to settle a finding as `ruling` must now supply it.
- The advisor's vet now reads the review record. In place of the certified-loop check and the seat-provenance parity check, it checks that the record exists, that the checks ran on the PR's final commit, and that no leftover skipped the owner's review. After a project adopts this release, a full or light PR with no review record is not returned as ready.

A consuming project sees these review-loop changes with the record. A ruling binds the next fix across rewording and replaces earlier guidance. A ruling is always accepted and binds the next fix for its finding: a fix already under way is not stopped, and the next round sends the finding back if the fix went against the ruling. Below-blocking findings are settled when the loop converges, and a finding a guidance or fix ruling names goes to the next fixer. An out-of-scope finding is offered to a fixer at most once. A fix the auditor says changes behaviour its finding does not name is not credited without a ruling that allows it. Each round from 2 on records its focus, either the last round's fixes or wider with the reason, and the review record lists every wider round. An engine review run opened before the upgrade reads its result schema as changed, so re-dispatch it.

### Review: what retires

These retirements ship in the same release as the review record, and never apart from it.

- **The certificate gate.** No review is refused, parked or reported incomplete for lacking a certificate, and the handback gate no longer refuses. The review record replaces the certificate.
- **The planted-bug review control.** No review runs a planted-defect probe. The engine wiring and new-model admission checks stay, and the review record shows which reviewers ran.
- **Moving a review session.** The relocate and re-emit verbs are gone. A session is not moved; a review that needs a new place starts again in a fresh session folder.
- **Starting a review from an earlier session's saved records.** A new review no longer starts from an earlier session's saved records. It starts from round 1 in a fresh session folder, and the next review record accounts for every finding the latest earlier record listed.
- **The exact-head evidence chain.** The head-content blobs and their recomputation check are gone. The review record is judged against the PR's final commit instead.
- A project whose own checks look for the certificate's files or words, namely `certification-receipt.json`, `certification-refusal.json`, a `certified` verdict, or the handback refusal `handback-no-receipt`, now looks for the review record. The review record is a PR comment whose first line is `<!-- superheroes:review-record -->`, read back with `review_record.py read --pr <n>`, with its link in the PR body's build record.
- A review in flight when a project takes this release either finishes on the old version or restarts once on the new one. The first driver command on such a session answers `session-from-earlier-version` and writes `restarted-on-upgrade.json` once. Run Setup again into a fresh session folder; the old folder, with any old certification files, stays on disk, unread.
- A review session open across this upgrade starts again. Sessions from before dispatch history was kept for owner rulings answer `session-from-earlier-version` on the first driver command; run Setup again into a fresh session folder.

### Review: the lane follows Risk and trust

- A change that touches a risk area always gets the full lane. So does any change while a project has set no risk areas, so the micro lane is unavailable for it until the project sets them. The rule's home is `rubric/review-discipline.md` § The lane floor.
- A session or model may raise a change's lane. It may never lower it below that floor.
- A review record whose lane sits below the floor reads not reviewed.

### Review: the full-lane panel follows the lane call

- The full lane's panel is composed from the lane call: the code reviewer, the test role and the grounding seat on every change, plus the security and premortem reviewers when a risk area is touched or risk is unclear. The architecture reviewer leaves the default panel; a seat map can still name it. The seat-map receipt's `roster` is the composed roster, and gains `laneBasis`.
- `seat_map.py compose` gains `--base-ref`. With `--head-sha` it names the change the lane call reads; without them the roster is the full set of five seats.
- Compose reads `enginePreferences.seatPins` from core.md itself. `--pins` overlays them per seat, and a pin that cannot apply is disclosed in the receipt.
- The seat-map compose now runs right after review-code pins the base commit, not in the setup file.

### Review: every reviewer independent of every maker

- A reviewer from a maker's family no longer runs without the owner's word for that change. When the owner gives it, the review record names that reviewer and says "not independent". The light lane's host-model stand-in after a forfeit is gone, and nothing stands in on either single-reviewer lane.
- A panel seat that no reviewer outside the makers' families can fill is recorded `unfilled` and counts as not run. Nothing stands in for it.
- The review loop never seats a fix auditor from a maker's family on its own. With none available, the audit counts as not run. The owner's word for a change admits a same-family reviewer through the review record, not through the loop's auditor seating.
- A light or micro review counts only when the engine's record of the run shows `observation.read == "engaged"`. Otherwise the reviewer runs once more, and a second miss moves the change up to the full lane when an independent full panel can be composed, or parks it.
- A review record that names no maker reads not reviewed.
- A full-lane builder opens its PR as a draft before the review, and marks it ready at handback.
- The seat-map receipt gains `makerFamilies` and `roster`, `seat_map.py compose` gains `--maker-family`, and `review_record.py` gains `reading-next`.

### Review: damaged sessions, long records and the loop's tooling

- A damaged review session repairs itself from its mirror and continues.
- A long review record posts as several comments and reads back whole. A host's attribution footer after a part is ignored. A record whose text changed in transit but still parses is read, and carries `transitDamage`. A record that cannot be parsed no longer blocks the next write. Every new record lists each earlier record that could not be parsed or was changed in transit under `earlierRecordsNotChecked`, and the vet reads those comments directly.
- A session submitted by hand gets a review record too.
- A fix that a later full panel did not raise again reads as fixed.
- The review record re-checks the decisions it cites when it is written, and names the sheet part of each finding.
- A run directory reused with a different prompt now refuses `run-dir-prompt-mismatch` instead of replaying the earlier result.
- A Claude-built PR's grouping pass can sit on codex when the seat map proves that cell live.

### Launcher: cloud launch

- `compose` takes `--place cloud --cloud-environment <id>`, and `preflight` takes `--place`. `launch` takes `--place` as the owner's launch word and refuses a supplied `--cloud-environment` with `launch-cloud-environment-routed`, because the environment comes from the cloud setup record. A `launch` without `--place` runs each build where the project's cloud setting says.
- A cloud launch provisions no worktree, leaves no process on the owner's machine, and pushes no branch. It refuses with `launch-cloud-base-not-on-remote` when the base commit the launch names is not on the remote, read fresh from the remote, and with `launch-cloud-base-remote-unchecked` when the remote could not be asked.
- `canary` refuses a cloud lane with `canary-cloud-lane`, because a cloud lane has no local transcript to read.

### Launch ledger: cloud lanes

- The launch ledger accepts a cloud lane: a `reserved` record with `place: "cloud"`, and a `started` record that names the cloud session. Records without `place` read as before.
- `count`'s `laneDetail` entries gain `place`, and `lanes` gains `cloud`.
- Heartbeat sweep entries gain `place`.
- An older plugin build can still fold a ledger that holds a cloud lane, but it reads the lane as a local one, so its watch reports `builder-exited` for a cloud lane whose session is still working and its sweep reads the lane `unknown`. Before the first cloud lane enters a batch, every watch loop and sweep reading that ledger must run on a build that knows cloud lanes, so re-arm any watch loop armed from an older build first. After a rollback to an older build, treat a `builder-exited` on a cloud lane as unread and check the session in the host's session listing.

### Launcher: repairing a never-started lane

- New verb `repair-lane --repo-root <root> --launch-id <id> [--pending-file <file>] [--evidence <text>] [--no-builder <text>]`. Under the ledger lock it restores a never-started lane's `started` record from a pending record that fits the lane, or, without one, records the lane's terminal event from its `reserved` record, and only when the launch that reserved the lane has stopped (it takes that launch's ownership lock, which the launcher holds from before it writes `reserved` until `launch_build` returns; a live holder refuses whatever the evidence says; a holder confirmed dead, or no lock file, only lets the evidenced assertion proceed). Terminal repair needs `--no-builder <one line naming what you checked>` after checking the host's session listing (cloud) or the worktree (local), because a dead launcher does not prove no builder spawned; without it, and for a local lane whose recorded session transcript exists, it refuses `builder-may-exist` and names what to check. It refuses `builder-may-exist`, `lane-already-started`, `outcome-already-terminal`, `terminal-unknown-launch`, `pending-started-invalid`, `outcome-evidence-empty` and `lane-may-be-launching` (the launch that reserved this lane is still running; wait for it to return, or restore the pending record, which is allowed at any age).
- When the launcher's write of a cloud lane's `started` record reports failure, it re-reads the ledger first: a `started` record that landed (the write succeeded and its sync failed) is never appended a second time, and the failure and `pendingStarted` stand (a visible record does not prove it is durable). The `cloud-started-append-failed` and unconfirmed-append remedies now say to read the ledger and name `repair-lane`.

### Review: the PR sheet builder

- `pr_sheet.py build` makes a PR sheet's data file from the PR's review record and the advisor's input, `pr-sheet-input/1`, whose shape its module docstring defines. A stack that merges whole gets one sheet from all its records.
- `theme/sheet.schema.json` gains the `pr` and `stack` sheet kinds, and on those kinds every option carries `sendsBack`. Discovery's remainder, final and plain sheets are unchanged.
- A PR sheet's walk is answerable: Works (or Looks right on a look-only stop), Problem or Skip. A Problem asks whether to fix before merge or in a follow-up, and keeps the merge locked until it is answered. Its pictures are copied into the sheet's own published files, never linked by URL. The advisor's input `walk` is now an object (its shape is in `lib/pr_sheet.py`), and a PR sheet is published with the `assets` capability as well.
- `pr_sheet.py index` builds the index from the advisor's `index-input/1` and each PR's sheet and store dump; a PR sheet's answer saves carry `revision` and a Merge verdict carries `covers`.

### Pilot: iPhone typing helper

- `drive` now checks the phone's typing helper before every step except `describe-ui`, `list-simulators` and `screenshot`, and restarts it inside the handed phone when it is down. Its result gains `helper`: `up`, `restarted` or `down` (absent when a call never returned).
- When the helper stays down, `drive` sends nothing and returns `ok: false` with `reason: "the phone's typing helper is not running"`; the pilot ends that part with `iPhone check did not run — <part>: the phone's typing helper is not running`. Before, such keystrokes were dropped while `drive` reported `ok: true`.
- A checked step makes up to three extra simulator calls inside its `--timeout` (about 0.25 s when the helper is up).

### Pilot: iPhone screenshot labels

- `shot` no longer takes `--page` or `--where`. It takes `--run-dir` and `--token` (the session `open` returned) and labels `page` and `where` from the page readings posted during the capture. Callers passing `--page` or `--where` now fail with an argument error.
- When `shot` cannot establish a label, that label reads `could not be established`. The result gains a `labelNote` key: `null` when both labels were established, else a sentence saying why. The vet rules such a piece invalid.
- `render` refuses a screenshot whose `where` is not `browser`, `installed` or `could not be established`.

### Discovery: no Claude Design

- Discovery no longer asks the owner whether the project uses Claude Design or whether approved boards sync to it, and it no longer syncs an approved board anywhere. The approved build board is still saved as files with the spec, as before.
- A board's design system now comes from the project's own design-system files (tokens, stylesheets, components). A project whose design system lives only in Claude Design gets the "no design system" board until it keeps its design-system files in the project.
- A project whose Canon holds Claude Design rulings may leave them; nothing reads them any more.

### Configure: cloud builds setting

- New configuration item 15, slug `cloudBuilds` (in `projectConfiguration`), "Cloud builds". It is off by default, and nothing changes for a project while it is off.
- `set --item cloudBuilds` refuses `true` with the reason `cloud-setup-missing` while the project has no cloud setup on the launching Claude account. The result's `message` carries the words to say to the owner. Switching off keeps the setup.
- New `lib/cloud_setup.py`. Its `read` answers the setting and the setup record for an account, and `record-check` and `confirm-pass` are the record's only writers. The record lives in the project's store, outside the repository, and holds no secret.

### Cloud builds: the setup text and the reviewer pass

- New `lib/cloud_setup_text.py`. Its `write` command prints the setup text an owner pastes into a cloud environment's setup-script field: it fetches the plugin at the commit the owner's machine runs, installs the reviewer's command-line tool and the duplication checker, and, for a project whose calibration is outside the repository, writes that calibration and its stamp. It refuses to print text that holds anything secret-shaped. A setup stays at the plugin version its setup text was written for until new setup text is pasted.
- New `lib/cloud_pass.py`, the pass command. `make`, run on the owner's machine, builds a reviewer pass from a reviewer sign-in kept apart from the main one (by default the directory `.codex-cloud` under the home directory), with its renewal switched off, and puts four environment-variable lines on the clipboard for the cloud environment's variables: `SUPERHEROES_REVIEWER_PASS`, `CLAUDE_CODE_PLUGIN_DIRS` and the reviewer's two renewal endpoints. It writes no file and does not change the setup record. The first run needs a one-time sign-in to that separate sign-in, and the command says so.
- In a cloud session the session-start hook writes the pass into the reviewer's default sign-in file before anything else runs, and adds a `### Reviewer pass` section to the session's bootstrap saying whether the pass is in place. Outside a cloud session the hook is unchanged.
- `cloud_pass.py confirm`, run in a cloud session, prints one line saying whether the reviewer answers with the pass in that environment and the date the pass lapses. `cloud_pass.py record-confirmation`, run on the owner's machine with that line, moves the setup record's lapse date; nothing else moves it.

### Cloud builds: the setup sitting

- A project is set up for cloud builds by asking the advisor to set up cloud builds. The advisor lists four hand steps: make a cloud environment and pick it by name with Claude Code's `/remote-env` picker on the account the builds run on, paste the setup text into it, sign in once to the separate reviewer sign-in, and paste the reviewer pass. It then runs one check session in that environment and reports three results: the cloud's plugin version, its calibration, and whether the reviewer answered.
- New `lib/cloud_environment.py` reads the environment the owner picked from Claude Code's user settings (`remote.defaultEnvironmentId` in `settings.json` under the account's config directory): `snapshot` before the pick, `pick --before <value>` after it (a retry adds `--confirmed <id>`, so an unchanged value equal to the confirmed id is kept, not asked again). `compare --environment <id>` checks the picked environment against the one in use before the pass is made, before the check starts, and before it is judged. A missing or unchanged value is no pick, and the owner is asked to pick again; the owner is never asked for the id.
- New `lib/cloud_check.py` holds the sitting: `setup-message`, `sign-in`, `start`, `report`, `judge` and `setup-text`. `start` and `judge` take `--environment <id>`. A passed check writes the setup record and leaves the cloud-builds setting as it was. A failed check writes nothing and switches cloud builds off when they were on.
- `cloud_pass.py make` takes `--environment <id>` and then adds a fifth line to its block, `SUPERHEROES_CLOUD_ENVIRONMENT`, naming the environment. The check passes only when the session reports that same id, because a cloud launch naming an id that matches no environment lands in the account's default environment without an error. A pass block made without `--environment` fails the check.
- The setup text ends with its tool-steps marker line, a log line and `exit 0`. A project's own install steps go directly under the marker line.

### Showrunner: where builds run

- Once cloud builds are switched on, the launcher decides where each build runs: the setting gives the default, and a launch word overrides it for one build.
- A build that needs something only the owner's machine has runs there. So does every build when the cloud is not ready.
- `launcher.py` gains `report --repo-root <path> --batch <id>`, which prints the launch report as JSON fields `report` and `lanes`, and `still --repo-root <path>`, which prints JSON field `line`. The advisor runs `report` after each launch and `still` before each later message. `still` reads the launch ledger and the cloud's readiness each time and saves nothing. When the ledger cannot be read, `still` refuses with `still-ledger-unreadable` (exit 1).

### Stack layers build in the cloud

- A launch premise carrying `stack` no longer adds a need only the owner's machine has. A stack layer goes to the cloud when the cloud is ready and nothing else needs the owner's machine, and the launch report lists it under "In the cloud". The phone simulator, judged needs, and a Canon or specs kept outside the repository still keep a build on the owner's machine.
- A cloud builder of a stack layer branches at the layer below's head, brings the layers below forward with a `--no-ff` merge, and opens its pull request through `gh api` REST with the layer below's branch as its base. It does not link the stack; its build record lists the link as owed (`skills/workhorse/reference/cloud.md` § Workspace).
- The advisor links a cloud-built layer at its handback with `gh stack link` (pull request numbers only), confirms membership with `stack_check.py list`, and records the layer's position in the vet receipt (`skills/showrunner/reference/orchestration.md` § Cloud lanes).

### Workhorse: building in a cloud session

- A builder in a cloud session finds every cloud-path step in the new `skills/workhorse/reference/cloud.md`, reached by a one-line pointer from the charter's sections 1, 2, 3, 10, 11 and 12. Every step names a `cloud_builder.py` verb or a plain `git` or `gh api` command.
- Intake runs `cloud_builder.py intake`: a launch that does not match the session ends the lane as a refusal and builds nothing. The builder pushes after every commit, since the pushed branch is all the advisor can recover.
- When the `gh` probe reports `channel: "rest"`, the preflight write check goes through the session's GitHub tools, and `cloud_builder.py github-channel` names the channel for the rest of the build.
- GitHub reads use the REST stand-ins (`cloud_builder.py pr-json`, `cloud_builder.py repo-json`, `gh api`) in place of `gh pr`, `gh issue` and `gh repo` reads. Stack link and stack check read GraphQL, so a cloud builder of a stack layer leaves them to the advisor and says so in its handback.
- A cloud builder asks the advisor with a builder note on its issue (`cloud_builder.py note`), waits in-turn for the reply window `rubric/review-discipline.md` § Size sets, and with no answer commits, pushes and parks.
- A cloud build hands back only with its review record written. In a cloud session (`CLAUDE_CODE_REMOTE` is `true`), `review_record.py` reads the repository, the pull request and its issue through `gh api` REST, and takes the issue the pull request closes from the body's first line (`Closes #N`) in place of GitHub's closing references. When the writer refuses with `review-record-gh-failed`, or writes a record whose final commit the session reported instead of reading it from the PR, the builder posts a review receipt naming the head it reviewed, leaves the PR not ready, and parks naming the review record as missing.
- `rubric/review-discipline.md` § Size names the builder note as how a cloud builder messages the advisor at the size tripwire.

### Showrunner: builder notes in the wave watch

- The watch reports a cloud builder's note as the event `builder-note`. It ends the `loop` without ending a lane, and it belongs to a third event class, `ATTENTION_EVENTS`, beside `LANE_ENDING_EVENTS` and `BENIGN_EVENTS`. A reader that matches on the two older classes must take the third into account.
- A note keeps firing on every arm until the advisor runs `wave_watch.py note-answered --repo-root <root> --comment-id <id>`, which records it in `builder-notes-answered.json` beside the launch ledger.
- While a batch has a live cloud lane, the watch makes one REST read of the repository's issue comments per tick, conditional on the stored ETag, so an unchanged list costs no rate limit.
- A read that fails is disclosed as `builder-note-unavailable`.

### Showrunner: answering a cloud builder through the relay

- `lib/cloud_relay.py` is new, with three verbs: `ensure` starts the relay, `compose` prepares an answer for it, and `check` reads whether the answer arrived.
- The relay is a background Haiku session per account the builders run on, started from the repository root. One-time setup for the owner: open Claude Code in the repository root once on each builders' account and accept the trust prompt. A refusal with `relay-start-failed` names the untrusted workspace.
- Its state is `cloud-relay.json`, beside the launch ledger.
- A message counts as delivered only when the text the relay sent matches the answer exactly, read from the relay's own session record; the relay's own report of what it sent is not the receipt.
- The advisor runs `note-answered` only after a confirmed delivery, so an undelivered answer leaves the note firing on every arm.

### Showrunner: lapsed-pass parks and the send-back

- `lib/cloud_parked.py` is new, with three verbs: `notice` tells the owner when a cloud build's PR is parked because the reviewer pass lapsed, `send-back` lists the parked PRs that can go back for their review, and `sent` records one sent.
- Its state is `cloud-parked.json`, beside the launch ledger.
- A parked PR goes back only after a cloud session confirms the renewed pass; the pass command alone does not count. It never goes back when it closed first or the owner already let it through.
- The advisor records a PR sent only after the message is delivered. When delivery could not be confirmed it runs `sent --uncertain`: the PR is never resent on its own and is listed under `uncertain` until the owner decides. A send-back that was not delivered keeps being listed.

### Showrunner: recovering a cloud builder

- `lib/cloud_recover.py` is new, with six verbs: `pushed` reads what the lane pushed, `assess` answers whether the lane is `working`, `unresolved`, `awaiting-handover`, `ask-to-push` or `stopped`, `ask` composes the request to push and hand over, `asked` records that the request went out, `successor` composes the replacement launch from the pushed work, and `message` composes the owner's notice.
- Its state is `cloud-recover.json`, beside the launch ledger.
- `cloud_parked.py send-back` has a new `superseded` list: a parked PR whose lane was replaced is listed there and never messaged.
- Recovery needs the session's listed state as input, which is a host action, and it never recovers a lane whose session reads working with recent activity.

### Cloud builds: cleanup and the reviewer pass at the gardening pass

- `lib/cloud_cleanup.py` is new, with three verbs: `plan` says whether a cloud lane's pull request has merged or closed and what to send its session, `record` records how that request went, and `branch` deletes the pull request's branch when the repository kept it.
- The advisor cleans up a cloud lane only after its pull request merges or closes, the same way for both. While the pull request is open, handed back or parked, nothing is cleaned up. The only step it asks of the owner is the archive prompt, and on a request that could not be confirmed it asks nothing; nothing reminds the owner about an unanswered prompt.
- The gardening pass has a new duty 8: it reads the reviewer pass for a project with a cloud setup, through the new `cloud_setup.py gardening` verb, and says the days left and the lapse date, with `Renew now` when the pass would lapse before the next pass is owed. The gardening record carries that line. Nothing reads the lapse date between passes.
- The label of the pass's list is now "The eight duties, a closed list."; duties 1 to 7 are unchanged.

### Cloud builds: lower-layer cleanup

- A cloud session can no longer write calibration through the tier-override writer or the migration movers; they refuse there.
- A reused process id no longer blocks recording a lane's outcome. This holds for lanes launched from now on: their record keeps the child's start time and command, and a process that differs from them is not the lane's child. Older lanes behave as before.
- The relay check no longer crashes on a timestamp with no zone; it skips that record. It also counts a send as an answer's only when the send opens with that answer's own header line, so a send with no header, or one that quotes another answer's id, is ignored.
- A relay name is now at most 64 characters, with odd characters in the account folder's name replaced by `-`, so a long or unusual folder name no longer stops the relay from starting.
- The owner's message about a finished lane's session is now conditional. It says there will be one prompt if the builder's session has a tool to remove itself, and that the session stays listed until the owner removes it by hand if it has none.
- A parked PR that is already closed or let through gets no renewal advice, and a newer park on a PR that was closed is recorded again. A cloud lane now records its account, so the renewal check no longer reads an explicit default config folder as a different account.

### Cloud builds: headless builders and the cloud container

- Cloud builders start in auto permission mode with the question dialog off (`--disallowedTools AskUserQuestion`), and the setup check session keeps neither.
- Every cloud launch prompt carries one standing-permission sentence from `rubric/launch-doctrine.md`'s new cloud-launch block.
- The setup text now installs `bubblewrap` and `socat` and, when the project has a `.python-version`, its pinned interpreter with `uv python install`. Each step logs `ok` or `FAILED` and never stops the script.
- The cloud builder reference now covers the headless rule, the container's limits, environment-only failures by a two-part test, per-round review findings on the PR, and an oversized review record.
- The wave watch's builder-note answer may also be posted on the issue as the durable record.
- The gardening pass's `Renew now` line now tells the owner to sign the reviewer in again if the date does not move.

### Vet slot: builder content in the slot span refuses

- `vet_slot.py write`, `check` and `handback` refuse with the new token `slot-span-foreign-content` when any other `superheroes:` marker line (a `superheroes:dod-table` table, for example) sits between the `advisor-vet` and `build-record` markers. The detail names the marker, and nothing is written. Before, `write` silently deleted that content along with the old slot text.
- A PR body that keeps its DoD table or other marked sections in that span must move them below the build-record marker before the advisor's write will run. The advisor's own slot text and the builder's reminder comment still write as before.

### Canon: the write helper and the chat-ruling record

- A project's advisor, and every other session, now writes Canon through `lib/canon.py`: `hold` for a ruling held on the collector, `append` for a new entry or held lines. Each takes a declared ground (`owner-call`, `principle`, `ceded-call` or `take-back`) and mints the id.
- The helper refuses, with `canon-stays-out` and the record's home, an entry whose declared ground is a go-word (launch, merge, release, tier, filing, force-push), a collector disposition, or filing or phase bookkeeping. It recognizes only a ruling that is a collector disposition, owner's words that are a bare go-word, and a ruling that records filing with an issue reference. An act written as a full ruling sentence under a valid ground is not caught, so the session's own ground and the advisor's vet still have to catch it. A project whose advisor logged those into Canon from a project memory should drop that memory; the refusal names where each belongs.
- A ruling given in chat now gets the standard chat-ruling record: one dated collector comment quoting the owner's words (`canon.py ruling-record --post` returns its permalink). An issue Anchor cites that permalink, so Canon is no longer the only reachable record of a chat ruling.
- Nothing already in Canon changes, and no sweep is owed. Until a project adopts this release, its advisor writes Canon by hand as before.

### The test role

- The review panel's test seat is now the test role. Its agent is `test-role`, and its findings file and the `Test` dimension are unchanged. The `test-reviewer` agent is gone.
- A `seatPins` entry under `test-reviewer` is read as the test role's pin, with nothing to rewrite. An explicit `test-role` pin wins.
- The test role asks for no test coverage outside the project's risk areas and raises no test-style findings.
- For a change that touches a risk area, the test role writes break-it tests. The review loop runs them in a throwaway copy of the change and keeps each one with the change once its finding is fixed.

### Configure: Risk and trust

- Item 10 is renamed "Risk and trust", and its slug `threatModel` is replaced by `riskAndTrust`. Callers of `project_config.py get --item threatModel` or `set --item threatModel` now get `unknown-slug`.
- `set --item riskAndTrust` takes one half per call: `{"threatModel": ...}` or `{"riskAreas": [...]}`. Setting `riskAreas` replaces the whole list. `get --item riskAndTrust` returns `effective.threatModel` and `effective.riskAreas`.
- A new reader, `lib/risk_areas.py touched --cwd . --path <path>`, says which risk areas a change touches. Its `riskAreas` is `set` (with `touched`) or `not-set` (with a `reason`: `missing`, `empty` or `unreadable`).
- An existing project's threat model carries over unchanged as the first half, and its risk areas start empty.
- The setup sitting lives in configure: set-up § 3.5, or view-and-tune's "Set up Risk and trust" for a project that is already configured.

### The owner's decisions: batches, sheets and the merge word

- Decisions come in three batches. Batch 1 holds what blocks work, in the chat and at the top of the index. Batch 2 holds decisions not tied to one PR, in the chat. Batch 3 is one sheet per PR, built after the first two are carried out.
- The click list is gone.
- The owner's word to merge is a saved "Merge" verdict on the PR's current sheet plus "done" in the chat. A chat message naming PRs is not the word.
  - A head that moves after its sheet was published is judged by the material-consequence line, and doubt counts as material. A move with no material consequence (a base update with no conflict, a mechanical bring-current, a craft fix) keeps the word: the sheet is republished carrying the verdict forward, with a dated note saying what moved and why it is not material.
  - A move that is material starts the verdict over: the sheet shows "This PR changed" and is unsigned. A PR opened after the word, or a layer linked onto a stack, is outside the word.
- A "Fix in a follow-up" answer is the word to file that follow-up.
- After the merge, the advisor writes the answers and the verdict back to the PR.
- Until a project upgrades, its advisor keeps the click list and the chat merge word.

### Review: learning from escapes

- The misses log takes a fourth kind of miss, the review escape: a bug traced to a PR that had a review. The act that finds it logs it, links the PR's review record, and marks it missed or seen and left.
- Each reviewer seat and the review record writer gets a keep-or-retire entry. A seat is judged on what it caught.
- The gardening pass brings calibration proposals in batch 2. A loosening is shaped like a tightening. A change is applied only on the owner's yes and is recorded in Canon.
- Counting starts at the adoption day, so no seat is judged on reviews from before it.
- A complaint that a review took too long gets an answer about the calibration, never a faster loop.

## 0.42.0

### Before you upgrade

- Finish or discard any in-flight review session that holds owner guidance over 2000 bytes, or a fix batch whose guidance, as rendered in the fixer order (each finding's header and quoting included), comes to more than 8000 bytes. Four guidances of about 1,900 bytes each are already enough. Under 0.42.0 its next fixer order refuses instead of carrying cut or missing guidance.
- After upgrading, run configure once. `rubric-version` moves from 10 to 11, so each project's review profile reads as behind until configure refreshes it.
- Launches without `iphoneCheck` behave exactly as before. Nothing else needs doing before you upgrade.

### Review: pinning an external identifier

- Review-base rule 6 now excepts a name whose spelling is fixed outside the repository (a config key, an env-var name, a query parameter, a marker another tool reads): one test pins its literal, and a review seat no longer flags that pin as a copy or as restating the constant. CONVENTIONS §11.3 is the one home of the exception and its reason; the bite-proof rubric and the test-reviewer's literal-pin check point there.
- `rubric-version` in `rubric/review-base.md` moves from 10 to 11, so a project's review profile reads as behind until configure refreshes it.

### Canon: what stays out

- Canon's contract has a new section, What stays out, and where it goes, and a test in What Canon holds. Read both before writing an entry.
- An entry has new rules in An entry (one ruling per entry, scope honesty, UTC dates and times, narrowing an earlier decision) and a new subsection, Rulings that approve wording kept elsewhere.
- Append only, and supersession has a new subsection, Retiring a misfiled entry. Entries a project already merged owe no clean-up.
- `migrate-material-line`'s default `--date` is now the UTC date, not the local date.
- Showrunner duty 2's supersession notice also covers a retirement.

### Launcher: the iPhone check

- New optional premise key `iphoneCheck`, a bool. A launch whose premise carries a non-bool value (`"yes"`, `1`) refuses with `premise-iphone-check-invalid` before anything is created. `false` and absent both mean the check is off.
- With `iphoneCheck: true`, the launcher creates exactly one new phone for the launch, named `superheroes-<launchId>`: an iPhone 17 on the newest installed iOS runtime. The phone is created just before the reservation, outside the ledger lock, and its ID is recorded as `iphoneId` on the `reserved` record. A phone that cannot be created, or output that is not a simulator ID, never fails the launch; the lane spawns without a phone.
- The builder's environment gains two variables. `SUPERHEROES_IPHONE_ID` is the phone's UDID, or `none` when no phone was made. `SUPERHEROES_DEVICE_HUB` is `available` or `unavailable`. Both are always scrubbed from the environment the launch inherits, so a launch without the check never passes them on, and a launch issued from inside an iPhone lane never hands its phone to a lane that has none.
- When Device Hub is not running, the launcher opens it with `open -g -b com.apple.dt.Devices`, which does not bring it to the foreground, and waits up to ten seconds for it to appear. If it does not, the variable reads `unavailable` and the lane still spawns. The launcher never quits Device Hub and never shuts down or erases a simulator. The only simulator it ever deletes is the phone its own launch just made, when the reservation refuses before writing the record.
- Phone creation and the Device Hub check together run under their own 90-second ceiling, and the launch's own deadline is extended by exactly the time they took. Turning the check on never makes a launch time out that would have started without it.
- The launch fold gains two keys on every lane: `iphoneCheck` (a bool, false when the premise does not ask) and `iphoneId` (the UDID, or `None`). A `reserved` record whose `iphoneId` is malformed, or is present without `iphoneCheck: true` in its premise, makes the fold refuse with `fold-bad-field:reserved:iphoneId`. An older fold ignores the new field.
- The launch result gains an `iphone` key when the check is on. On success it is `{"id": <udid or None>, "deviceHub": <value>}`. When the reservation is refused before the record is written, it is `{"id": <udid>, "recorded": false, "deleted": <bool>}`. When the reservation's append fails, it is `{"id": <udid>, "recorded": "uncertain"}`, and the phone is kept.

### Pilot: the iPhone check

- The pilot drives the lane's phone through `lib/iphone_check.py`, a stdlib-only CLI. Its verbs are `preflight`, `boot`, `open`, `drive`, `shot`, `read`, `judge` and `render`. Each prints one JSON object and exits 0 when its `ok` is true. The rules live in `skills/test-pilot-execute/reference/execution-steps.md` § The iPhone check.
- The check runs when `SUPERHEROES_IPHONE_ID` or `SUPERHEROES_DEVICE_HUB` is in the lane's environment (the launcher sets both for an iPhone launch), or when the issue's done-definition names an iPhone check. It needs no browser MCP, so a lane without a browser tool still runs and posts it.
- Readings come from the page. A development-only reporting script on the page posts each reading as JSON to the loopback address in the page URL's `superheroes-reading` query parameter, and `read` listens there for one call. A password field's value is never sent.
- A check that cannot run says so in the results with `iPhone check did not run — <part>: <reason>`, where `<part>` is `browser check`, `installed-app check` or `whole check`. A lane with no phone reads `iPhone check did not run — whole check: no phone for this lane`. Every screenshot and reading carries six labels: `phone`, `model`, `iOS`, `page`, `where`, `source`. A check that did not run never holds the PR.
- A project whose page has no reporting script gets `iPhone check did not run — whole check: the app lacks its reporting script`.
- New guidance for a project adding its reporting script: `skills/test-pilot-init/reference/reporting-script.md`, reached from the test-pilot set-up.
- Nothing changes for lanes launched without the check.

### Review driver: oversized owner-gate guidance refuses

- A `fix-with-guidance` disposition whose guidance is over 2000 bytes (stripped UTF-8) is refused at `present-judgment` submit with the new token `gate-guidance-oversize`; nothing folds and the owner resubmits shorter guidance. On the library `run_loop` path, which has no submit, the fold parks `cannot-certify` with the same token.
- The fixer order no longer truncates guidance and no longer carries the `bytes withheld` line. A render that meets guidance over 2000 bytes refuses with `order-render-refused:gate-guidance-oversize`.
- The ruling path (`rule --file`) now measures stripped text, as the gate does, so guidance that is over 2000 bytes only through surrounding whitespace no longer refuses with `ruling-guidance-oversize`.
- The 8000-byte aggregate cap refuses rather than leave any guidance out. A `present-judgment` submit whose fix batch would carry more guidance than one order's 8000 bytes, counting guidance carried from earlier rounds and rulings, is refused with `gate-guidance-aggregate-oversize`; nothing folds and the owner resubmits shorter. On the library `run_loop` path the fold parks `cannot-certify` with the same token. The measure is the whole batch as one order, so it can refuse a batch the fixer would have split across orders. A render that would still overflow refuses with `order-render-refused:gate-guidance-aggregate-oversize` (or `order-render-refused:ruling-guidance-omitted` when the overflow reaches guidance from a ruling), and no order carries the `not rendered in full` line.
- A session that already folded guidance over 2000 bytes now refuses its next fixer order render with `order-render-refused:gate-guidance-oversize`. A session whose fixer order was already emitted under the old driver, with the `bytes withheld` line or the `not rendered in full` line, should be discarded, not replayed.

### Showrunner: iPhone lanes

- The advisor's launch rule: when the issue's done-definition names an iPhone check, the launch premise carries `"iphoneCheck": true`. The premise names no place to check.
- A new vet row, the iPhone-evidence row, grades each piece of iPhone evidence valid or invalid, and whether the check is complete when the issue names it. The vet receipt gains a triggered-fields row for it.
- New helper `lib/iphone_reap.py` with verbs `phones` and `reap`, both taking `--repo-root` and `--issue`. `reap` deletes a finished lane's phones and writes one `evidence` amendment with value `reap` per phone-carrying launch. There is no new record or amendment kind, so older builds read the ledger unchanged.
- Nothing to do before upgrading.

## 0.41.0

### Before you upgrade

- A project gains `canon.md` the first time a session records a ruling, and an in-repository project also gains a one-line `.gitattributes` beside it.
- A caller that invokes `/superheroes:review-spec` or the deleted `spec_loop_plan` module must switch to discovery's spec checks.
- A caller that invokes `/superheroes:audit-debt` must switch to `/superheroes:guardian`, which replaced it; the reviewer agents no longer take a whole-repo audit mode. The guardian's dependency lens scans Node and Python projects only; a Rust or Go project must run `cargo audit` or `govulncheck` itself, which `audit-debt` used to run when installed.
- A caller that imports `lib/escalation.py` or runs `lib/escalation_resolve.py` must stop; both are deleted.
- **Move configure item 13 into Canon** when you adopt this release: run `python3 -B <plugin root>/lib/project_config.py migrate-material-line --cwd .` from the repository, on the branch the change should ride if Canon lives in the repository. Until you run it, item 13 behaves as before.
- A spec already in review when a project adopts this release finishes on the path it started on unless the owner says otherwise.

### Canon: the record of the owner's decisions

- New contract doc `rubric/canon-contract.md`: what Canon holds, how an entry is written, how sessions read, write and merge it.
- New verb `definition_doc.py canon --root <root>`. It prints one JSON line with five keys: `path`, `home`, `gitRoot`, `exists` and `defaultRef`.
- The issue contract's ruling anchor may now cite a Canon entry by its id.
- Owner stamp for the anchor-resolution amendment: the owner's approval of the spec `aligning-on-what-to-build-6da1ee` on 2026-10-04.

### Configure: who it's for, item 13 in Canon, the spec-reviewer seat

- New configuration item 14, slug `whoItsFor` (in `projectConfiguration`), "Who it's for and what it's for". It has no plugin default and is listed after item 10. Set-up asks for it as its own step.
- Item 13 (`materialConsequenceLine`) can hold the marker `{"canon": "standing-rulings", "migratedOn": "<date>"}`. A read of it reports `source: "canon-pointer"`, and `set` on it then refuses `material-line-in-canon`. To record a new example, write a standing ruling in Canon.
- New verb `project_config.py migrate-material-line --cwd . [--root R] [--session ID] [--date YYYY-MM-DD]`. Its result keys are `action` (`migrated`, `already-adopted`, `pending-default-branch`, or `refused`), `reason`, `detail`, `entries`, `skipped`, `canonPath`, `canonHome`, `commit`, `fetch` and `sanitized`. Its refusal reasons are `profile-absent`, `profile-unparseable`, `profile-structurally-ambiguous`, `behind`, `malformed-value`, `session-id-malformed`, `date-malformed`, `canon-lookup-refused`, `canon-git-root-not-a-repo`, `canon-dirty`, `canon-default-probe-failed`, `canon-commit-failed`, `canon-write-failed`, `canon-id-conflict`, `material-line-changed-during-migration`, `material-line-changed-since-migration`, `canon-lock-contended` and `marker-write-failed`. The action `pending-default-branch` has a null `reason`. It means the Canon entries are committed on the current branch and the default branch does not yet hold every ruling, so item 13 keeps its value. When Canon lives in the repository the move always finishes in two steps, wherever the project's calibration lives, unless the entries are already on the default branch; a repository with no origin default branch stays pending until it has one holding them. Run the move again after the branch lands to write the marker; that run commits nothing new. When Canon lives in the project store, the move finishes in one step. Once the first step has run, item 13's examples cannot change until the move finishes: finish the move first, then record any change in Canon as a new ruling.
- New key `enginePreferences.specReviewer` (an engine token, no model) and new verb `core_md.py write-spec-reviewer --cwd .`. The verb refuses a value that is not a known engine with `spec-reviewer-unknown-engine`; its own write failures report `spec-reviewer-round-trip-refused` and `spec-reviewer-write-failed`. `load_engine_prefs` gains `specReviewer` and `invalidSpecReviewer`.
- `core_md` confirm now keeps `enginePreferences` when it confirms a provisional calibration. Before, it dropped them.
- New `core_md.write_project_config_item_if`, a compare-and-swap write of a single item. It refuses with `item-changed` when the item no longer holds the expected value.

### The three spec checks

- New reference doc `skills/architect-discovery/reference/spec-checks.md`: the three checks discovery runs on a written spec, their reviewer seat, their rounds and their running record.
- New verb `core_md.py spec-reviewer-seat --cwd . --author-engine <engine>` (optionally `--root R`). It is read-only and prints one JSON line with the keys `ok`, `engine`, `model`, `effort`, `family`, `authorEngine`, `authorFamily`, `sameFamily`, `source`, `configured`, `configuredState`, `configuredReason` and `seat`. `source` is `configured`, `cross-family-installed` or `same-family-fallback`. `model` and `effort` are the registry's brief-check cell for `engine`, and `seat` is the bundle to pass to `dispatch-review --mode brief-check` as `--seat`. When `--exclude-engine` (repeatable) leaves no usable engine, it prints `{"ok": false, "reason": "no-usable-reviewer", ...}` with no `engine` or `seat` rather than returning an excluded engine. An unknown `--author-engine` is a usage error (exit 2).
- New verb `definition_doc.py grounding-base --root <root> --dest <dir>`. It fetches the project's default branch and adds a detached worktree at its tip in a new directory. Success prints `ok`, `ref`, `sha` and `path` and exits 0. A refusal prints `ok` (false), `reason` and `detail` on stdout, exits 1 and creates nothing. Its seven refusal reasons are `grounding-base-not-a-repo`, `grounding-base-no-origin`, `grounding-base-default-unknown`, `grounding-base-fetch-failed`, `grounding-base-dest-exists`, `grounding-base-dest-inside-repo` and `grounding-base-worktree-failed`. Release the worktree afterwards with plain `git -C <root> worktree remove <dir>`.

### review-spec retires; every spec gets the three spec checks

- `/superheroes:review-spec` is removed. Discovery runs the three spec checks on every spec (`skills/architect-discovery/reference/spec-checks.md`); there is no separate spec-review command to call.
- Removed lib modules, with nothing replacing them as CLIs: `lib/spec_loop_plan.py` (its `plan`, `record` and `decide` verbs) and `lib/doc_focus_flags.py`. Both are deleted.
- The spec review weight call is gone: no light-or-full call decides how a spec is reviewed. Package reads keep their weight call. Code review's light, full and micro lanes are unchanged.
- The spec's review gate keeps `pending`, `changes-requested` and `passed`. Discovery now records `changes-requested` when the owner asks for changes, and the stale-approval reset (`gate_write.py --mode reset`) is called from spec-checks.md § The review gate. Only the owner's approval writes `passed`.
- Owner stamp for this change: the owner's approval of the spec `aligning-on-what-to-build-6da1ee` on 2026-10-04.

### The advisor's spec vet hands findings back; discovery asks for approval

- The advisor no longer tells the owner a spec is "ready for your approval". Its vet checks the spec against the repo, the other approved specs and Canon, never edits the spec, and returns every finding to discovery in a vet record: a comment on the spec PR marked `<!-- superheroes:spec-vet -->`, or `vet-record.md` beside a stored spec. Discovery's final sheet asks for approval.
- Discovery's step 8 now waits for the advisor's newest vet record to be clean for the current spec, as `skills/showrunner/reference/spec-vet.md` § How discovery learns the vet is done says, instead of waiting for "ready for your approval".
- After the owner approves and says the final sheet is done, the advisor adds the breakdown to the same spec PR (or beside the stored spec) and vets it; one merge word covers both, and the issues file as it merges.
- An owner ruling the advisor receives goes to Canon on a pull request it has open; with none open, it is held in a comment marked `<!-- superheroes:canon-held -->` on the project's standing proposals collector until the next pull request the advisor opens.
- Owner stamp for this change: the owner's approval of the spec `aligning-on-what-to-build-6da1ee` on 2026-10-04.

### Review sheets: answers match the card, the context is the sender's, and discovery sends sheets

- A sheet data file's card `context` is now a list of sections, each `{"title": ..., "blocks": [...]}`, where a block is exactly one of `{"paragraph": ...}`, `{"bullets": [...]}` or `{"quote": ...}` (`theme/sheet.schema.json`, `$defs/section` and `$defs/block`). The fixed `now`, `whyOwner` and `exactText` fields are gone, and a data file that still carries them is refused with its card named. The schema id stays `superheroes-sheet/1`.
- A card with options offers one button per option and **Something else**, and nothing more; a card without options offers **Aligned** and **Discuss**. A stored answer (`answers/<card id>`) may now be `"something-else"`, with `optionId` null. A stored Aligned or Discuss on a card that now has options shows as unanswered, with its note kept; a session reading answers treats it as unanswered and asks, and treats Discuss and Something else as open for chat (`theme/review-template.md` § How answers come back).
- The sheet's yellow app bar scrolls away with the page. Its count and the phone's folded row count Aligned and picked options as settled, and Discuss and Something else as open for chat.
- `lib/sheet_prose.py` prints each card's context sections and offers the same answers as the sheet.
- Discovery now reaches the owner through sheets. It sends remainder sheets for the calls its spec checks leave, keeps them in a `sheets/` folder in the work item, asks whether the spec is ready for vet as its own word, and then opens the spec PR (or hands over the stored spec). After a clean vet it sends a final sheet. Approval needs the owner's saved Approve on the published revision, the owner saying in the chat that the sheet is done, and no answer on the sheet that changes the spec. Discovery's step 8 and `skills/architect-discovery/reference/sheets.md` carry the rest.

### audit-debt retires

- The `audit-debt` skill is removed, along with its entry in the Codex manifest's skills list. `/superheroes:guardian` is the repo-health sweep that replaced it.
- The reviewer agents (`code-reviewer`, `security-reviewer`, `architecture-reviewer`, `test-reviewer`) no longer carry an `audit-debt` mode bullet, and `premortem-reviewer` no longer notes that `audit-debt` does not dispatch it. The full dependency CVE and advisory sweep that `security-reviewer` deferred now points to `/superheroes:guardian`, which covers Node and Python dependencies only.
- The `audit-report` decision-point carrier is removed from the carrier registry.

### The escalation rubric defers to the owner-vs-craft line

- `rubric/escalation-base.md` (escalation-version 5) points at `rubric/owner-vs-craft-line.md` for whose call a choice is, and keeps PROCEED / NOTIFY / GATE as how a call is disclosed: PROCEED and NOTIFY are a craft call recorded for the owner's veto (NOTIFY keeps its undo path and expiry); GATE is an owner call or a hard-floor action, written down and handed back. The hard floor list is unchanged.
- The rubric's routing grounds of its own (where the ground truth lives, reversibility × confidence) and its precedence over a skill's prose are removed.
- `lib/escalation.py` and `lib/escalation_resolve.py` are deleted with their tests and the `eval/escalation/` fixtures. A caller of `escalation_resolve.py` must read the rubric instead.

### Guardian dead-code ids are repo-relative

- Dead-code candidate ids and their stored `path` no longer carry the checkout's absolute path, so a sweep from a different checkout no longer reports every carried dead-code hit as new.
- **One transition sweep** for a baseline written with absolute ids: it reports every current dead-code candidate as new, once, and every old absolute-keyed id as resolved. The old checkout folder is not guessed, because a wrong guess could hide a finding. That sweep stores repo-relative ids, and from the next sweep on the dead-code drift is real again, from any checkout. If one ecosystem's tool cannot run on that sweep (a partial sweep), its old absolute ids are carried unchanged and make the same one-time transition on the first sweep where that tool runs.

## 0.40.0

### Before you upgrade

- **Finish or abandon in-flight claude write runs.** A claude write run opened under 0.39.0 refuses its continuation, because its stored sandbox settings lack the new allow rules; open a fresh dispatch. No setting is rewritten.
- **Claude write sandbox defaults widen for every project:** `npm`, `npx`, `node`, `pnpm`, `yarn` and `ps` run without a prompt (`ps` stays blocked by the sandbox itself), writes under `/tmp` are allowed, and on macOS localhost binding is on (it also allows a bind on 0.0.0.0). Unix-domain socket binds under `/tmp` stay denied. There is no switch back.
- **Size count:** every project's count now leaves package-manager lockfiles out (listed, with their line counts). A project that wants other paths left out sets `sizeExclude` through configure; nothing else is excluded until it does.
- **Implementer dispatches:** to get the size tripwire reported at every fold, pass `--size-base` and `--size-line` on each `dispatch-write` (workhorse dispatch doctrine). A run opened without them, including one opened under 0.39.0, folds as before plus `sizeTripwireAbsent`.
- **Stack layers:** stacks opened on 0.39.0 or earlier keep their "part of" layer links until their PR bodies are edited. A project that already ran "a layer PR closes its own sub-issue" as a recorded override can drop the override.
- **Verify command:** if your calibrated verify command is your full gate, consider changing it to your fast iteration check through configure's "Change the verify command". Existing calibrations aren't rewritten.

### dispatch-write reports the size tripwire at fold

- `dispatch-write` takes two new flags, `--size-base <commit>` and `--size-line <non-negative integer>`. Pass both on every implementer dispatch, launch and continuation. The runner counts the worktree against the base at fold: committed, uncommitted, and untracked files, read-only.
- A folded write run gains `sizeTripwire`. Counted: `{"status": "ok", "base", "line", "tripwireCount", "crossed", "barCount", "deletedFiles", "binary", "untrackedRepos"}`, plus `barExcluded`, `lockfilesExcluded` and `pathsExcluded` when reported; `crossed` is `tripwireCount > line`. Not counted: `{"status": "indeterminate", "base", "line", "reason"}`, plus `detail` when given.
- Five new open-time refusals, reason `unrunnable`, each opening nothing: `size-inputs-incomplete`, `size-line-invalid`, `size-base-not-an-object-id`, `size-base-unresolvable`, and `size-inputs-mismatch` (a continuation passing different values than the run opened with).
- A run opened without the flags, including one opened by an older plugin, folds with `sizeTripwireAbsent: "size-inputs-not-supplied"` instead of `sizeTripwire`. Passing the flags on a later continuation of such a run does not refuse; the flags are ignored. A review run carries neither key.
- Commits the orchestrator types itself are not counted by this, so the builder still counts at each commit.

### Configure advice: the verify command is the fast iteration check

- Configure now advises that the calibrated verify command be the project's fast iteration check (lint, types, the tests the change touched), not its full gate. A build re-runs the verify command after every review fix round and on the final head.
- Setup's verify-command detection now prefers a fast-check script the project already defines; when only a full gate is found, it proposes that and discloses that the owner can replace it.
- Workhorse §8 now says the project's full local gate runs at most once per build, at the final head, and not at all when CI already passed that head; CI is the final word on the suite.
- Existing calibrations are not rewritten. A project whose verify command is its full gate keeps paying for it on every run until its owner changes it, through configure's "Change the verify command" tune item (an explicit `verifyCommand` edit).

### Size count: lockfiles and project-listed paths are left out

- The size count (`lib/size_count.py`) now leaves common package-manager lockfiles out of both `tripwireCount` and `barCount` for every project: `package-lock.json`, `npm-shrinkwrap.json`, `yarn.lock`, `pnpm-lock.yaml`, `bun.lockb`, `uv.lock`, `poetry.lock`, `Pipfile.lock`, `Cargo.lock`, `Gemfile.lock`, `composer.lock` and `go.sum`, matched on the file's base name at any depth. They are listed under the new `lockfilesExcluded` result key (`[{"path", "lines"}]`), present only when non-empty.
- New optional `sizeExclude` key in the `superheroes-core` block of `core.md`: a list of repo-relative globs matched with `fnmatch` against the path, where `*` also crosses `/`. Set and viewed through configure. Matching paths are left out of both counts and listed under the new `pathsExcluded` result key (`[{"path", "lines", "glob"}]`, the first matching glob), present only when the key is declared (`[]` when nothing matched).
- Refusals at read and write: `size-exclude-malformed`, with items `size-exclude-not-a-list`, `size-exclude-entry-not-a-nonempty-string` and `size-exclude-entry-absolute`. On write only: `size-exclude-input-unparseable`.
- `size_count` itself now refuses with `ok: false` and `size-exclude-malformed` (with the `malformed` items) or `size-exclude-unreadable` (with a `detail`) when `core.md` holds a bad or unreadable `sizeExclude`, instead of counting.
- Who sees a change: every project whose diffs touch a lockfile. Only projects that set `sizeExclude` see changes in what else counts. A project wanting test-pilot plans excluded lists `.claude/test-pilot/**` itself.
- The profile schema version is unchanged, so an older plugin that re-calibrates from scratch can drop the key.

### Stack layers close their own sub-issues

- A stack-layer pull request now opens with `Closes #<its own layer sub-issue>` and names the feature issue only with "part of". GitHub shows the link natively and closes the layer's sub-issue when the layer lands on the default branch. No layer merge closes the feature issue. The rule's home is `rubric/native-stacks.md` § Each layer is a sub-issue, item 6.
- The advisor's post-merge step changes from closing each layer sub-issue by hand to reading back that each landed layer's sub-issue is `CLOSED`, closing any GitHub did not close. Every landed layer's sub-issue still gets the merge receipt comment. The feature issue's close stays the advisor's manual step, with its receipt.
- Stacks opened on 0.39.0 or earlier keep their "part of" layer links until a builder or the advisor edits those pull request bodies; the advisor's read-back closes any sub-issue GitHub did not close. A project that already runs this shape as a recorded override can drop the override once it adopts this release.

### Claude write sandbox: node toolchains, localhost and /tmp by default

- The claude write channel now allows the `npm`, `npx`, `node`, `pnpm`, `yarn` and `ps` command families by rule. A rule only skips the approval prompt; the sandbox still confines the command.
- Two defaults are on for every project, with no calibration: localhost binding (macOS only; it also allows a bind on 0.0.0.0), and writes under `/tmp` and `/private/tmp`.
- Still denied: the network beyond the calibrated domains, writes outside the worktree, the git dirs and the temp dirs, writes to `.git/hooks`, the git config files and the worktree pointer files, the runner's own state (the run dir, the supervisor journal root, the worktree lease and the launch ledger root, denied at run open so the `/tmp` default cannot reach them), WebFetch and WebSearch, and any unsandboxed fallback.
- Unix-domain socket binds under `/tmp` stay denied: the runtime's socket grant is a path prefix that would also let a sandboxed command connect to any host process's socket there. A tool that binds a socket in `/tmp` needs a project-side setting (for example mongod `--nounixsocket`, or passing `TMPDIR` through).
- `ps` is still blocked by the sandbox itself, and the `--requires-process-listing` refusal is unchanged.
- The run-opened record gains `claudeWriteSandbox.tmpWriteRoots` and `claudeWriteSandbox.localBinding`, resolved once at open. A record without them emits neither default. Its `claudeWriteSandbox.denyWrite` also lists the runner-state paths above; a run dir, journal root, lease path or ledger root whose resolved path carries a glob character refuses `engine-config:sandbox-roots-unresolvable` at open.
- There is no switch back to the stricter posture; none was asked for.
- Codex and Cursor are unchanged.
- **Finish or abandon in-flight claude write runs before upgrading.** A run opened by an older plugin refuses its continuation, because its stored settings lack the new rules.

## 0.39.0

### Before you upgrade

- **Finish or abandon in-flight claude write runs opened under 0.38.0** before upgrading. A 0.39.0 runner refuses their continuation (see the write-channel section below).
- A project without `sandboxAccess` stays offline. The one default change is the write channel's new Python command allowances (below); nothing else needs action.

### Claude write channel: implementers can run their own Python tests

- Sandboxed Claude implementers now run the commands their orders name for Python tests. Before, python `-X` flags (including the pinned gate command `scripts/pinned-python -B -X pycache_prefix=… -m pytest …`) and `; echo "exit=$?"` were refused with "This command requires approval", and implementers handed back untested work. The channel now allows the `python`, `python3`, `pytest`, `scripts/pinned-python` and `echo` command families by rule. The sandbox still denies the network, writes outside the build roots, and writes to the git hooks and config.
- Still refused: an env-var prefix outside the harness's safe list (`FOO=1 cmd`, `export FOO=1 && cmd`). Set the variable inside the test, or use Python's own `PYTHON*` variables.
- Every project's claude write sandbox settings, configured or not, gain these `permissions.allow` rules; nothing else in the default settings changes.
- On a machine whose managed Claude Code policy excludes one of those commands from the sandbox, that command now runs outside the sandbox without a prompt, as the policy says.
- **Finish or abandon in-flight claude write runs before upgrading.** A claude write run opened by an older plugin refuses its continuation (its stored sandbox settings lack the new allow rules, so the spawn argv check fails); open a fresh dispatch.
- The channel no longer leaves empty `.claude/.cc-writes` directories in the build worktree. They are swept when the run folds, and the folded result gains `ccWritesSweep`. A run that is abandoned rather than folded can still leave them.

### Claude write sandbox: four access options, offline by default

- The sandbox is still offline by default. A project without `sandboxAccess` sees byte-identical sandbox settings.
- A new top-level key, `sandboxAccess`, in `core.md`'s `superheroes-core` JSON block opens access. It has four optional fields: `allowedDomains` (a list of hostnames), `localPorts` (true or false), `localSockets` (true or false), and `extraWritePaths` (a list of absolute paths). A missing key, a missing field, or an absent `core.md` is all off. Set it through configure's view-and-tune; `configure_view.render` shows a `### Sandbox access` block.
- The run-opened record gains `claudeWriteSandbox.access`, the resolved values read once at open. Continuations and spawns reuse it, so a calibration edit does not change a running run. A run opened by 0.38.0 has no such field and continues as all off.
- Two new open-time refusals, each opening nothing: `engine-config:sandbox-access-malformed`, and `engine-config:sandbox-access-unreadable` for a `core.md` that exists but cannot be read, parsed, or resolved. An absent `core.md` is all off, not a refusal.
- Malformed values are refused when the calibration is read, each item naming its field, its reason, and the accepted shape. The reason tokens are `sandbox-access-not-an-object`, `sandbox-access-unknown-field` (a misspelled key is refused, never ignored), `sandbox-access-not-a-list`, `sandbox-access-domain-invalid`, `sandbox-access-not-a-bool`, `sandbox-access-path-not-absolute`, and `sandbox-access-path-is-root`.
- The profile schema version is unchanged, so an older plugin that re-calibrates from scratch can drop the `sandboxAccess` key.

### Review panels consider every installed cross-vendor engine

- Review composition now probes every cross-vendor engine whose CLI is installed (`codex`, `cursor-agent`) plus any a calibration role names, not only the role-named ones. An installed engine that fails its probe stays out of the panel.
- A project with cursor or codex installed but named by no role now gets that engine's seats, at its usage cost. To keep an engine off the panel, uninstall its CLI or pin the seats you need held.
- `compose-liveness`'s `crossVendorEngines` now reports that set. `run`'s `crossVendorEngines` is unchanged.
- A liveness receipt written by 0.38.0 that lacks a newly considered engine re-probes once.

## 0.38.0

### Before you upgrade

- **A project with no implementer setting now gets the sandboxed Claude implementer.** `enginePreferences.implementation` unset (or `claude`) now runs implementer orders through the sandboxed Claude write channel: no network, offline uv, `ps` blocked. Orders whose verification needs the network, uncached Python dependencies or `ps` fail or are refused up front. To use another engine, set `implementation` to `cursor` or `codex` before upgrading.
- **Rename `sonnet-5` pins to `sonnet-5.5`.** A pin or config naming `sonnet-5` is refused as unregistered.
- **Finish or abandon in-flight claude write runs first.** A claude write run opened by an older plugin, or one journaled under `sonnet-5`, cannot be continued; open a fresh dispatch.

### Wave watch: a missing launch ledger refuses

- An arm against a resolved ledger root whose ledger file does not exist now refuses `ledger-unreadable` instead of returning a clean `timer`. A ledger file that exists but holds no records stays clean.
- Every `ledger-unreadable` refusal from `run`, `watch_arm` and `loop` now carries `ledgerPath`, the path the watcher read.

### Claude write channel: a sandboxed shell

- The claude write argv is now `claude -p --model <tok> --effort <effort> --output-format stream-json --verbose --permission-mode acceptEdits --restricted --tools Bash,Edit,Write,Read,Grep,Glob --strict-mcp-config --settings <inline JSON>`, then `--json-schema` at run-open. It replaces the edit-only argv with no shell. The review argv is unchanged.
- The run-opened record gains `claudeWriteSandbox`, the writable roots resolved once at open. Read it there; continuations and spawns reuse it.
- Four new refusals: `engine-config:sandbox-roots-missing`, `engine-config:sandbox-roots-unresolvable`, `engine-config:sandbox-uv-cache-unresolvable`, and `engine-config:sandbox-process-listing-unavailable`. The two `-unresolvable` refusals open nothing.
- `dispatch-write` gains `--requires-process-listing`. Pass it when the order's verification lists processes; a claude write then refuses `engine-config:sandbox-process-listing-unavailable` before any run opens. Codex and cursor ignore it.
- A claude write run opened by an older plugin cannot be continued: it refuses `engine-config:sandbox-roots-missing`. Open a fresh dispatch.
- Sandbox limits: the network is off, uv runs offline (`UV_OFFLINE=1`, so dependencies must already be in the uv cache), `ps` is blocked, and the sandbox's per-user temp dir stays writable (`/tmp/claude-<uid>`), where other Claude sessions' scratch can live.

### Registry: the sonnet row is sonnet-5.5

- The registry id `sonnet-5` is now `sonnet-5.5`, and the alias record reads `sonnet → claude-sonnet-5-5` (harness 2.1.284).
- A pin or config naming `sonnet-5` is refused as unregistered. Name `sonnet-5.5`.
- A run journaled under `sonnet-5` is refused at continuation (`run-dir-seat-mismatch`). Open a fresh dispatch, the same rule the earlier `opus-5` to `opus-5.5` rename followed.
- The `sonnet` dispatch token is unchanged.

### Implementer routing: claude means the sandboxed channel

- `enginePreferences.implementation: claude`, which is also the default when it is unset, now sends implementer orders through `dispatch-write --engine claude`, the sandboxed channel. Before, `claude` meant a native Claude subagent.
- What changes for an unconfigured project: implementers move from native subagents with network access to a sandboxed Claude CLI with no network, offline uv, and `ps` blocked, and every order now leaves a runner journal and `--expect-item` grading.
- To keep cursor or codex as the implementer, set `implementation` to that engine; nothing else changes for those projects.
- `seat_map compose --implementation-engine claude` now reads author family `anthropic` whatever the host model; before, it took the host's family.
- On a known non-Claude host with a claude implementer, the host's family is also excluded from the lens and grounding seats, because review-code's native fixer writes as the host family (degradation `maker-family-split`; `secondary-maker-seated` when no other family is live). Two known limits ship open, owner-accepted: the diversity check still counts the excluded host family as available, so a correct single-family panel is flagged `critical-diversity` (F1); and certification does not refuse a `secondary-maker-seated` seat (F2). Claude hosts are unaffected.

## 0.37.0

### Before you upgrade

- **Update the Codex CLI to 0.159.0 or later.** The codex default is now `gpt-6.1-sol` (GPT-6.1
  Sol) in every codex seat, at each seat's existing effort. An older CLI is refused at preflight
  with `codex-cli-too-old`, before any codex seat runs; Codex CLI 0.158.0 and older cannot dispatch
  `gpt-6.1-sol` under a ChatGPT account.
- **A `gpt-6-sol` pin keeps working.** `gpt-6-sol` is now pin-only, like `gpt-5.6-sol`: a pin runs
  it at the pinned role's own effort, and no default names it. A `gpt-5.6-terra` pin is still
  refused, and the refusal now names `gpt-6.1-sol` as the replacement.

### Control probe: plant detection

- The planted-defect control probe counts a Critical finding on the planted file at a line inside the planted hunk as catching the plant, alongside a finding that names `verify_submission`; a finding on another file, outside the hunk, or below Critical does not count.

### Engine dispatch: result rewrites, dirtied paths, attempt telemetry

- A native result file rewritten with different valid content before the deadline is now admitted. The completion stamp follows the latest content observed at or before the deadline. Content first seen after the deadline still forfeits `result-completion-payload-mismatch`.
- A `worktree-dirtied-by-attempt` forfeit now carries `dirtiedPaths`: `status`, `paths`, `headMoved` and `truncated`, or `status: indeterminate` with a `reason`. It lists paths whose git status changed plus paths the attempt committed. An edit to a file already dirty at open whose status did not change is not listed.
- Every `attempt-ended` journal record now carries `hostLoadAtOpen`, `hostLoadAtEnd` (1/5/15-minute load, or `null`) and `commandTime` (cursor stream tool and shell seconds, or `null`), and `engine-started` carries `hostLoadAtOpen`. The 900 s default timeout is unchanged.

### Size counter: test-support directories

- The size counter (`lib/size_count.py`) now treats files under a `test-utils`, `test_utils`, `testutils`, `test-helpers`, `test_helpers` or `test-support` directory (any case) as test code, so hand-written test doubles there no longer count toward the non-test size.

## 0.36.0

### Cursor dash-free native result handoff

- Cursor attempts whose canonical native result path contains a run of two or more dashes (`--`)
  now name a dash-free symlink path to that file in the prompt's result line (the bytes still land
  in the run directory at the canonical path).
- The `engine-started` journal record may carry `nativeResultHandoffPath` alongside
  `nativeResultPath` when that handoff is used.
- A new pre-spawn refusal token `native-result-path-unsafe` may appear on cursor attempts when the
  runner cannot create a safe handoff path.
- A killed or interrupted attempt can leave a dangling `superheroes-result-*` symlink in the temp
  directory; deleting it is safe.

## 0.35.1

### Claude background dispatch mode retired

Upgrading from 0.35.0 changes how claude dispatch modes work:

- **Print is the only claude dispatch mode.** Omit `--claude-mode` or pass `--claude-mode print`.
  `--claude-mode` still accepts the retired value `background` only so callers receive a named
  refusal: on `dispatch-review` and `dispatch-write` it refuses before anything spawns with
  `entryReason: claude-mode-retired`, `detail: claude-mode-retired:background`, `attempts: 0` —
  it never falls back to print.
- **Continuing a run opened in background mode is refused.** Re-invoking either dispatch verb on a
  run directory whose journal was opened with `claudeMode: background` refuses with
  `detail: run-dir-claude-mode-retired`, `attempts: 0`; nothing re-opens or spawns.
- **The conformance probe probes only print for claude** (`probedModes: ["print"]`).

Removed with no replacement — print mode has none of them:

- The `claude --bg` launch path and transcript-based result delivery.
- Session suspend, re-attach, and stop-and-confirm of background sessions.
- The `claude-mode-background-write` refusal and the seven `background-*` attempt refusals
  (`lib/background_outcome.py` is deleted).
- Result and journal fields `bgStop`, `backgroundStopUnconfirmed`, `transcriptResult`, and
  `transcriptToolCalls`.
- `dispatch-abandon` stopping a claude session (the runner no longer stops detached background
  sessions).

#### Before you upgrade

- **Re-run the conformance probe for claude into a fresh run directory after upgrading.** A saved
  0.35.0 claude probe result that lists both modes is refused by the preflight entry as
  `probe-result-malformed:<path>`; a caller-supplied probe run directory that still holds a
  `background/` subdirectory refuses `run-dir-not-empty-unopened`.
- **Run operator cleanup once for any detached background session a 0.35.0 run may have left.**
  List sessions with `claude agents --json` (per `CLAUDE_CONFIG_DIR`), and stop any row of kind
  `background` whose cwd is a dispatch sanitized view with `claude stop <id>`. The runner no longer
  does this.
- **Fold any run directory that 0.35.0 opened in background mode.** Run
  `dispatch-abandon --run-dir <dir>` once on each such directory. Until you do,
  `dispatch-poll` still reports the run as running, because a continuation now refuses without
  closing it.

## 0.35.0

### Before you upgrade

Check these in a consuming project before it takes 0.35.0:

- **Read liveness from the watcher, not the heartbeat sweep.** `heartbeat.py sweep` now classes a
  record as `terminal`, `nonterminal`, or `unknown`; the old fresh and stale classes are gone, and
  a script matching them must be updated. See [Heartbeat sweep classes](#heartbeat-sweep-classes).
- **Update a script that matches an `astra-probe-*` refusal token.** The registration probe's
  refusal tokens are now `registration-probe-*`, with no alias. See
  [Registration probe tokens](#registration-probe-tokens).
- **An adoption launch passes `adopts` to re-occupy its own stack position.** Without it the launch
  still refuses `layer-position-occupied`; four new refusal tokens come with it. See
  [Launcher adoption premise](#launcher-adoption-premise).
- **Accept `survivingNonBlocking` in a v5 certification receipt, and never hand-edit
  `rulingsLog`.** The certification loop ships through its rulings channel with one disclosed
  fail-open on a malformed `rulingsLog`. See
  [Certification receipt and the rulings channel](#certification-receipt-and-the-rulings-channel).
- **Accept vet receipt spine fields 9 and 10 in a template or reader of your own.** Every vet
  receipt now carries **Lane** and **Misses-log appends**. See
  [Vet receipt spine fields 9 and 10](#vet-receipt-spine-fields-9-and-10).

### Heartbeat sweep classes

`heartbeat.py sweep` classes each record as `terminal` (the builder stamped `parked` or
`handback`), `nonterminal` (a valid record whose state is not terminal — it says nothing about
liveness), or `unknown`. The old fresh and stale classes are removed, because a builder no longer
promises a stamp cadence: `stamp` still accepts its old cadence argument from older callers and
ignores it, and the window a stamped record carries is always `LIVENESS_QUIET_WINDOW_SECONDS`
(2700 seconds). Liveness has one signal: `wave_watch.py` raises `lane-stale` when a lane's process
is live and the watcher cannot establish that its own session transcript was written within that
window. A cold transcript alerts, and so does an ambiguous or unreadable lookup; a transcript that
does not exist yet alerts only once the same window has passed since the lane's recorded start. The
event means no fresh transcript could be established, not proof of inactivity. A consumer that matched
the old fresh or stale class from the sweep must match `nonterminal` for an unended lane and take
liveness from `lane-stale`.

### Registration probe tokens

One entry changes on the surface listed under
[Astra and the codex role pin](#astra-and-the-codex-role-pin):

- `conformance_probe registration-probe` (`astra-probe` still works as a legacy alias of the verb;
  refusal token `registration-probe-wave-already-attempted` when the same wave is re-attempted with
  a different run dir). The probe's refusal tokens were renamed from `astra-probe-*` to
  `registration-probe-*` with no alias: `registration-probe-scale-unreadable`,
  `registration-probe-ledger-unreadable`, `registration-probe-record-write-failed`,
  `registration-probe-wave-already-attempted`, `registration-probe-seat-unresolved`, and
  `registration-probe-claim-unreadable`. A script that matches an old `astra-probe-*` refusal token
  must be updated.

### Launcher adoption premise

A stacked premise (see [Launcher stacked premise](#launcher-stacked-premise)) may now carry
`adopts`: the pull request number of the existing member an adoption takes over at its own
`layerPosition`. `validate_premise` copies it into the stamped premise like every other key.

`launcher.py launch` narrows one refusal and adds five tokens: `layer-position-occupied` when the
claimed `layerPosition` is already held by an existing member (`layerPosition >= 2` only) and the
premise's `adopts` does not name that member on the layer below's branch; `adopts-occupant-missing`
when `adopts` names a pull request but the claimed position is empty; `adopts-branch-mismatch`
when the premise's adoption pair differs from that member's own branch or head;
`premise-adopts-without-stack`, `premise-adopts-invalid`, and `premise-adopts-bottom-layer` when
`adopts` lacks the stack pair, is not a positive integer, or is on the bottom layer.

### Certification receipt and the rulings channel

On success, `certification-receipt.json` (see
[Certification receipt artifact](#certification-receipt-artifact)) carries the `disclosures` block
with `importantOutOfScope` for Important out-of-scope deferrals and, for a session at state schema
v5, `survivingNonBlocking` for surviving Minor or Nit findings without disposition. A receipt from
an earlier schema (v2–v4, still supported) omits `survivingNonBlocking`. A consumer that enumerates
the block's keys strictly must accept the new one when present.

The certification loop ships through layer 4d-2, where rulings reach the round driver as a declared
input through `round_driver.py rule`. One fail-open ships disclosed: when a session's `rulingsLog`
is malformed, the driver reads it as empty, so an out-of-scope ruling does not hold and its finding
can reach the fixer. Only corrupted or hand-edited state reaches it — `rule` itself refuses
`rulings-log-malformed` rather than write to a malformed log. Record rulings through `rule`; never
edit `rulingsLog` by hand.

### The covenant's merge wording

`rubric/covenant.md` keeps its rule and drops its restatement: promise 1 and the first hard line now
say that nothing merges, releases, publishes, or force-pushes without the owner's word, and point
to `skills/showrunner/SKILL.md` duty 6 as the merge policy's one full statement. Every Claude Code
session on a calibrated project gets the new text from the installed plugin through the
SessionStart bootstrap, so nothing is refreshed by hand there. `configure`'s durable `CLAUDE.md`
offer writes the review-discipline section, not the covenant, and that section's source changed by
one pointer line; a project that took it needs no action. A project that pasted the covenant into
its own `CLAUDE.md` by hand (the only carrier on Codex) holds the longer old wording, which states
the same rule; replacing it with the new `rubric/covenant.md` is optional.

### Skill descriptions as pointers

The skill descriptions are shortened toward when-to-load pointers: each leads with when the skill
applies, and most of the mechanism moves to the skill body, though some descriptions still
summarize what the skill does. No skill name, command, or
`user-invocable` flag changed, so a consuming project has nothing to update.

### Charters as maps

The workhorse, showrunner, and detective charters keep their sections and duties, and much of
their mechanism, including the workhorse and detective excuse tables, moves to reference pages the session reads on demand: `skills/workhorse/reference/`
gains `intake.md`, `orders.md`, `handback.md`, and `excuses.md`; `skills/showrunner/reference/`
gains `routing.md`, `vetting.md`, `orchestration.md`, `provisioning.md`, and `excuses.md`;
`skills/detective/reference/` gains `excuses.md`. Nothing was removed or renamed, and no command or
path a consuming project calls changed. This is informational.

### Vet receipt spine fields 9 and 10

The vet receipt's always-present spine (`skills/showrunner/reference/vet-receipt.md`) grows from
eight fields to ten. Field 9, **Lane**, records the lane the PR ran (`full`, `light`, or `micro`),
with a note when the build escalated. Field 10, **Misses-log appends**, records each misses-log
append the vet made and its class, or `None`. Like every spine field, each is filled or written as
`None`. An advisor session reads the new shape from the installed plugin. A project whose own
template, script, or reader expects exactly eight spine fields must add or accept the two new ones.

## 0.34.0

### Before you upgrade

Check these in a consuming project before it takes 0.34.0:

- **Update the Codex CLI to 0.157.0 or later.** The codex default is now `gpt-6-sol`, and the
  preflight otherwise refuses `codex-cli-too-old`. See
  [Astra and the codex role pin](#astra-and-the-codex-role-pin).
- **Move a `gpt-5.6-terra` pin to `gpt-6-sol`.** A pin or config naming `gpt-5.6-terra` now refuses
  `model-retired`; `gpt-5.6-sol` stays a valid pin. See
  [Astra and the codex role pin](#astra-and-the-codex-role-pin).
- **The owner-authority gate is retired.** Merges run on the owner's scoped word under the merge
  covenant; the hook no longer asks. See [Owner-authority gate retired](#owner-authority-gate-retired).
- **Dispatch CLIs take `--seat` as four-key JSON.** The old `--engine`, `--model`, `--effort`,
  `--engine-model`, `--vendor` and `--role` flags refuse. See
  [Dispatch CLI arguments](#dispatch-cli-arguments).

### Launcher stacked premise

`validate_premise` copies every premise key into the stamped premise. A premise may now carry
`stack` (the GitHub native stack's number), `layerPosition` (this PR's 1-based position in that
stack), optionally `layersPlanned` (the stack's planned layer count), and optionally `dependency`
(the pull request number of an open dependency whose READY vet the launch must be based on).
`stack` and `layerPosition` are optional together — one without the other refuses; `layersPlanned`
requires both.

A stacked launch's stamped premise carries `stack` and `layerPosition`, and `layersPlanned` only
when the launch supplied it — keys a pre-existing consumer never saw; strict key enumeration or
fixed-schema round-trips must accept up to three new stack-metadata keys (`stack`, `layerPosition`,
`layersPlanned`); a launch that also names a `dependency` may add a fourth. A launch that names a
`dependency` carries that key in the stamped premise. A non-stacked launch without a dependency is
unchanged.

A successful launch that ran the dependency gate carries `dependencyGate` on its result. Two
variants: when the gate did not apply, `applied` is `false` and `reason` names why (`dependency-not-open`
for a merged dependency, `dependency-not-ready` for an open draft dependency, before the vet is read
at all however that dependency's slot reads, or for an open dependency whose vet is not READY); a
closed, unmerged dependency refuses the launch with `dependency-closed-unmerged` and carries no
`dependencyGate`. When the gate applied, `applied` is `true` and the object carries `dependency`,
`dependencyHead`, and `verdict` with no `reason` field.

`launcher.py launch` adds thirteen refusal tokens (see `lib/launcher.py`; rule in
`rubric/launch-doctrine.md`): `premise-stack-fields-incomplete` when only one of `stack` or
`layerPosition` is supplied; `premise-stack-field-invalid` when either key is present but not a
positive integer (`bool` is not an integer here); `premise-stack-layers-planned-incomplete` when
`layersPlanned` is supplied and **both** `stack` and `layerPosition` are absent — the pair check runs
first, so when exactly one of the pair is present, with or without `layersPlanned`,
`premise-stack-fields-incomplete` refuses first;
`premise-stack-layers-planned-invalid` when `layersPlanned` is present but not a positive integer
(`bool` is not an integer here); `premise-stack-layers-planned-under-position` when `layersPlanned`
is less than `layerPosition`; `base-not-layer-head` when `layerPosition >= 2` and the resolved base
commit is not the current head of the stack member at position `layerPosition - 1`;
`stack-read-unavailable` when the launcher could not read stack membership and the gate could not
run — the launcher's own token, distinct from `stack_check.py`'s `stack-unreadable` (never aliases,
never interchanged); `order-mismatch` when the membership read found the stack's order inconsistent
with the premise (previously folded into `stack-read-unavailable`, so a consumer matching on
`stack-read-unavailable` for this case must now also match `order-mismatch`);
`layer-position-occupied` when the claimed `layerPosition` is already held by an existing member
(`layerPosition >= 2` only); `premise-dependency-invalid` when `dependency` is present but not a
positive integer (`bool` is not an integer here); `dependency-closed-unmerged` when the premise
names a closed, unmerged dependency pull request; `dependency-open-ready-pr` when the premise
names an open dependency pull request with a READY vet and the resolved base commit is not that pull
request's current head; `dependency-read-unavailable` when the launcher could not read the
dependency pull request or its vet and the gate could not run.

### `launch_ledger.fold` lane stack keys

`fold` puts three keys on **every** lane record — `stack`, `layerPosition` and `layersPlanned` —
derived from that launch's stamped premise, so a strict key enumeration over a lane record must
accept them rather than refuse. The value is `None` when the premise is absent, omits the key, or
carries a value that is not a positive integer (`bool` is not an integer here): a non-positive or
non-integer premise value folds to `None` rather than refusing the fold. The documented signal is
**`None`, never a missing key** — a pre-stack record and a malformed premise read alike.

### `wave_watch.py` `pr-set-changed` payload

The `pr-set-changed` event payload gains `stacks` and `ungrouped`. `stack-signal-unavailable`
joins the degradation set. The existing `prs`, `prsAdded`, and `prsRemoved` keys are unchanged, so
a strict key enumeration must accept the two new ones.

### `wave_watch.py` `stack-state-changed` event

`wave_watch.py` gains a new event, `stack-state-changed`, at precedence rank four — immediately
above `pr-set-changed` and below `builder-exited`. Its payload carries `stacks` (one entry per
stack the batch's launches name, each with `stack`, `state`, `layersPlanned`, `missingPositions`,
and `reason`) and `flags` (today only the idle-seat flag — `FLAG_IDLE_SEAT_LAUNCHABLE_CHILD` in
`lib/wave_watch.py` — naming `stack`, `position`, and `flag`). The event is not suppressible per
lane through `--ignore-event`; naming it refuses `ignore-event-invalid`. Within one `loop`
invocation the stack-state baseline threads across timer arms, so a stack that becomes complete
between arms is reported once; each new invocation starts without one, so a watch armed on a batch
whose stack is already complete, or that already carries the idle-seat flag
(`FLAG_IDLE_SEAT_LAUNCHABLE_CHILD` in `lib/wave_watch.py`), reports `stack-state-changed` on its
first arm.

### `wave_watch.py` loop and run

`run` drops `--max-seconds` and `--interval-seconds` (and the Python `run()` loses `max_seconds`,
`interval_seconds`, and `sleep`; the old windowed function is `watch_arm()`). `run` returns at once
— one ledger read and at most one open-PR read, no waiting. `loop` no longer returns on
`pr-set-changed` or `stack-state-changed`; those are benign wakes passed over and reported at exit.
Every `loop` result gains `passedOver` and `passedOverCount`; a `loop-already-live` refusal gains
`liveLoop`. New refusal tokens: `loop-already-live` and `loop-lock-unavailable`.

### Launcher premise `dependency` field

`validate_premise` accepts an optional `dependency` field on the premise — a positive integer pull
request number, independent of the stack fields. When `dependency` is present but not a positive
integer (`bool` is not an integer here), validation refuses `premise-dependency-invalid`. A stamped
premise carries `dependency` only when the launch supplied a valid one.

### Launcher dependency gate refusals

`launcher.py launch` adds two refusal tokens when the premise names a `dependency` and the
dependency gate runs: `dependency-open-ready-pr` when the dependency is an open pull request
carrying a READY vet and the resolved base commit is not that pull request's current head; and
`dependency-read-unavailable` when the dependency pull request, its head, or its vet could not be
read so the gate could not run.

### `register_check.py check`

`register_check check` gains `--register-copy {auto,main,worktree}`. Two new result keys —
`registerCopy` and `registerRef` — are present on **every** result, including every `undecided`.
The default changed: inside a git work tree the register is now read from main's copy
(`origin/main`, else `main`) rather than the file on disk, and a main read that cannot be resolved
is `undecided` / `register-unreadable` rather than a silent fallback to the worktree copy. A caller
that wants the old behaviour passes `--register-copy worktree`.

### Dispatch-shell exit codes

A dispatch-shell command-line entry point exits **1** when it refuses (returns without doing the
work it was asked to do), **0** otherwise; argparse's own argument errors remain exit **2**. Exit
**0** still never means success — the JSON `ok`/`terminal` fields stay authoritative.

**Consumer-visible change:** `dispatch-review` / `dispatch-write` refusals now exit **1** where they
previously exited **0**. A successful `dispatch-poll` / `dispatch-abandon` still exits **0** even
when its JSON carries `reason: unrunnable` (for example after abandon). `dispatch_guard check` and
`engine_adapter build-argv` exit-code behavior is unchanged from the C10 correction documented
below.

### Command-line Claude result channel

Command-line **claude** is now dispatchable through the shell — `dispatch-review` / `dispatch-write`
with `{"vendor":"claude", …}` no longer refuse `undispatchable-vendor`. A consumer that treated
claude as undispatchable must route it through the sanctioned verbs like codex and cursor.

The argv is `claude -p --model <tok> --effort <effort> --output-format stream-json --verbose`,
plus `--restricted` for the review role or `--permission-mode acceptEdits --restricted` for
the write role, with `--json-schema
<declared schema JSON>` appended at run-open; the prompt arrives on stdin. A claude write dispatch
is edit-only inside the run cwd because no OS sandbox is available through this CLI, so an order
needing to run commands does not route to claude today. `<tok>` is the registry's claude dispatch
token (`haiku`, `sonnet`, `opus`); `fable` refuses `fable-unrunnable`.

The typed result is the `structured_output` member of the **last** `{"type":"result"}` event on
stdout — the final response `--json-schema` governs. That same observation records
`resultCompleteAt`, `resultCompleteEpoch`, and `resultCompleteSha256` on the attempt-ended record
before the process is terminated. The runner **materializes** it to
`<run-dir>/native-result-<n>.json` at attempt end; `attempt-ended.stdoutResult` records
`materialized`, `absent`, `error`, or `occupied`. Only a `materialized` attempt is loaded;
`occupied` forfeits `native-result-path-occupied`; `absent` (no `result` event, `is_error: true`,
or no `structured_output`) and `error` forfeit `native-result-missing`. Admission then runs the
engine-neutral native path unchanged (declared schema, scrub, the `native-result-*` forfeits).
`--output-format json` prints the identical envelope object once at exit; `stream-json --verbose`
prints `assistant` events carrying `tool_use` blocks and then that same envelope as the last line.

Telemetry uses `engagement.source: "claude-stream"`, `telemetry: "tool-calls"`; tool calls are counted
by distinct `tool_use` block id across `assistant` events, **excluding** the `StructuredOutput` call
(it is the result, not activity).

At run-open the shell resolves the target `CLAUDE_CONFIG_DIR` through `lib/config_dir.resolve(env,
cwd)` and records it as `run-opened.configDir`; a value that is not an existing directory refuses at
open with `config-dir-unusable:<why>` (`attempts: 0`). At spawn the same value is injected into the
child env together with `CLAUDE_CODE_EFFORT_LEVEL=<seat effort>`, and `engine-started.env` records
both pins.

Two dispatch modes via `--claude-mode {print,background}` (default `print`). **Print** delivers
through stdout: the runner materializes the last `{"type":"result"}` envelope's
`structured_output` to `<run-dir>/native-result-<n>.json`. **Background** delivers through the
session transcript on `dispatch-review` only — a write dispatch in background mode refuses
`claude-mode-background-write` before spawn; a continuation with a disagreeing mode refuses
`run-dir-claude-mode-mismatch`. Background attempt outcomes can carry
the refusal tokens in `lib/background_outcome.py` (`ALL_REFUSALS`).
Background telemetry is read from the session
transcript's tool calls, not from stdout.

Refusal tokens a consumer can meet on claude: `config-dir-unusable:<why>`,
`claude-mode-background-write`, `run-dir-claude-mode-mismatch`, the background attempt refusals
above, plus the shared native family `native-result-missing`, `native-result-oversized`,
`native-result-malformed`, `native-result-schema-invalid`, `native-result-report-blank`,
`native-result-path-occupied`, `result-completion-unrecorded`, `result-completion-after-deadline`,
`result-completion-payload-mismatch`, `timeout-deadline-unrecorded`, `native-schema-unreadable`,
`marker-channel-retired`; the adapter
refusals `unregistered-engine-model`, `fable-unrunnable`, `invalid-model-effort`, `untokenizable`.

### Builder launch

Builders stay on `claude -p`. The launcher builds the builder command through
`engine_adapter.claude_builder_argv(token, session_id, prompt)` — the one home for every claude
command — whose argv is unchanged (`claude --model <tok> --session-id <uuid> -p <prompt>`; effort
remains pinned through `CLAUDE_CODE_EFFORT_LEVEL`). A caller of `claude_builder_argv` meets the
signature without `effort` or `--bg` and the refusal `builder-session-id-invalid`.

`launcher.py canary --repo-root <r> --launch-id <id>` reports whether a builder lane is engaged from
tool calls in that lane's own session transcript. On success the JSON carries `ok`, `reason` (null),
`launchId`, `sessionId`, `configDir`, `transcriptPath`, `toolCalls`, `truncated`, and `engaged`.
Refusal tokens: `canary-ledger-unreadable:<state>`, `canary-ledger-fold-refused:<reason>`,
`canary-lane-unknown`, `canary-session-id-absent`, `canary-config-dir-absent`,
`canary-transcript-missing`, `canary-transcript-ambiguous`, `canary-transcript-unreadable`,
`canary-transcript-truncated`. A running builder is steered by a message to its registered session
name. Background mode remains a review-seat mode only (`--claude-mode background`).

### Astra and the codex role pin

`gpt-6-astra` is registered as the codex top rung and a valid `reviewer-deep` pin at effort `high`.
A consumer meets:

- the `registration-probe` role the registration probe dispatches under — its cell is now
  `gpt-6-sol` at `high`, which has passed; it stays for any model registered
  probe-pending later;
- `conformance_probe astra-probe` (refusal token `astra-probe-wave-already-attempted` when the same
  wave is re-attempted with a different run dir);
- pin refusal tokens `pin-probe-pending` (for a future probe-pending model), `pin-role-not-eligible`,
  and `pin-not-on-allowlist` (a codex role pin must resolve on its role's own codex allowlist — every
  codex `pilot` pin is refused);
- `model-retired`, refused for any pin or config naming a retired codex model (`gpt-5.6-terra`)
  at load, at the configure write, and at dispatch validation;
- `codex-cli-too-old` and `codex-cli-version-unknown`, refused by the preflight and the
  composition-liveness check when the installed Codex CLI falls short of the registry's floor for
  the models the codex defaults use, or when its version can't be parsed;
- `gpt-5.6-sol`, registered pin-only: never a default, ladder rung, peer, or escalation target, but
  a valid pin for any codex pin role that has a codex cell (reviewer, reviewer-deep, code-fixer,
  implementer), at that role's own effort;
- `seat_map compose` flags `--host-model` and `--implementation-engine` and degradations
  `host-model-unknown`, `role-pin-not-live`, `role-pin-not-honorable`;
- `SUPERHEROES_HOST_MODEL`, exported by the session-start hook from the host payload (empty when
  absent or malformed);
- the receipt's per-seat `model` field (read from the dispatch record, `null` when unrecorded) and
  its unprobed-native disclosure line for claude seats with no runner execution evidence.

### Dispatch CLI arguments

On `engine_dispatch dispatch-review`, `engine_dispatch dispatch-write`, `dispatch_guard check`,
and `engine_adapter build-argv`:

**Dropped (no alias window).** Pass a seat bundle and role instead.

| Dropped flag | Replacement |
| --- | --- |
| `--engine` | `--seat` (vendor lives inside the seat bundle) |
| `--model` | `--seat` |
| `--effort` | `--seat` |
| `--engine-model` | `--seat` (model and effort resolve from the bundle) |
| `--vendor` | `--seat` (vendor lives inside the seat bundle) |
| `--role` | `--seat` (role now rides inside the seat bundle `"role"` key) |
| bare composed-token `--seat` (`"<vendor>:<dispatch-token>"`) | `--seat` as a four-key JSON object; the `model` field still accepts the composed dispatch-token spelling inside JSON |

**Newly required.**

- `--seat` — pass as JSON object `{"vendor": "<vendor>", "model": "<id>|null", "effort": <str|null>, "role": "<role>"}` (the `effort` key is required and its value may be null; `role` is required and must be a valid role — see the accepted seat shapes section of `skills/workhorse/reference/dispatch-entry.md`).

If you pass a dropped flag, the dispatch refuses immediately. The refusal names the replacement and
the accepted `--seat` shape. There is no silent fallback and no alias window for dropped forms.

### Dispatch result shape

Every dispatch result carries `runOpened`. When `runOpened` is true the result also carries a
`resolvedInputs` snapshot; `resolvedInputsStatus` is `pre-upgrade` when the journal predates the
seat bundle (the snapshot is synthesized from the legacy run-opened record), or `journal-corrupt`
when the journal could not be read cleanly (the snapshot is the real opened record — what was
corrupt is elsewhere in the journal). Each snapshot field has a paired `<field>Source` marker; see
the resolvedInputs source markers section of `skills/workhorse/reference/dispatch-entry.md`. Refusals raised
before the run opened carry `runOpened: false` and no snapshot. When the shell could not establish
whether a run had opened — an unreadable journal, corruption without an opened record, or an internal
error while reading the run directory — the result carries `runOpened: false` and
`resolvedInputsStatus: "unverifiable"` rather than claiming either opened-or-not.

Results no longer carry a `ledger` key. Preflight refusals return to the caller in the result body
like every other refusal.

Entry refusals now carry an additive `entryReason` key naming which entry check refused, from the
dispatch shell's closed entry vocabulary, with `entry-reason-undeclared` as its fall-back when a
refusal's own token was outside that vocabulary. **`reason` is unchanged for entry refusals** — it
stays `unrunnable`, and the outcome vocabulary gains no member, so no consumer comparing `reason`
against a hard-coded set needs to change. The presence of `entryReason` marks a refusal raised at
the entry surface; a later preflight refusal carries `reason: unrunnable` and no `entryReason`.

An `engine_adapter build-argv` invocation that refuses now **exits non-zero**; it previously wrote
its refusal payload and exited 0. A caller that read the exit code as success must now read it as
the refusal it always was.

### Composition-liveness cache

The default lifetime for a composition-liveness receipt is 3600 seconds. Set
`SUPERHEROES_LIVENESS_TTL_SECONDS` to configure the lifetime ceiling; a receipt expires at the
shorter of its stamped TTL and that value.

### Registered consumers

**A registered consumer's write dispatches** omit effort today. After this release they must pass `--seat` as the
four-key JSON object on every write dispatch, with vendor, model, effort, and role supplied inside
the seat bundle.

### `run_loop` never certifies

`round_driver.run_loop` **never returns a certified receipt.** Consumers reading `receipt["verdict"]`
on the library return get a refusal shape instead: class `unrun-review`, artifact
`driver-journal.jsonl`, plus `loopTerminal` / `loopCertificationShape` / `loopRounds` for loop
observability. The loop still runs; only the certification answer is always a refusal.

### Head-content blobs (`head-content-blobs/2`)

`head-content-blobs.json` is now schema **`head-content-blobs/2`**. The keys `present` and
`fixCommits` are gone; the file carries `schema`, `files` (base64 of the raw bytes read at the
head), and `reads` (one row per read, with `contentDigest`, `bytes`, `readAt`, `source`,
`readError`).

A **legacy-shape blob is refused, not reinterpreted.** A session written before this change refuses
certification of its `fixed` dispositions with binding failure `fix-content-schema-unsupported`.
Silently reinterpreting the old shape could flip a resumed session's certification outcome on a
plugin upgrade alone. A resumed pre-upgrade session must be re-run to certify its fixed
dispositions.

### Certification receipt artifact

At a terminal, the driver now writes a **certification artifact** beside `round-receipt.json`:

- **Success** — `certification-receipt.json`: carries `terminalState`, `terminalCause`, per-seat
  provenance in `seats`, the `disclosures` block (`importantOutOfScope`), and each finding's
  disposition plus its disposition proof (`dispositionReceipt` where applicable).
- **Refusal** — `certification-refusal.json`: names one of the four escape classes
  (`unrun-review`, `same-family-seat`, `unfetched-findings`, `disposition-without-receipt`) and the
  artifact that failed.

`round-receipt.json` and `validate_receipt` are **unchanged** — same required keys, same validator,
same handback gate vocabulary. The certification artifact is separate machinery produced by
`round_certification.certify`.

Until the loop records both a finding's disposition and the cited head on a seat's journal row, the
writer certifies nothing a real review loop produces: a review that raised findings terminates in
the `disposition-without-receipt` refusal, and one that raised no findings terminates in
`unrun-review` with `execution-evidence-head-unbound`. This is fail-closed — nothing certifies on
absent evidence — and certification arrives when the loop records those two facts.

**`certificationShape` rule (writer receipt only).** Any hand-landed seat forces
`audited-chain`, never `full-panel-confirmed` (and any `full-panel*` shape in loop state is
downgraded the same way). The driver's `round-receipt.json` still records the loop's own shape;
only the certification receipt applies this override.

### `run_loop` return contract

`round_driver.run_loop` returns the certification writer's **refusal** directly — always class
`unrun-review`, artifact `driver-journal.jsonl` — plus `loopTerminal`, `loopCertificationShape`,
and `loopRounds`. There is no fallback to a legacy `build_receipt`-only dict and no certified
receipt on the library path.

| Outcome | What you get | How to read it |
| --- | --- | --- |
| Library `run_loop` return | Refusal dict with `class: "unrun-review"`, `artifact: "driver-journal.jsonl"`, plus `loopTerminal`, `loopCertificationShape`, `loopRounds` | No `verdict` key — discriminate on `class`, not `receipt["verdict"]`. `loopTerminal` is what the loop reached; it asserts nothing about certification. |
| Writer fault | Refusal dict with `class: "writer-fault"` | Internal writer crash or empty return during materialization; not one of the four escape classes. |

**Migration.** Callers that tested `receipt["verdict"]` on the `run_loop` return must branch on
`class`, not `verdict`:

```python
result = run_loop(seams, config)
if "class" in result:
    # always unrun-review on the library path — use result.get("loopTerminal") for loop observability
    ...
```

### Codex result channel

Codex review and write dispatches now return their result as a **typed JSON file** on
`--output-schema` and `-o`. The spawn argv is the opened argv plus `--json` (inserted once, before
`-o`) and `-o <run-dir>/native-result-<N>.json --output-schema <run-dir>/native-schema.json`, where
`N` is the attempt number. Stdout is telemetry only — the runner never scans it for a result.

The `run-opened` journal record carries `channel` (`"native"` or `"marker"`) and, on native,
`nativeSchemaPath` (`<run-dir>/native-schema.json`, the declared schema written at open). A resumed
run that predates the field reads as marker.

On a successful codex write, the terminal result carries `report` (the scrubbed report text). On
forfeit, it carries `detail` from the native admission vocabulary: `native-schema-unreadable`,
`native-result-missing`, `native-result-oversized`, `native-result-malformed`,
`native-result-schema-invalid`, `native-result-report-blank`, `native-result-path-occupied`,
`result-completion-unrecorded`, `result-completion-after-deadline`,
`result-completion-payload-mismatch`, `timeout-deadline-unrecorded`, or
`marker-channel-retired`. The dirty-tree forfeit keeps `detail: worktree-dirtied-by-attempt` and
carries `attemptDetail`.

A codex consumer will no longer see: a `salvage` block, `forfeit-with-engaged-artifact` (the
terminal stays `forfeited` with its `native-result-*` detail), `stdout-capped-by-attempt`,
`report-missing-items-delivered` reclassification, or `itemCheck` on a forfeit. `--output-last-message`
and the `attempt-N.last-message` file are gone. A codex run whose opened record is marker (a persisted
pre-upgrade run) never spawns again — its attempt ends with `marker-channel-retired` and the run
forfeits.

Every write run now records `echoNonce` at open, so `run_execution_record` returns `runnerNonce` for
a write run (a resumed pre-upgrade write run without it still answers `runner-nonce-missing`).

The verifier verdict contract requires `reason` as a non-blank string on every ingest path
(`payload_contracts` P_VERIFIERS); hand-submitted verifier artifacts are checked against the same
contract. A whitespace-only `id`, `verdict`, or `reason` faults.

Consumers that read codex findings from the last-message file or the event stream read the folded
`dispatch-review` result instead; consumers that relied on a write salvage block on codex reconstruct
from the worktree diff.

### Cursor result channel and the conformance probe

Cursor's results now come home on the typed-file channel — reviews and writes — with the same
declared schema per run kind as codex. A consumer that read cursor's stream-json stdout for a
result, a `WRITE_REPORT_SENTINEL` tail, or a `salvage` block reads the folded `dispatch-review` /
`dispatch-write` result instead.

The argv is `cursor-agent --model <tok> -p --trust -f --sandbox enabled --output-format
stream-json` for both roles; `--mode plan` is gone. Each attempt stages a per-attempt prompt file
`<run-dir>/prompt-attempt-<n>.md` (the order prompt plus the typed-file contract); `engine-started`
carries `attemptPromptPath` and `attemptPromptSha256`, and the execution record's `promptSha256`
binds the attempt prompt for cursor (`orderPromptSha256` is the caller's order in both).

Refusal tokens a consumer can now meet on cursor: `native-result-missing`,
`native-result-oversized`, `native-result-malformed`, `native-result-schema-invalid`,
`native-result-report-blank`, `native-result-path-occupied`, `result-completion-unrecorded`,
`result-completion-after-deadline`, `result-completion-payload-mismatch`,
`timeout-deadline-unrecorded`, `attempt-prompt-occupied`,
`attempt-prompt-unwritable`, `native-schema-unreadable`, `prompt-unreadable`,
`prompt-tampered`,
`marker-channel-retired`. Tokens that
never mint again for any engine: `stdout-capped-by-attempt`, `report-missing-items-delivered`,
`forfeit-with-engaged-artifact`, and the `salvage` block. No engine remains on the marker channel;
the marker parser, the write-report sentinel contract, the salvage tiers, the delivered-items
classifier, and the stdout-cap forfeit are retired from the supervised path and stay in the tree
only until the gardening pass that deletes them (KEEP-OR-RETIRE S1/S2).

- **Codex** — unchanged since layer 2c: native channel, result path on argv (`-o
  <run-dir>/native-result-<n>.json` with `--output-schema <run-dir>/native-schema.json`), JSONL
  telemetry on `--json`.
- **Cursor** — native channel since layer 3c: result path in the per-attempt prompt file, stream-json
  telemetry (`engagement.source: "cursor-stream"`).

Wave preflight runs `lib/conformance_probe.py` once per dispatchable engine; its result is recorded
as the launcher's `engine-auth` check — the liveness check the dispatch selftest is not.

A runner-journal line that is valid JSON but not an object now counts as interior corruption under
the class `journal-line-not-object`. The launcher's `preflight-failed:<id>` refusal now carries the
walked `checks`, including the failing entry, so the launch ledger keeps the probe's evidence on
refusal.

### Owner-authority gate retired

The `PreToolUse` hook `hooks/owner_authority_gate.py` and its classifier `lib/owner_authority.py`
are gone, so a merge, release, publish, force-push, push-to-default or workflow-run command no
longer stops at a gate prompt. A project store's `owner-authority-allow.json` is no longer read;
it can be deleted. Approval is the owner's scoped word in chat, and merges execute inside it under
the merge covenant (`rubric/covenant.md`, the hard lines).
