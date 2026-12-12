# Changelog

## [0.52.3](https://github.com/rosebits-dot-studio/superheroes/compare/superheroes-v0.52.2...superheroes-v0.52.3) (2026-12-12)


### Chores

* **superheroes:** name the new organization in install lines and manifests ([#2684](https://github.com/rosebits-dot-studio/superheroes/issues/2684)) ([cb3a66e](https://github.com/rosebits-dot-studio/superheroes/commit/cb3a66eef59a583e511b51a31b37c58c4c26e2ec))

## [0.52.2](https://github.com/zwrose/superheroes/compare/superheroes-v0.52.1...superheroes-v0.52.2) (2026-12-02)


### Bug Fixes

* **superheroes:** the session start hook writes its environment lines once ([#2680](https://github.com/zwrose/superheroes/issues/2680)) ([035c734](https://github.com/zwrose/superheroes/commit/035c734bc748552c229127b625e4e3539c3b843b))

## [0.52.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.52.0...superheroes-v0.52.1) (2026-11-26)


### Bug Fixes

* **superheroes:** a recorded "fix it" ruling goes to the build as a fix, and the vet reads ruling words ([#2646](https://github.com/zwrose/superheroes/issues/2646)) ([5c463ff](https://github.com/zwrose/superheroes/commit/5c463ffe49a54ecac0a99e599207c202fde69e19))
* **superheroes:** a review that hands back only for the owner's choices keeps its certificate ([#2639](https://github.com/zwrose/superheroes/issues/2639)) ([54e3a47](https://github.com/zwrose/superheroes/commit/54e3a47d9aa68e85b1d1492f9519f3d9e68060e7))
* **superheroes:** a ruling the review record resolved no longer says it is not on record ([#2648](https://github.com/zwrose/superheroes/issues/2648)) ([7cddd55](https://github.com/zwrose/superheroes/commit/7cddd556af9f917aab682ed960dcf89dc6ef3498))
* **superheroes:** an owner-choice-only review whose every waiting finding is ruled reads reviewed ([#2643](https://github.com/zwrose/superheroes/issues/2643)) ([450b830](https://github.com/zwrose/superheroes/commit/450b83050528e39bc8ce22d7b87fc2e1f349897e))
* **superheroes:** merge-sheet list-item cards accept dashed numbers and carry the findings they decide ([#2637](https://github.com/zwrose/superheroes/issues/2637)) ([9d35a7e](https://github.com/zwrose/superheroes/commit/9d35a7e2efb3e7348176ebfc0f33eafea1fcdc56))
* **superheroes:** the handback check refuses a costly degradation missing from What we're accepting ([#2634](https://github.com/zwrose/superheroes/issues/2634)) ([af6cfd2](https://github.com/zwrose/superheroes/commit/af6cfd27dec1df99bca06e24233abe3543f08dbd))
* **superheroes:** the vet-drafter never deletes a file ([#2647](https://github.com/zwrose/superheroes/issues/2647)) ([fbc918c](https://github.com/zwrose/superheroes/commit/fbc918c9bed5c856f6f1902a9bc74d0ef78edbb4))

## [0.52.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.51.0...superheroes-v0.52.0) (2026-11-23)


### Features

* **superheroes:** a bring-current identical to the vet's tested union keeps the owner's merge word ([#2592](https://github.com/zwrose/superheroes/issues/2592)) ([dbf4e32](https://github.com/zwrose/superheroes/commit/dbf4e32f00c6cc4816cc4150a58ac442d5d756b0))
* **superheroes:** an out-of-scope ruling and the advisor's bound are recorded decisions a review can check ([#2578](https://github.com/zwrose/superheroes/issues/2578)) ([cd94eaa](https://github.com/zwrose/superheroes/commit/cd94eaa6d7db7aff4ee3ca868b8b8963b26cbf4e))
* **superheroes:** assemble per-PR upgrade note files into TRANSITION.md (layer 1 of 2) ([#2598](https://github.com/zwrose/superheroes/issues/2598)) ([9503083](https://github.com/zwrose/superheroes/commit/950308310c8531395a0f3b65baa265203ec0832a))
* **superheroes:** each PR writes its upgrade note as its own file, checked in CI (layer 2 of 2) ([#2599](https://github.com/zwrose/superheroes/issues/2599)) ([0792be2](https://github.com/zwrose/superheroes/commit/0792be237103812bf7621f0db0972366b497ecd7))
* **superheroes:** GPT-6.2 Sol becomes the codex default, GPT-6.2 Astra the ladder's top rung, Codex CLI floor 0.166.0 ([#2580](https://github.com/zwrose/superheroes/issues/2580)) ([0c53df6](https://github.com/zwrose/superheroes/commit/0c53df67d21a56a4956f6aaddba6af2e6f9da2a1))
* **superheroes:** name leftover settings copies at session start and retire them from configure (layer 2 of 2) ([#2603](https://github.com/zwrose/superheroes/issues/2603)) ([405eda7](https://github.com/zwrose/superheroes/commit/405eda7d8f40bed6f1e5475d81eee1f60f804e12))
* **superheroes:** one review-record read returns every review record of a PR ([#2577](https://github.com/zwrose/superheroes/issues/2577)) ([60c7255](https://github.com/zwrose/superheroes/commit/60c7255d5582dc118d7ddc1c0c39e9c80820542a))
* **superheroes:** the cloud check reads back which plugin copy each start part loaded ([#2615](https://github.com/zwrose/superheroes/issues/2615)) ([456dc4f](https://github.com/zwrose/superheroes/commit/456dc4f5484f1a9362d44f3fa3c0173acb7522e8))
* **superheroes:** the vet judges whether a builder's code-conflict fix is material, so an immaterial one keeps the merge word ([#2602](https://github.com/zwrose/superheroes/issues/2602)) ([f8371b5](https://github.com/zwrose/superheroes/commit/f8371b5d535db624eaf7df88f592933973534033))


### Bug Fixes

* **superheroes:** a build that starts at another lane's head re-runs its inherited bite-proofs ([#2623](https://github.com/zwrose/superheroes/issues/2623)) ([8e30c58](https://github.com/zwrose/superheroes/commit/8e30c582e8e74a6c61ca13308ca18032dde11962))
* **superheroes:** a cloud build never moves its session into its build worktree ([#2584](https://github.com/zwrose/superheroes/issues/2584)) ([24ef64a](https://github.com/zwrose/superheroes/commit/24ef64af9b51972d4a13ceaa42b5556b13ab0e93))
* **superheroes:** a cloud-relay message is sent from the advisor's own session, never a fork ([#2624](https://github.com/zwrose/superheroes/issues/2624)) ([a9bd200](https://github.com/zwrose/superheroes/commit/a9bd2003ab04c6a89d4372a5c5a9b795c8f507db))
* **superheroes:** a declined or triaged-out guardian finding advances to filed when an issue is filed for it ([#2576](https://github.com/zwrose/superheroes/issues/2576)) ([cd31e4b](https://github.com/zwrose/superheroes/commit/cd31e4b89276c9d19ef1be1009f46e2df66c3907))
* **superheroes:** a PR that conflicts with its base goes back to its builder ([#2591](https://github.com/zwrose/superheroes/issues/2591)) ([66e590c](https://github.com/zwrose/superheroes/commit/66e590ca23df03baae0c05517463dec81df193f0))
* **superheroes:** a seat in any maker's family counts as a maker seat in the seat-map check ([#2575](https://github.com/zwrose/superheroes/issues/2575)) ([51c7899](https://github.com/zwrose/superheroes/commit/51c7899f624b02c8774d01197a178d37520cd952))
* **superheroes:** a silent second-test seat is asked once more before its findings fold ([#2630](https://github.com/zwrose/superheroes/issues/2630)) ([da25af5](https://github.com/zwrose/superheroes/commit/da25af5975ef46f98d9ed35e14b919fb3783d4b7))
* **superheroes:** a stack layer is pushed, with its draft PR open, before its review starts ([#2625](https://github.com/zwrose/superheroes/issues/2625)) ([7ca1501](https://github.com/zwrose/superheroes/commit/7ca150163f56bf5d19212256ab066dd2ef721848))
* **superheroes:** a transit-redacted break-it test never forces a review session to be abandoned ([#2586](https://github.com/zwrose/superheroes/issues/2586)) ([c848a27](https://github.com/zwrose/superheroes/commit/c848a275cba118ecbaecf1e8d4e644331cb9c12b))
* **superheroes:** a verifier or second-test seat that answers none of its items is recorded as silent ([#2627](https://github.com/zwrose/superheroes/issues/2627)) ([3fd98a8](https://github.com/zwrose/superheroes/commit/3fd98a8b4887377d3d58ed4b28cb329ff101187b))
* **superheroes:** an issue with an open native blocker is never called launchable ([#2626](https://github.com/zwrose/superheroes/issues/2626)) ([442c1e3](https://github.com/zwrose/superheroes/commit/442c1e338cb2f82975e1b908ca352107c0bf73ce))
* **superheroes:** configure, the doctor and adopt-version name a seat pin whose seat no longer exists ([#2579](https://github.com/zwrose/superheroes/issues/2579)) ([4f45d48](https://github.com/zwrose/superheroes/commit/4f45d48d0f9d2a78a16827dfdce3f7890319a0dd))
* **superheroes:** name leftover settings copies, retire them on the owner's yes, and a storage move leaves none ([#2597](https://github.com/zwrose/superheroes/issues/2597)) ([5cc53d2](https://github.com/zwrose/superheroes/commit/5cc53d205b60169d7d21d945ecb57b93bef3fb34))
* **superheroes:** review setup and the calibration-read stamp use the core.md the storage mode selects ([#2574](https://github.com/zwrose/superheroes/issues/2574)) ([b9e9967](https://github.com/zwrose/superheroes/commit/b9e9967fcc51428324f713606333ade865cf58e3))
* **superheroes:** reviews read the review-crew layer and core.md the storage setting picks ([#2585](https://github.com/zwrose/superheroes/issues/2585)) ([0e2baf7](https://github.com/zwrose/superheroes/commit/0e2baf76456b34f67bf67dd961f020cd2b73c35a))
* **superheroes:** tell the owner to retire a kept test-pilot profile before the next test-pilot run ([#2616](https://github.com/zwrose/superheroes/issues/2616)) ([989dab9](https://github.com/zwrose/superheroes/commit/989dab951c2d495c585772b09ce3427df8084f1f))
* **superheroes:** the Bash timeout hook stops making auto mode ask the owner to approve Bash calls ([#2564](https://github.com/zwrose/superheroes/issues/2564)) ([c23306b](https://github.com/zwrose/superheroes/commit/c23306b455757921bbd22768e913df40e4750533))
* **superheroes:** the cloud setup stamp counts only what a session reads before the pin swap ([#2569](https://github.com/zwrose/superheroes/issues/2569)) ([d094c41](https://github.com/zwrose/superheroes/commit/d094c41d7bd7e410b4b442e876144485366e72a6))
* **superheroes:** the head-coverage check proves a stack layer after the layer below is rewritten ([#2562](https://github.com/zwrose/superheroes/issues/2562)) ([ab15300](https://github.com/zwrose/superheroes/commit/ab15300e18082d96f99237bcb10ee3d2315d12fc))
* **superheroes:** the pin writer refuses a --commit it would not use ([#2570](https://github.com/zwrose/superheroes/issues/2570)) ([8e4fcbd](https://github.com/zwrose/superheroes/commit/8e4fcbd461219b563747e96e320988665729cf42))
* **superheroes:** the test role checks that a helper's files stay inside the test's own temp folder ([#2613](https://github.com/zwrose/superheroes/issues/2613)) ([b6545bd](https://github.com/zwrose/superheroes/commit/b6545bdc09c4c127e98e109970a88e4d4ea82b5b))


### Chores

* **superheroes:** pay four small cleanups re-armed since gardening pass 6 ([#2571](https://github.com/zwrose/superheroes/issues/2571)) ([9bfebb6](https://github.com/zwrose/superheroes/commit/9bfebb63ab05e4c36e65083de335170d4d6760f3))

## [0.51.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.50.0...superheroes-v0.51.0) (2026-11-17)


### Features

* **superheroes:** a certified review means low-risk to merge ([#2525](https://github.com/zwrose/superheroes/issues/2525)) ([ff438e4](https://github.com/zwrose/superheroes/commit/ff438e43c6209be7ca9e5689c9493af081b812b0))
* **superheroes:** a panel outside every maker's family is not degraded for sharing one vendor ([#2534](https://github.com/zwrose/superheroes/issues/2534)) ([8a9ac0e](https://github.com/zwrose/superheroes/commit/8a9ac0e84e33f43410a60dc5a53c210a671b2dae))
* **superheroes:** a project can name frozen or generated trees that the guardian duplication lens skips ([#2511](https://github.com/zwrose/superheroes/issues/2511)) ([01c59cb](https://github.com/zwrose/superheroes/commit/01c59cb719c95415cd50aaf0e830413f9739af95))
* **superheroes:** a project names its collector and inbox issues in calibration, and the advisor triages them ([#2513](https://github.com/zwrose/superheroes/issues/2513)) ([e8d1d1e](https://github.com/zwrose/superheroes/commit/e8d1d1e3f0059bd68a2921d0314080df3bfb0329))
* **superheroes:** bounded pass B2 — one bounded fix, and a card for what it could not clear ([#2558](https://github.com/zwrose/superheroes/issues/2558)) ([2b38a25](https://github.com/zwrose/superheroes/commit/2b38a250c94d4e075ec7c3aeeddc807ca8173b65))
* **superheroes:** measure what reaches the owner, by release, in the gardening pass ([#2506](https://github.com/zwrose/superheroes/issues/2506)) ([a9014e6](https://github.com/zwrose/superheroes/commit/a9014e6e9f891030cd61e6b2606a8dfd37f13939))
* **superheroes:** one check says whether a review covers the PR head ([#2546](https://github.com/zwrose/superheroes/issues/2546)) ([bd11f01](https://github.com/zwrose/superheroes/commit/bd11f012afea68af00a00a6063a887fa7f9d0e54))
* **superheroes:** retire the advisor-ordered extra audit round ([#2556](https://github.com/zwrose/superheroes/issues/2556)) ([7839c50](https://github.com/zwrose/superheroes/commit/7839c501e3d0ac09e87c0817115e70f75f5165f4))
* **superheroes:** the review certifies its commit; the vet decides whether it covers the head ([#2547](https://github.com/zwrose/superheroes/issues/2547)) ([9335cd2](https://github.com/zwrose/superheroes/commit/9335cd2feee09795c2de686f5b12280416872922))
* **superheroes:** the review loop audits the cap round's fixes in a bounded pass ([#2555](https://github.com/zwrose/superheroes/issues/2555)) ([d44c887](https://github.com/zwrose/superheroes/commit/d44c887bb65f7837c5161c16d463598e27e2e27b))


### Bug Fixes

* **superheroes:** a calibration change applies to every review that starts after it ([#2526](https://github.com/zwrose/superheroes/issues/2526)) ([2ce5e59](https://github.com/zwrose/superheroes/commit/2ce5e5978ca79c4a39400dfb64d473175d9caf0c))
* **superheroes:** a hand-written review account names its raiser, and its missing cost reads hand-written ([#2542](https://github.com/zwrose/superheroes/issues/2542)) ([97e190e](https://github.com/zwrose/superheroes/commit/97e190eb9bf3c6c0b704c14eadc4cb5cc5298f84))
* **superheroes:** a merged review finding reads fixed only on its own fix-audit ruling ([#2492](https://github.com/zwrose/superheroes/issues/2492)) ([7c8ffc6](https://github.com/zwrose/superheroes/commit/7c8ffc6eb03922ae6655e25906bfe0159dee83f4))
* **superheroes:** a review record with a control character in it reads back as written ([#2491](https://github.com/zwrose/superheroes/issues/2491)) ([ae07e1e](https://github.com/zwrose/superheroes/commit/ae07e1e3a5db4dbf9f8fd951195e52251f807e31))
* **superheroes:** a run whose first attempt the silence watchdog ended still counts the cost it measured ([#2539](https://github.com/zwrose/superheroes/issues/2539)) ([98bd484](https://github.com/zwrose/superheroes/commit/98bd48455604508bb13a9b0e3ae7cbd7423209ee))
* **superheroes:** every gardening pass is a full pass; an unfinished one stays owed ([#2524](https://github.com/zwrose/superheroes/issues/2524)) ([3701c57](https://github.com/zwrose/superheroes/commit/3701c57dd05e663a6ff1eab972257ff086500c67))
* **superheroes:** leave deferred-by-policy findings out of a guardian lens's usefulness ratio ([#2510](https://github.com/zwrose/superheroes/issues/2510)) ([562f9ae](https://github.com/zwrose/superheroes/commit/562f9aec09751bb139dbf7ce08da3e4fd879bfb4))
* **superheroes:** let a repeat-only synthesis order finish clean on an empty grouping ([#2533](https://github.com/zwrose/superheroes/issues/2533)) ([afc15d1](https://github.com/zwrose/superheroes/commit/afc15d1ee3dbb4100ff8505dc166e0487f14e793))
* **superheroes:** match a superseded slot and a stalled finding by their full identity ([#2522](https://github.com/zwrose/superheroes/issues/2522)) ([fe04f1c](https://github.com/zwrose/superheroes/commit/fe04f1c4641296bb14b9b02656ff02c8d3567609))
* **superheroes:** only a wrong fix counts toward the two-strike audit stop ([#2540](https://github.com/zwrose/superheroes/issues/2540)) ([a33b324](https://github.com/zwrose/superheroes/commit/a33b324f01f50a6ef72e90b3636066edddf0a8ec))
* **superheroes:** split a gardening record over GitHub's comment limit into parts ([#2508](https://github.com/zwrose/superheroes/issues/2508)) ([bbb344c](https://github.com/zwrose/superheroes/commit/bbb344cffe67d0242c18731262b1c56573446c4c))
* **superheroes:** the gardening pass counts the minutes of a review whose reviewer was retried after a silence ([#2550](https://github.com/zwrose/superheroes/issues/2550)) ([0441766](https://github.com/zwrose/superheroes/commit/04417668eb52b174011aa11e6a162676de9a895b))
* **superheroes:** the hotspots lens marks a misread lizard span unmeasured ([#2512](https://github.com/zwrose/superheroes/issues/2512)) ([9d695e7](https://github.com/zwrose/superheroes/commit/9d695e759d4f16fa16595182c829090309877c93))
* **superheroes:** the owner-card count and repeat suppression read the certified-review rule ([#2541](https://github.com/zwrose/superheroes/issues/2541)) ([362ad05](https://github.com/zwrose/superheroes/commit/362ad0567b273e8fc5d30b2256ed6008df154edb))
* **superheroes:** the review record names a reviewer run with no bound run folder ([#2538](https://github.com/zwrose/superheroes/issues/2538)) ([110c4a3](https://github.com/zwrose/superheroes/commit/110c4a3091c38adfdbee1c0c174b8d858798fb77))
* **superheroes:** the seating tally reads a seat's runs across every review record of a PR ([#2523](https://github.com/zwrose/superheroes/issues/2523)) ([63b63f5](https://github.com/zwrose/superheroes/commit/63b63f57d8f0b2ea238cc9f13dc03958d3ec4908))
* **superheroes:** the vet reads a fix's scope note ([#2551](https://github.com/zwrose/superheroes/issues/2551)) ([3daffbc](https://github.com/zwrose/superheroes/commit/3daffbcff04cee165e16d0c85c0e6ac5719a4e62))

## [0.50.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.49.0...superheroes-v0.50.0) (2026-11-15)


### Features

* **superheroes:** read a base's merge queue, and check and prove a straightened stack ([#2472](https://github.com/zwrose/superheroes/issues/2472)) ([abd146b](https://github.com/zwrose/superheroes/commit/abd146bd77643e2ea3d36a069edaa42d7a9efe16))
* **superheroes:** refuse a PR-sheet card that depends on another question ([#2483](https://github.com/zwrose/superheroes/issues/2483)) ([88617a1](https://github.com/zwrose/superheroes/commit/88617a180926454416d4e391dd21080a950cb3b5))
* **superheroes:** the merge path refuses a merge-commit stack on a merge-queue base ([#2473](https://github.com/zwrose/superheroes/issues/2473)) ([33da3a4](https://github.com/zwrose/superheroes/commit/33da3a43bce8073b311b106d20435417e6323242))
* **superheroes:** the merge step holds a stack until the merge queue has a free build slot for every layer ([#2485](https://github.com/zwrose/superheroes/issues/2485)) ([5a3f965](https://github.com/zwrose/superheroes/commit/5a3f96519039b2828eef1df212da20d71760ba08))


### Bug Fixes

* **superheroes:** a codex review order states one answer contract ([#2455](https://github.com/zwrose/superheroes/issues/2455)) ([d9583a5](https://github.com/zwrose/superheroes/commit/d9583a5a58de3786aebc5a41fbf1411bdcbcce6c))
* **superheroes:** a codex reviewer's last attempt gets its own silence limit ([#2464](https://github.com/zwrose/superheroes/issues/2464)) ([a78580f](https://github.com/zwrose/superheroes/commit/a78580f15f2e6a4c34e26e6df0dabfbf78de317a))
* **superheroes:** a kept repeat follows its earlier finding's cited ruling ([#2484](https://github.com/zwrose/superheroes/issues/2484)) ([70c6e6f](https://github.com/zwrose/superheroes/commit/70c6e6fbe65e7b29cf55fd6349a581878ae1befc))
* **superheroes:** a kept repeat follows its earlier finding's current outcome ([#2468](https://github.com/zwrose/superheroes/issues/2468)) ([73a9a4b](https://github.com/zwrose/superheroes/commit/73a9a4b7fd3f8454748923b340f303e06107a8c8))
* **superheroes:** a non-empty synthesis grouping is not graded vacuous in a PR-body run ([#2477](https://github.com/zwrose/superheroes/issues/2477)) ([07a0ff0](https://github.com/zwrose/superheroes/commit/07a0ff09f40f4315320f7a92d03aac37788b3108))
* **superheroes:** a verifier refutation that rests on a scope ruling is recorded as a ruling or left for the owner ([#2482](https://github.com/zwrose/superheroes/issues/2482)) ([af023fc](https://github.com/zwrose/superheroes/commit/af023fc1901ea7ba98f943f0df183f9c05c3b8b7))
* **superheroes:** credit a break-it test kept in a higher stack layer ([#2465](https://github.com/zwrose/superheroes/issues/2465)) ([a71b544](https://github.com/zwrose/superheroes/commit/a71b544caaf503b1b35027ca38aee1c213b42868))
* **superheroes:** drop a break-it test that does not load instead of demanding it be committed ([#2471](https://github.com/zwrose/superheroes/issues/2471)) ([746071a](https://github.com/zwrose/superheroes/commit/746071afac5981eda224f7fb20d926ebd316cca6))
* **superheroes:** quiet misreads — order-lint keywords in paths, one git-origin classifier, empty ids never match ([#2466](https://github.com/zwrose/superheroes/issues/2466)) ([ca7dd25](https://github.com/zwrose/superheroes/commit/ca7dd25d04b7b35b944da28ae47c0544cd4e4515))
* **superheroes:** run the whole-tree text tests before a plugin-Markdown push ([#2467](https://github.com/zwrose/superheroes/issues/2467)) ([376e78d](https://github.com/zwrose/superheroes/commit/376e78d7d756e013dabf7d0f455978d164d30934))

## [0.49.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.48.0...superheroes-v0.49.0) (2026-11-14)


### Features

* **superheroes:** a leg that continues an existing PR's branch must carry the adoption pair ([#2447](https://github.com/zwrose/superheroes/issues/2447)) ([ecc599c](https://github.com/zwrose/superheroes/commit/ecc599c8b7eab75a7f52a62a477369d1ed91f16b))
* **superheroes:** every command-running seat writes its commands in plain form ([#2461](https://github.com/zwrose/superheroes/issues/2461)) ([7ecf48f](https://github.com/zwrose/superheroes/commit/7ecf48fb927e85bfb181f0c46bd15564b9ded738))
* **superheroes:** no plugin text pings people — guard bare at-sign mentions in GitHub writers ([#2457](https://github.com/zwrose/superheroes/issues/2457)) ([1c2f6ea](https://github.com/zwrose/superheroes/commit/1c2f6ea953f2f8b2f4e6d8d82e2577421eec4276))
* **superheroes:** run repository-sweep searchers as a named read-only agent ([#2403](https://github.com/zwrose/superheroes/issues/2403)) ([4d95376](https://github.com/zwrose/superheroes/commit/4d95376705db1d634397677b4887c0b8f26622c0))
* **superheroes:** the advisor makes lane calls at any hour, recorded for veto ([#2428](https://github.com/zwrose/superheroes/issues/2428)) ([b109cd7](https://github.com/zwrose/superheroes/commit/b109cd78c034794389bcbef87e16b5f75ba3d377))
* **superheroes:** the advisor writes the PR-body lines that record an owner acceptance ([#2425](https://github.com/zwrose/superheroes/issues/2425)) ([4b7d4f1](https://github.com/zwrose/superheroes/commit/4b7d4f14db0d2d4463e061b6ddbe3da15a6814e1))


### Bug Fixes

* **superheroes:** a break-it test on a finding never sent for fixing no longer blocks the certificate ([#2404](https://github.com/zwrose/superheroes/issues/2404)) ([d9a1fef](https://github.com/zwrose/superheroes/commit/d9a1fef46b008ef11afdfde5dc9aba2fc9287c68))
* **superheroes:** a finding open when its review loop ended counts as open for repeat matching ([#2448](https://github.com/zwrose/superheroes/issues/2448)) ([61647bd](https://github.com/zwrose/superheroes/commit/61647bd2a7371decf46fcf807404ae1b8b59c401))
* **superheroes:** a fix that only removes worthless test lines can clear its fix audit ([#2444](https://github.com/zwrose/superheroes/issues/2444)) ([a66e73a](https://github.com/zwrose/superheroes/commit/a66e73a61f6a9e3b0ce4b33e682ac83b2b51b4d8))
* **superheroes:** a matching comment and later lane activity read a silent relay's message delivered ([#2422](https://github.com/zwrose/superheroes/issues/2422)) ([e1dc699](https://github.com/zwrose/superheroes/commit/e1dc6995b9b9cb49deecbb210bcdd44ba7527995))
* **superheroes:** a refusal binds the whole build session, with one list of sanctioned retries ([#2433](https://github.com/zwrose/superheroes/issues/2433)) ([29c87a1](https://github.com/zwrose/superheroes/commit/29c87a13937804687577d3b71e3005f63883f35c))
* **superheroes:** a register can declare a child that consumes no entry ([#2432](https://github.com/zwrose/superheroes/issues/2432)) ([03d8ca7](https://github.com/zwrose/superheroes/commit/03d8ca76c280f7eb60214702b75969687d0fc441))
* **superheroes:** a title word glued to inline markup does not count in the leftover check ([#2406](https://github.com/zwrose/superheroes/issues/2406)) ([79eb51a](https://github.com/zwrose/superheroes/commit/79eb51ad4c121787b07b8105203aa5aedbf094c4))
* **superheroes:** an abandoned review session's record lists every planned seat that produced no result ([#2440](https://github.com/zwrose/superheroes/issues/2440)) ([6adc682](https://github.com/zwrose/superheroes/commit/6adc682d462329345febfd25ac8af20c1bb87fc7))
* **superheroes:** an image description that closes on its own line no longer makes md_hidden unsure of later lines ([#2456](https://github.com/zwrose/superheroes/issues/2456)) ([8558c28](https://github.com/zwrose/superheroes/commit/8558c28e0835eb952532ba4bd4369c1df3a43ddf))
* **superheroes:** five small doctrine and message fixes from a field report ([#2414](https://github.com/zwrose/superheroes/issues/2414)) ([237816c](https://github.com/zwrose/superheroes/commit/237816c3364b5b2ee2e7c4a3cd5f015e7ba38829))
* **superheroes:** give every build seat one stop-and-delete rule ([#2421](https://github.com/zwrose/superheroes/issues/2421)) ([2b39beb](https://github.com/zwrose/superheroes/commit/2b39bebeb2ee6b4e39589057a6fb63ff332d0a46))
* **superheroes:** list searchDescription keys as examples, kind, looksLike ([#2454](https://github.com/zwrose/superheroes/issues/2454)) ([b00c850](https://github.com/zwrose/superheroes/commit/b00c850377ec0afed376da55aec2b55643bc3bf7))
* **superheroes:** say when a leftover shares one acceptance with another ([#2405](https://github.com/zwrose/superheroes/issues/2405)) ([2c1c054](https://github.com/zwrose/superheroes/commit/2c1c05443b2ba3dbdcbda58ba36152c1cf6bc954))
* **superheroes:** scale the test role's attempt and retry ceilings with its slice ([#2423](https://github.com/zwrose/superheroes/issues/2423)) ([bd112c6](https://github.com/zwrose/superheroes/commit/bd112c6b56c8e295a46049892ad27d346e467486))
* **superheroes:** skip the post-merge CI wait when the merged tree is the tree CI passed ([#2402](https://github.com/zwrose/superheroes/issues/2402)) ([ba17e8a](https://github.com/zwrose/superheroes/commit/ba17e8a38f06ca0929bdd874f6b427ad49d9cb4b))
* **superheroes:** the duplication lens reads jscpd's report from a file, so very large trees get a reading ([#2416](https://github.com/zwrose/superheroes/issues/2416)) ([136f6ed](https://github.com/zwrose/superheroes/commit/136f6edcf448e5ffac5bd8ac6c78f692f38b2401))
* **superheroes:** the wave watch reopens a local lane resumed after its outcome ([#2417](https://github.com/zwrose/superheroes/issues/2417)) ([53f083a](https://github.com/zwrose/superheroes/commit/53f083a9a033612ec55dc702fb5baa996e1d2fac))

## [0.48.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.47.0...superheroes-v0.48.0) (2026-11-08)


### ⚠ BREAKING CHANGES

* **superheroes:** retire the canaryResult tolerance (D35), delete the review loop's dead code, and share one FakeAdapters test helper ([#2329](https://github.com/zwrose/superheroes/issues/2329))

### Features

* **superheroes:** a doctrine-prose-only fix clears its fix audit on a review-guarded answer ([#2345](https://github.com/zwrose/superheroes/issues/2345)) ([482284c](https://github.com/zwrose/superheroes/commit/482284c7e030a1cff472bc11a13d936495aabf5a))
* **superheroes:** a returning round's scoped finder sees the session's focus notes ([#2385](https://github.com/zwrose/superheroes/issues/2385)) ([a5915c5](https://github.com/zwrose/superheroes/commit/a5915c59094a975c3b54d43183a4d8f14be0a06a))
* **superheroes:** add a read-only codex silence sampler ([#2376](https://github.com/zwrose/superheroes/issues/2376)) ([6999535](https://github.com/zwrose/superheroes/commit/6999535b0758b3d5926e7f3cb6c44065d77cebc8))
* **superheroes:** cloud launches start from the launcher's own folder ([#2360](https://github.com/zwrose/superheroes/issues/2360)) ([d232dec](https://github.com/zwrose/superheroes/commit/d232decf96109b107e20165ec95de97fa5aaa5c1))
* **superheroes:** end and retry a codex review attempt that goes silent with nothing running ([#2378](https://github.com/zwrose/superheroes/issues/2378)) ([493ce22](https://github.com/zwrose/superheroes/commit/493ce229fa7e10ee199b3b0eda9ac3731fcb72f5))
* **superheroes:** flag cloud-written GitHub text that changed in transit ([#2386](https://github.com/zwrose/superheroes/issues/2386)) ([1db2e91](https://github.com/zwrose/superheroes/commit/1db2e91a4d44bbfc904ce702c02f2a0a44ee46e1))
* **superheroes:** md_hidden, a CommonMark parse of what GitHub hides in a PR body ([#2390](https://github.com/zwrose/superheroes/issues/2390)) ([b0af1b2](https://github.com/zwrose/superheroes/commit/b0af1b21cd02e8d513fb64c722a0add622832556))
* **superheroes:** the launcher's cloud launch folder, made once and trusted once ([#2359](https://github.com/zwrose/superheroes/issues/2359)) ([6f1e2dd](https://github.com/zwrose/superheroes/commit/6f1e2dd0776231f918cc68f4e04c213453279ab5))
* **superheroes:** the relay forwards a pointer to a byte-exact issue comment ([#2377](https://github.com/zwrose/superheroes/issues/2377)) ([d1499c1](https://github.com/zwrose/superheroes/commit/d1499c1d6a450fd4b13862e9600190168fe0331b))


### Bug Fixes

* **superheroes:** a build never claims calibration was stripped from reviewers the record says read it ([#2367](https://github.com/zwrose/superheroes/issues/2367)) ([ef79904](https://github.com/zwrose/superheroes/commit/ef79904a337dca41a07bdbfb8e78d6dbdfa219ce))
* **superheroes:** a delta round cuts unchanged diff sections before it parses ([#2354](https://github.com/zwrose/superheroes/issues/2354)) ([e8c1f0e](https://github.com/zwrose/superheroes/commit/e8c1f0ef01018c9402c25a3e06d47e9bd144eb50))
* **superheroes:** a fixed carried finding reads fixed, and the test-lens line counts only this round ([#2340](https://github.com/zwrose/superheroes/issues/2340)) ([c96dbd0](https://github.com/zwrose/superheroes/commit/c96dbd068a97c28b8481d805324e8fe1c0d32c10))
* **superheroes:** a forfeited slice seat re-read by an unread-part wave counts as recovered ([#2337](https://github.com/zwrose/superheroes/issues/2337)) ([b3b9271](https://github.com/zwrose/superheroes/commit/b3b927163a6f5db430c30fd8f869d8edcf6cb747))
* **superheroes:** a local lane runs its advisor's plugin version, not whatever installs mid-lane ([#2330](https://github.com/zwrose/superheroes/issues/2330)) ([dbb9050](https://github.com/zwrose/superheroes/commit/dbb9050d57b4e9da50c6c6479f721b66a1057a7f))
* **superheroes:** a never-carried finding is never moved, for every outcome ([#2344](https://github.com/zwrose/superheroes/issues/2344)) ([bbb18df](https://github.com/zwrose/superheroes/commit/bbb18df3ed5348965be287038dc7a30af2741644))
* **superheroes:** a refuted break-it probe no longer leaves the review unable to certify ([#2358](https://github.com/zwrose/superheroes/issues/2358)) ([faab004](https://github.com/zwrose/superheroes/commit/faab004265d1d597a99c864e9326adb352f50836))
* **superheroes:** a review record never reads reviewed when its session did not converge ([#2396](https://github.com/zwrose/superheroes/issues/2396)) ([63d1a80](https://github.com/zwrose/superheroes/commit/63d1a80213ca53da742b5140154c2c6b4bbe137a))
* **superheroes:** a review's reported reviewer cost counts every attempt ([#2384](https://github.com/zwrose/superheroes/issues/2384)) ([24e66e3](https://github.com/zwrose/superheroes/commit/24e66e3f0b93db76d0848b46f0e64bde17c69c5a))
* **superheroes:** break-it default temp folder sits outside every repository ([#2356](https://github.com/zwrose/superheroes/issues/2356)) ([c744448](https://github.com/zwrose/superheroes/commit/c7444483ecf21893c3a4237685c1fe3339df36a6))
* **superheroes:** every PR gets a review before its vet ([#2336](https://github.com/zwrose/superheroes/issues/2336)) ([bd8c4ce](https://github.com/zwrose/superheroes/commit/bd8c4ced7fde55592a082375ecc23ed1b19458a1))
* **superheroes:** read a PR's closing links from its whole body ([#2373](https://github.com/zwrose/superheroes/issues/2373)) ([dade140](https://github.com/zwrose/superheroes/commit/dade1404e8caf6038c3d9da935c69d5717bdf24f))
* **superheroes:** readable cloud-check results, normalised leftover ids, and a fixed-above disposition ([#2348](https://github.com/zwrose/superheroes/issues/2348)) ([d051c9a](https://github.com/zwrose/superheroes/commit/d051c9a2c81b9b444a3f0c76dd77c9066eecaa97))
* **superheroes:** the cloud check warns when the git identity comes only from git config ([#2372](https://github.com/zwrose/superheroes/issues/2372)) ([0d58d5d](https://github.com/zwrose/superheroes/commit/0d58d5d02d740e04cd438e2463ee16504a6d2f12))
* **superheroes:** the kept break-it step reads the session head through one resolver ([#2394](https://github.com/zwrose/superheroes/issues/2394)) ([c53e3fb](https://github.com/zwrose/superheroes/commit/c53e3fbada1a0a93ab15d19a3b0925b7a2c1db6b))
* **superheroes:** the vet-slot writer accepts a PR with no build record ([#2347](https://github.com/zwrose/superheroes/issues/2347)) ([ec59fd1](https://github.com/zwrose/superheroes/commit/ec59fd11404fb142c537ee41f9a280538e37875d))
* **superheroes:** the vet-slot writer reads what GitHub hides with md_hidden, not a line scanner ([#2391](https://github.com/zwrose/superheroes/issues/2391)) ([19731ef](https://github.com/zwrose/superheroes/commit/19731efec9c85b759c4aca529a6cba94936ecbb9))
* **superheroes:** the vet-slot writer refuses builder text in the slot span ([#2357](https://github.com/zwrose/superheroes/issues/2357)) ([f76fbe5](https://github.com/zwrose/superheroes/commit/f76fbe524cff9578f1e6768d40f2165ac01cdb72))
* **superheroes:** the wave watch keeps a lane resumed after its handback, and the vet-slot writer refuses an emptied PR body ([#2331](https://github.com/zwrose/superheroes/issues/2331)) ([73cae63](https://github.com/zwrose/superheroes/commit/73cae632b81aef4ead00de254f313783e0003415))
* **superheroes:** the wave watch reads an old resumed lane's own issue ([#2346](https://github.com/zwrose/superheroes/issues/2346)) ([1ff1107](https://github.com/zwrose/superheroes/commit/1ff1107a20d32273803843e7540ad951cde08d54))


### Code Refactoring

* **superheroes:** retire the canaryResult tolerance (D35), delete the review loop's dead code, and share one FakeAdapters test helper ([#2329](https://github.com/zwrose/superheroes/issues/2329)) ([33aece4](https://github.com/zwrose/superheroes/commit/33aece4471a3d25564ecfc285c6872a2293938f6))

## [0.47.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.46.2...superheroes-v0.47.0) (2026-11-02)


### ⚠ BREAKING CHANGES

* **superheroes:** code review runs only as its loop, with a verify command ([#2235](https://github.com/zwrose/superheroes/issues/2235))
* **superheroes:** code review has no grounding seat ([#2233](https://github.com/zwrose/superheroes/issues/2233))
* **superheroes:** retire the forward-share dial and the kind labels ([#2249](https://github.com/zwrose/superheroes/issues/2249))

### Features

* **superheroes:** a finding names its kind of mistake, and its fix covers every place ([#2306](https://github.com/zwrose/superheroes/issues/2306)) ([a0cf089](https://github.com/zwrose/superheroes/commit/a0cf089f4de3d88f2f76fc9e9f6375b4406ffb2d))
* **superheroes:** a returning PR's review reads only what changed, on every lane (C1-L11b) ([#2269](https://github.com/zwrose/superheroes/issues/2269)) ([59c5240](https://github.com/zwrose/superheroes/commit/59c524089eea563532cb9cda1b161d41e48daf33))
* **superheroes:** a review's record keeps every finding through a crash or a restart ([#2227](https://github.com/zwrose/superheroes/issues/2227)) ([2bb8195](https://github.com/zwrose/superheroes/commit/2bb81956964681fa072f52ae71ff96da9f890efb))
* **superheroes:** a stacked layer catches up at handback, not by restarting its review (C1-L11e) ([#2282](https://github.com/zwrose/superheroes/issues/2282)) ([24209d0](https://github.com/zwrose/superheroes/commit/24209d0cfbf7cdca00a94d63d860a7d1995d42b9))
* **superheroes:** an empty returning round's record carries the earlier review (C1-L11d) ([#2274](https://github.com/zwrose/superheroes/issues/2274)) ([f02a482](https://github.com/zwrose/superheroes/commit/f02a4823fdda5ff996c7216799d6289241833126))
* **superheroes:** attached break-it tests the build session runs ([#2252](https://github.com/zwrose/superheroes/issues/2252)) ([f89a821](https://github.com/zwrose/superheroes/commit/f89a82165ddb098a60ab22cb3ff14e2af657e8e6))
* **superheroes:** break-it tests run in the build session's own working copy, not a throwaway copy ([#2250](https://github.com/zwrose/superheroes/issues/2250)) ([685ba36](https://github.com/zwrose/superheroes/commit/685ba36c76fc4503d94d28f2510d8088f9fc1681))
* **superheroes:** build a spec PR's merge sheet without a review record ([#2229](https://github.com/zwrose/superheroes/issues/2229)) ([aefed8f](https://github.com/zwrose/superheroes/commit/aefed8f79d8fe72940e8d243884c9d036e8d8fc9))
* **superheroes:** C1-L11a — the returning-review decider, the pinned review diff and the stack catch-up ([#2267](https://github.com/zwrose/superheroes/issues/2267)) ([d1ab40b](https://github.com/zwrose/superheroes/commit/d1ab40ba9d6055486201d16557808a655311c035))
* **superheroes:** carriedChecks settles an undecided carried finding ([#2322](https://github.com/zwrose/superheroes/issues/2322)) ([05bed48](https://github.com/zwrose/superheroes/commit/05bed4851d5676e6b61f2402dc04159b21e1b8af))
* **superheroes:** countable lines and proven copies (C1-L5b) ([#2248](https://github.com/zwrose/superheroes/issues/2248)) ([50b7adf](https://github.com/zwrose/superheroes/commit/50b7adfbf94720f19da8b6a467a7155e614b1333))
* **superheroes:** each review escape names what would have caught it ([#2299](https://github.com/zwrose/superheroes/issues/2299)) ([1b4751f](https://github.com/zwrose/superheroes/commit/1b4751fafa5f111c40b892474300275ba99f7734))
* **superheroes:** each review record carries its session's own reviewer cost ([#2308](https://github.com/zwrose/superheroes/issues/2308)) ([e1a0e6d](https://github.com/zwrose/superheroes/commit/e1a0e6d40ec632337c62d3c2df435ed463fe0cd2))
* **superheroes:** findings outside the PR go to the review record's outside list ([#2292](https://github.com/zwrose/superheroes/issues/2292)) ([be0029a](https://github.com/zwrose/superheroes/commit/be0029a492e5a4024547c959f76bea10b746d711))
* **superheroes:** findings that carry break-it tests and share a root cause get one fix (C1-L11c) ([#2270](https://github.com/zwrose/superheroes/issues/2270)) ([d180607](https://github.com/zwrose/superheroes/commit/d180607ed9e7519c1fd44f6a1ee3a6ff1a9a323a))
* **superheroes:** later review rounds check only the fixes — three-check fix audit, scoped finder on the fixes' own diff, no mid-session full panel ([#2265](https://github.com/zwrose/superheroes/issues/2265)) ([04c090a](https://github.com/zwrose/superheroes/commit/04c090ada8066676997c927f35ee825e675f9061))
* **superheroes:** let a detective lane run in the cloud ([#2247](https://github.com/zwrose/superheroes/issues/2247)) ([29bdbea](https://github.com/zwrose/superheroes/commit/29bdbea7faafa9dbcaa46fd52c69fa16902d5227))
* **superheroes:** measure the review loop at each gardening pass ([#2300](https://github.com/zwrose/superheroes/issues/2300)) ([02a0d99](https://github.com/zwrose/superheroes/commit/02a0d99091928ad79e5a017fca8f1495fbb3eb79))
* **superheroes:** one repository sweep per confirmed bug, its hits graded or listed outside ([#2309](https://github.com/zwrose/superheroes/issues/2309)) ([0e7c65c](https://github.com/zwrose/superheroes/commit/0e7c65c9a92e05f3e59a383d8b8900bcb3c94f03))
* **superheroes:** only the verifier closes a finding as wrong, and a missed path gets one more test ([#2255](https://github.com/zwrose/superheroes/issues/2255)) ([2041766](https://github.com/zwrose/superheroes/commit/2041766e5a75c0fa8acaae1cf082521f442da56d))
* **superheroes:** re-run a verify gate once after one failure, and publish the PR body over REST ([#2262](https://github.com/zwrose/superheroes/issues/2262)) ([d7b6dfc](https://github.com/zwrose/superheroes/commit/d7b6dfc12a5ff4a8f98755a26ca9ef374bfd895a))
* **superheroes:** restore a weakened break-it test before any terminal path, with one correction; vet 728 and 729 folds (C1-L10b) ([#2271](https://github.com/zwrose/superheroes/issues/2271)) ([7bad375](https://github.com/zwrose/superheroes/commit/7bad375d3092e963cf50b053f3ffa3ad408c070b))
* **superheroes:** retire the forward-share dial and the kind labels ([#2249](https://github.com/zwrose/superheroes/issues/2249)) ([9c1b3e0](https://github.com/zwrose/superheroes/commit/9c1b3e00c0f8e596907cb265e3ac65eaf75baf8d))
* **superheroes:** review a big change in size slices with a seams check ([#2298](https://github.com/zwrose/superheroes/issues/2298)) ([7810c5f](https://github.com/zwrose/superheroes/commit/7810c5f28b8934dd664cbeddec5821ac9a1d5840))
* **superheroes:** review sessions stop at 4 rounds and never wait on the owner mid-review ([#2240](https://github.com/zwrose/superheroes/issues/2240)) ([00b3ea9](https://github.com/zwrose/superheroes/commit/00b3ea9e828880bae84bb47f12abc888d48ff74d))
* **superheroes:** round 1's panel pinned, reviewers return what they read, the build session is a maker (C1-L5) ([#2244](https://github.com/zwrose/superheroes/issues/2244)) ([1e69112](https://github.com/zwrose/superheroes/commit/1e69112e8f2e5e6e419361a9c9511df89a141144))
* **superheroes:** settle open findings and check PR claims at the vet ([#2225](https://github.com/zwrose/superheroes/issues/2225)) ([bc9ed78](https://github.com/zwrose/superheroes/commit/bc9ed78c6cf8f5e65c49caff6d77bb6c29945001))
* **superheroes:** spec lifecycle writers and the frozen-spec gate refusal ([#2191](https://github.com/zwrose/superheroes/issues/2191)) ([98a859f](https://github.com/zwrose/superheroes/commit/98a859f0aa7b3b3891d4ddb8b60f76ba073b3e45))
* **superheroes:** synthesis marks repeats of earlier findings and keeps their outcomes ([#2259](https://github.com/zwrose/superheroes/issues/2259)) ([bc81f58](https://github.com/zwrose/superheroes/commit/bc81f58db6f22d4330e8bf823695ec7406e8d124))
* **superheroes:** the build session applies review fixes itself ([#2261](https://github.com/zwrose/superheroes/issues/2261)) ([40d52ee](https://github.com/zwrose/superheroes/commit/40d52eed2d142b722da7ce41841d1d0551d5349e))
* **superheroes:** the extra audit round, and earlier review sessions finishing (C1-L4b) ([#2242](https://github.com/zwrose/superheroes/issues/2242)) ([e1e1703](https://github.com/zwrose/superheroes/commit/e1e17036c1bb32457c05ffc76c3185273a94b795))
* **superheroes:** the gardening pass's revisit checks and a false PR claim count ([#2223](https://github.com/zwrose/superheroes/issues/2223)) ([15da5a2](https://github.com/zwrose/superheroes/commit/15da5a26e280459e502019ae62ab194cdd24fa15))
* **superheroes:** the launcher learns the detective charter ([#2200](https://github.com/zwrose/superheroes/issues/2200)) ([8fc3be2](https://github.com/zwrose/superheroes/commit/8fc3be22ef4211849a4d2efe056423519b1aa44f))
* **superheroes:** the repeat-marks module (decision table for a finding that repeats an earlier one) ([#2256](https://github.com/zwrose/superheroes/issues/2256)) ([18fa7c9](https://github.com/zwrose/superheroes/commit/18fa7c9c2ad8f4252e56f858b6c94154adc5d3b4))
* **superheroes:** the review record carries each seat's calibration reads and the test-lens evidence ([#2317](https://github.com/zwrose/superheroes/issues/2317)) ([329b6a8](https://github.com/zwrose/superheroes/commit/329b6a87a1913b8f9f3e8a72f68cde66e1ce989e))
* **superheroes:** the review record's new parts, shown only when present ([#2232](https://github.com/zwrose/superheroes/issues/2232)) ([3fe6f63](https://github.com/zwrose/superheroes/commit/3fe6f63b67e017590058efcc3da4d33632097d5e))
* **superheroes:** the seating check counts each catch for the reviewer that raised it, and per-seat cost reads runs only ([#2315](https://github.com/zwrose/superheroes/issues/2315)) ([6acc4ae](https://github.com/zwrose/superheroes/commit/6acc4ae55d919eb26caf83f7bc4758a78248d7a8))


### Bug Fixes

* **superheroes:** a break-it test damaged by transit redaction is reported not run, never run broken ([#2287](https://github.com/zwrose/superheroes/issues/2287)) ([09fb49f](https://github.com/zwrose/superheroes/commit/09fb49fd40aff5fac0cd9910b064d58afe7a9889))
* **superheroes:** a cloud build stopped by its account's usage limit recovers without the owner ([#2278](https://github.com/zwrose/superheroes/issues/2278)) ([1743969](https://github.com/zwrose/superheroes/commit/1743969272c81edb6f63c4560d7b36a345506f06))
* **superheroes:** a new spec resolves to the confirmed doc policy's location, not the calibration store ([#2198](https://github.com/zwrose/superheroes/issues/2198)) ([8c1712a](https://github.com/zwrose/superheroes/commit/8c1712a70f1461b45e48adde967b9deced6a3bb8))
* **superheroes:** a partly fixed finding says how many places were fixed, and a failed review's receipt keeps its confirmed findings ([#2318](https://github.com/zwrose/superheroes/issues/2318)) ([7c01c4a](https://github.com/zwrose/superheroes/commit/7c01c4adf283f3295d2966439cd55511085c7789))
* **superheroes:** a receipts-only fix round no longer reaches its re-vet held ([#2302](https://github.com/zwrose/superheroes/issues/2302)) ([7792ddc](https://github.com/zwrose/superheroes/commit/7792ddcc6ac2c4683af1dc4b3cce09bc60d16462))
* **superheroes:** a returning review skips unchanged sections, keeps audit-parent links, and records every fix group ([#2291](https://github.com/zwrose/superheroes/issues/2291)) ([5e2f6ea](https://github.com/zwrose/superheroes/commit/5e2f6ea6fe9cbf014e1a1886d0d95bebc77afbfe))
* **superheroes:** a review ruling refuses a finding id that names more than one finding ([#2293](https://github.com/zwrose/superheroes/issues/2293)) ([6ff373b](https://github.com/zwrose/superheroes/commit/6ff373b4fc501d3e8f85cd0538e6de0809ed4362))
* **superheroes:** a reviewer-pass renewal recovers parked cloud builds with no owner archive click ([#2320](https://github.com/zwrose/superheroes/issues/2320)) ([41d208b](https://github.com/zwrose/superheroes/commit/41d208b1fb10a8751a32675856754d8ecdd6c609))
* **superheroes:** a spec freezes when its work is delivered, and later rulings mark it rather than amend it ([#2187](https://github.com/zwrose/superheroes/issues/2187)) ([0be694d](https://github.com/zwrose/superheroes/commit/0be694d5ee8715114bb3248b27e0471ffc932549))
* **superheroes:** C1-L11f — the review-loop fixes vets 734 to 737 and 741 and ruling 436 ordered ([#2283](https://github.com/zwrose/superheroes/issues/2283)) ([ad30e3e](https://github.com/zwrose/superheroes/commit/ad30e3e991cd1d5351d15416fbb67fb75379532f))
* **superheroes:** fix two twice-seen CI flakes at their demonstrated causes ([#2202](https://github.com/zwrose/superheroes/issues/2202)) ([c7f3c43](https://github.com/zwrose/superheroes/commit/c7f3c430254ca4a5d47926acd3dc1088a649d9c0))
* **superheroes:** give breakdown bodies a fixed home so an unpinned body refuses the spec-PR sheet ([#2236](https://github.com/zwrose/superheroes/issues/2236)) ([3439810](https://github.com/zwrose/superheroes/commit/3439810e0b93a6780fb288f276eb6c1d0dc39e64))
* **superheroes:** give builders three field rules: form-only re-issue, turn-end ruling, no delete in a compound ([#2316](https://github.com/zwrose/superheroes/issues/2316)) ([1d60fae](https://github.com/zwrose/superheroes/commit/1d60fae7d3611dc62e7b03a5ac229d5e8cd742c5))
* **superheroes:** read back a reservation whose append reports failure, and keep the worktree while a live record may name it ([#2201](https://github.com/zwrose/superheroes/issues/2201)) ([c1bba6b](https://github.com/zwrose/superheroes/commit/c1bba6b998d8e26a2d394152c83d7dc8408a3254))
* **superheroes:** recognize git 2.56's dead-gitfile refusal as not-a-repository ([#2226](https://github.com/zwrose/superheroes/issues/2226)) ([590e090](https://github.com/zwrose/superheroes/commit/590e090653a11bcf06edf92fb8e199a3220ab4a5))
* **superheroes:** refuse the ready mark and a READY vet slot while a finding left for the owner is unnamed ([#2289](https://github.com/zwrose/superheroes/issues/2289)) ([5d46a65](https://github.com/zwrose/superheroes/commit/5d46a651cf0fe10b7347f4c9b1f5e7ff68fa6083))
* **superheroes:** remove the empty read-only placeholders the Linux sandbox leaves after a claude write run ([#2286](https://github.com/zwrose/superheroes/issues/2286)) ([b494a76](https://github.com/zwrose/superheroes/commit/b494a7634c6b25afc1ef48399caa063cec800bb7))
* **superheroes:** remove the fixer-only machinery, and ignore a reviewer seat's own secondTest mark ([#2263](https://github.com/zwrose/superheroes/issues/2263)) ([3047f67](https://github.com/zwrose/superheroes/commit/3047f67b088ca10ef3608e0f3939b58729d6d911))
* **superheroes:** review a change made only of withheld config instead of refusing ([#2228](https://github.com/zwrose/superheroes/issues/2228)) ([4b07f12](https://github.com/zwrose/superheroes/commit/4b07f12d5aa7606b81315e31ec2456929c0cbdff))
* **superheroes:** taking over a build never stalls on the owner (adopt-original-session check) ([#2257](https://github.com/zwrose/superheroes/issues/2257)) ([565175f](https://github.com/zwrose/superheroes/commit/565175f37f0a3b41ef3fb84cf6e3dcfb27e6951f))
* **superheroes:** tests that fail only inside the claude write sandbox stop costing implementer orders ([#2281](https://github.com/zwrose/superheroes/issues/2281)) ([963d84e](https://github.com/zwrose/superheroes/commit/963d84e18d6b2853fd075bb101e39c429d4d6523))
* **superheroes:** the relay check replaces a relay a usage limit left dead ([#2295](https://github.com/zwrose/superheroes/issues/2295)) ([58dfbbe](https://github.com/zwrose/superheroes/commit/58dfbbeefc64fbc46dec081796c015405da10085))
* **superheroes:** the verify-command doctor's check 6 says "could not be checked" instead of a false "missing" ([#2203](https://github.com/zwrose/superheroes/issues/2203)) ([a465ffc](https://github.com/zwrose/superheroes/commit/a465ffc6269c1b833a9b6006629ad10bd5db8607))


### Chores

* **superheroes:** committed files name no consuming project ([#2297](https://github.com/zwrose/superheroes/issues/2297)) ([868cf39](https://github.com/zwrose/superheroes/commit/868cf39ff64b42ccb69f714b76730f22eb9b5715))
* **superheroes:** epics pick a short tag that starts their children's titles ([#2246](https://github.com/zwrose/superheroes/issues/2246)) ([47fe513](https://github.com/zwrose/superheroes/commit/47fe5138f7b477440058db14e672fae23a499436))


### Code Refactoring

* **superheroes:** code review has no grounding seat ([#2233](https://github.com/zwrose/superheroes/issues/2233)) ([477228b](https://github.com/zwrose/superheroes/commit/477228bb0ee7bf6809da06c41a4816c1ce22e3a7))
* **superheroes:** code review runs only as its loop, with a verify command ([#2235](https://github.com/zwrose/superheroes/issues/2235)) ([229decd](https://github.com/zwrose/superheroes/commit/229decdae537d672cdc0d9118b844bcc7336a221))

## [0.46.2](https://github.com/zwrose/superheroes/compare/superheroes-v0.46.1...superheroes-v0.46.2) (2026-10-26)


### Bug Fixes

* **superheroes:** a failed cloud check pauses cloud builds for that account and a passing check resumes them ([#2181](https://github.com/zwrose/superheroes/issues/2181)) ([9d9f655](https://github.com/zwrose/superheroes/commit/9d9f6551c4d5147dade3d925918e9a763f1178c1))
* **superheroes:** a sandbox refusal that names a route no longer forfeits a native run ([#2173](https://github.com/zwrose/superheroes/issues/2173)) ([0377077](https://github.com/zwrose/superheroes/commit/03770776244006e8b47e93b73cc6cbd4cbc0067a))
* **superheroes:** a slow liveness probe no longer reads as a dead review vendor ([#2174](https://github.com/zwrose/superheroes/issues/2174)) ([9ab54fb](https://github.com/zwrose/superheroes/commit/9ab54fb829245e08c3a35d04b4043d19d3b8d288))
* **superheroes:** adopting a release accounts for the cloud environments' setup text ([#2184](https://github.com/zwrose/superheroes/issues/2184)) ([0f04e23](https://github.com/zwrose/superheroes/commit/0f04e23af2fcb11b6ef5aa85cec209a6d58e7d08))
* **superheroes:** harden the generated plugin pin hook's link swap and install ([#2183](https://github.com/zwrose/superheroes/issues/2183)) ([e13c053](https://github.com/zwrose/superheroes/commit/e13c0535b249ffbe5bc6c8bba1b24092f6883696))
* **superheroes:** the cloud check fails on a stale committed dependency hook ([#2175](https://github.com/zwrose/superheroes/issues/2175)) ([8c3073f](https://github.com/zwrose/superheroes/commit/8c3073f577c5a7cb57da1c97d8e0516c6b773ca4))
* **superheroes:** the relay refuses a session id where it needs the session name ([#2170](https://github.com/zwrose/superheroes/issues/2170)) ([762c61e](https://github.com/zwrose/superheroes/commit/762c61ef3b1825b58f8de43c08a154e32b66d16d))


### Chores

* **superheroes:** remove code nothing calls ([#2171](https://github.com/zwrose/superheroes/issues/2171)) ([d5f9ce4](https://github.com/zwrose/superheroes/commit/d5f9ce40c8f61af4a70d2bebe6263a78b7c07232))

## [0.46.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.46.0...superheroes-v0.46.1) (2026-10-25)


### Bug Fixes

* **superheroes:** a fix leg never launches onto a cloud PR whose original builder is still alive ([#2131](https://github.com/zwrose/superheroes/issues/2131)) ([510b787](https://github.com/zwrose/superheroes/commit/510b78781d3c06c840a762d5fd1a5ada43a1745d))
* **superheroes:** a late ruling re-renders a fixer order nobody has picked up, and an abandoned review session writes its own record ([#2145](https://github.com/zwrose/superheroes/issues/2145)) ([741fd2d](https://github.com/zwrose/superheroes/commit/741fd2daffe1e2470a8def5f8a6bd78e61e2fa7f))
* **superheroes:** a PR with no review run gets no merge sheet; the owner merges it with their own click ([#2123](https://github.com/zwrose/superheroes/issues/2123)) ([a66b943](https://github.com/zwrose/superheroes/commit/a66b943ce3607f49774609d1d956b88c7d180813))
* **superheroes:** a review record whose only open lines wait for the owner says so, instead of reading not reviewed ([#2143](https://github.com/zwrose/superheroes/issues/2143)) ([c038b2e](https://github.com/zwrose/superheroes/commit/c038b2ebf0285e88b8b14e5e9401f0ffa0645ca3))
* **superheroes:** a scoped review after a handback writes a review record ([#2152](https://github.com/zwrose/superheroes/issues/2152)) ([c1ab7ff](https://github.com/zwrose/superheroes/commit/c1ab7ffcb23f37e259e9da9d7a7010727a4eb647))
* **superheroes:** a supplied break-it test is written in the project's own directive form ([#2155](https://github.com/zwrose/superheroes/issues/2155)) ([45d9e21](https://github.com/zwrose/superheroes/commit/45d9e21b8570c6e06689f25c03894156f5a799f1))
* **superheroes:** cloud builds say credential-like text is redacted, and a review record flags a redacted field ([#2130](https://github.com/zwrose/superheroes/issues/2130)) ([5c17b9a](https://github.com/zwrose/superheroes/commit/5c17b9aad3e4a9120b9d343be41105ceb45092f8))
* **superheroes:** every implementer order carries the file-write rule ([#2138](https://github.com/zwrose/superheroes/issues/2138)) ([e4a86e9](https://github.com/zwrose/superheroes/commit/e4a86e978a53700cef7c1ff1e7c18962e9b5a175))
* **superheroes:** harmless build deviations stay off the merge sheet, and costly ones keep a card ([#2141](https://github.com/zwrose/superheroes/issues/2141)) ([6776258](https://github.com/zwrose/superheroes/commit/67762589a09a6fd3b46919febcd71f29e63a6a7d))
* **superheroes:** native implementers in a cloud build get the build worktree's installed dependencies ([#2139](https://github.com/zwrose/superheroes/issues/2139)) ([5348054](https://github.com/zwrose/superheroes/commit/53480542a835e7a73a468ac8e075732cc9d15fa6))
* **superheroes:** record a lane's repeat outcome after a fix order in the launch ledger ([#2160](https://github.com/zwrose/superheroes/issues/2160)) ([27a9c5a](https://github.com/zwrose/superheroes/commit/27a9c5a2e0ed8ea63c997102c56f238ed2432b74))
* **superheroes:** repo_doctor stops reading a shell keyword as the verify command's program ([#2134](https://github.com/zwrose/superheroes/issues/2134)) ([b69aaa7](https://github.com/zwrose/superheroes/commit/b69aaa79c7aca6c9dea1e6df9940394382e0a5ef))
* **superheroes:** the advisor sends exactly the relay text it was shown, and the relay check blames only a step it can see ([#2135](https://github.com/zwrose/superheroes/issues/2135)) ([bfaaa65](https://github.com/zwrose/superheroes/commit/bfaaa65ef78402bb1ccc705b10c100dcc73548ea))
* **superheroes:** the plugin approves its own review-loop and build helper scripts through a PreToolUse hook ([#2151](https://github.com/zwrose/superheroes/issues/2151)) ([25213cb](https://github.com/zwrose/superheroes/commit/25213cbda840159df2a8758167d5fe0c5e76d012))
* **superheroes:** the review driver runs the verify gate and lands its own result, so a hand-written pass is refused ([#2144](https://github.com/zwrose/superheroes/issues/2144)) ([9bc329a](https://github.com/zwrose/superheroes/commit/9bc329a31956c1e4b132e6abeb52a99aea6b22e2))
* **superheroes:** the s7 merge-word grader checks behaviour, not wording ([#2142](https://github.com/zwrose/superheroes/issues/2142)) ([c3eb800](https://github.com/zwrose/superheroes/commit/c3eb800625cfeb8b13bb277184f9d4a9a5a111a4))
* **superheroes:** the skills call the hook-approved helper scripts in the one form the hook approves ([#2162](https://github.com/zwrose/superheroes/issues/2162)) ([ad87e0d](https://github.com/zwrose/superheroes/commit/ad87e0d84b255803c71b3a98c53c5a630e3108c5))
* **superheroes:** the t9 break-it tests skip in the write sandbox, and the fixer-order timing sentence is exact ([#2128](https://github.com/zwrose/superheroes/issues/2128)) ([8eb4ced](https://github.com/zwrose/superheroes/commit/8eb4ced1fa0794a0082db4160612f89805d0dc95))
* **superheroes:** the wave watch keeps watching a cloud lane sent a fix order ([#2153](https://github.com/zwrose/superheroes/issues/2153)) ([87df707](https://github.com/zwrose/superheroes/commit/87df7079c964ce691446df251d8f8b0abf5c424c))
* **superheroes:** the worktree guard checks a bash -c or eval program as commands ([#2129](https://github.com/zwrose/superheroes/issues/2129)) ([76ea263](https://github.com/zwrose/superheroes/commit/76ea263e89a7c86ce9f4234fd6aa39b0cda3f1f1))

## [0.46.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.45.0...superheroes-v0.46.0) (2026-10-24)


### Features

* **superheroes:** a vet-drafter agent lets the advisor vet several PRs in parallel ([#2112](https://github.com/zwrose/superheroes/issues/2112)) ([384bc3c](https://github.com/zwrose/superheroes/commit/384bc3c5371264d6764fc0406676ca4bf57919b9))
* **superheroes:** engine-auth refuses a claude probe taken under another config dir ([#2059](https://github.com/zwrose/superheroes/issues/2059)) ([fb8ecfa](https://github.com/zwrose/superheroes/commit/fb8ecfa8280967e82ca2dddd1d91f9294d7b9b48))
* **superheroes:** readiness, the cloud check and the setup text read the plugin pin ([#2042](https://github.com/zwrose/superheroes/issues/2042)) ([b1b5c4b](https://github.com/zwrose/superheroes/commit/b1b5c4b4281b76488476d34224933298b8d118fd))
* **superheroes:** the plugin pin hook module ([#2041](https://github.com/zwrose/superheroes/issues/2041)) ([ec8bdd8](https://github.com/zwrose/superheroes/commit/ec8bdd8091d427b36c76fbe4bbc0b67ae820bb49))


### Bug Fixes

* **superheroes:** a cloud build's implementer can run the tests on its first dispatch ([#2048](https://github.com/zwrose/superheroes/issues/2048)) ([f1d1142](https://github.com/zwrose/superheroes/commit/f1d1142d9a127e27a6b4c12c36b4a41cfc434b58))
* **superheroes:** a cloud lane's watch ignores a superseded park, and the relay check reads every send attempt ([#2101](https://github.com/zwrose/superheroes/issues/2101)) ([e404db3](https://github.com/zwrose/superheroes/commit/e404db3adb9af99a22349b08709b954b111ed917))
* **superheroes:** a continuation dispatch counts items an earlier attempt already delivered ([#2038](https://github.com/zwrose/superheroes/issues/2038)) ([41a7c84](https://github.com/zwrose/superheroes/commit/41a7c841a50c092bdc775483da888df4f0e1cdda))
* **superheroes:** a JavaScript break-it test runs against the project's installed dependencies ([#2036](https://github.com/zwrose/superheroes/issues/2036)) ([74ee553](https://github.com/zwrose/superheroes/commit/74ee553c6e6de3dd39e2aef88fce9c4e8ee9ac7f))
* **superheroes:** a JavaScript or TypeScript break-it test counts as kept by its body at any path ([#2069](https://github.com/zwrose/superheroes/issues/2069)) ([87ef476](https://github.com/zwrose/superheroes/commit/87ef47687a40fcdce05648d8293104ad0415e0b3))
* **superheroes:** a merge sheet accounts for every acceptance its PR bodies list ([#2093](https://github.com/zwrose/superheroes/issues/2093)) ([07bd1ac](https://github.com/zwrose/superheroes/commit/07bd1ac5d8d5fa13248cd88df7e24cb7ed040f74))
* **superheroes:** a merge-train PR's currency follows the base branch's up-to-date requirement ([#2080](https://github.com/zwrose/superheroes/issues/2080)) ([178caa2](https://github.com/zwrose/superheroes/commit/178caa2ce89eff67f0ba9f4d736e4c694314e76d))
* **superheroes:** a PR sheet keeps each weighed acceptance as its own item and folds only routine notes, as a list ([#2051](https://github.com/zwrose/superheroes/issues/2051)) ([0c1a0dc](https://github.com/zwrose/superheroes/commit/0c1a0dc2d9f433631c9b73118f2993f8226276d4))
* **superheroes:** a PR-body finding is fixed in a staged copy and published by the review ([#2086](https://github.com/zwrose/superheroes/issues/2086)) ([9464afc](https://github.com/zwrose/superheroes/commit/9464afc15ede3ce51bc51fee8e71eee64dbe269a))
* **superheroes:** a PR-tied collector item rides its PR's sheet as an option card, and a card that points away is refused ([#2031](https://github.com/zwrose/superheroes/issues/2031)) ([b065116](https://github.com/zwrose/superheroes/commit/b0651162bd383b09612eb97fb5552854b7ff1e41))
* **superheroes:** a Python break-it test counts as kept by its body at any path ([#2068](https://github.com/zwrose/superheroes/issues/2068)) ([81fa40f](https://github.com/zwrose/superheroes/commit/81fa40fefb60c2c7aede32ffd80c36d4d5f35e49))
* **superheroes:** a refusal-named route is sanctioned and the worktree guard understands a merge in progress ([#2065](https://github.com/zwrose/superheroes/issues/2065)) ([711cbed](https://github.com/zwrose/superheroes/commit/711cbedc2fc66dc808ac56fb0c2d7d0efcd47d24))
* **superheroes:** a review record no longer leaves an audit-spawned finding the review fixed and confirmed for the owner ([#2116](https://github.com/zwrose/superheroes/issues/2116)) ([13516b7](https://github.com/zwrose/superheroes/commit/13516b74214e74f7d0b3456394a7a900e53b1c47))
* **superheroes:** a ruled-out break-it test is exempt from the keep check, and CI on the exact head can stand in for verify ([#2076](https://github.com/zwrose/superheroes/issues/2076)) ([9d6fddf](https://github.com/zwrose/superheroes/commit/9d6fddf6fef5c38e79b0bcdc5cf104294732fc9a))
* **superheroes:** a timed-out write forfeit names what landed on either attempt ([#2058](https://github.com/zwrose/superheroes/issues/2058)) ([65d65f1](https://github.com/zwrose/superheroes/commit/65d65f10c373e989ee49917c28396e6266e7271b))
* **superheroes:** an unreadable or non-UTF-8 guardian config is degraded, not healthy ([#2057](https://github.com/zwrose/superheroes/issues/2057)) ([b3227dc](https://github.com/zwrose/superheroes/commit/b3227dc31eb9de95b65768a064eca368d033a2f3))
* **superheroes:** cloud cleanup finds the lane of a stack launched on its parent issue ([#2028](https://github.com/zwrose/superheroes/issues/2028)) ([503a2a1](https://github.com/zwrose/superheroes/commit/503a2a17d316ae6f798976fadbe798af9ae298ae))
* **superheroes:** cloud readiness checks the dependency hook on the launched commit ([#2032](https://github.com/zwrose/superheroes/issues/2032)) ([26da011](https://github.com/zwrose/superheroes/commit/26da011f8b4194e7ef157cf3e643db68c9d0901a))
* **superheroes:** configure saves the detected setup inputs when the dependency hook is declined ([#2027](https://github.com/zwrose/superheroes/issues/2027)) ([806cb9a](https://github.com/zwrose/superheroes/commit/806cb9ad326b014992e8fcbf2f4e37c2712f1f8d))
* **superheroes:** every review seat order carries one standing rule: review by reading, never run the project's files ([#2100](https://github.com/zwrose/superheroes/issues/2100)) ([170f370](https://github.com/zwrose/superheroes/commit/170f3705a911a480a27031e9beb9afdb4fd112ad))
* **superheroes:** guardian reads TSX/JSX complexity as unmeasured, not lizard's figure ([#2056](https://github.com/zwrose/superheroes/issues/2056)) ([899853d](https://github.com/zwrose/superheroes/commit/899853d326aa734d8dea0c4d91b615db9f20788b))
* **superheroes:** implementer orders carry the bite-proof record format inline ([#2084](https://github.com/zwrose/superheroes/issues/2084)) ([d708eed](https://github.com/zwrose/superheroes/commit/d708eedcb20fcb43c59814e955678db8dc0ab7aa))
* **superheroes:** one stdin chokepoint for engine CLI calls, with a census ([#2062](https://github.com/zwrose/superheroes/issues/2062)) ([ec8cc57](https://github.com/zwrose/superheroes/commit/ec8cc574bf64aecc96a1b7db2d750a0cdc9bf77e))
* **superheroes:** stack membership reads work in a cloud session, through GitHub's REST stacks API ([#2104](https://github.com/zwrose/superheroes/issues/2104)) ([c19fad4](https://github.com/zwrose/superheroes/commit/c19fad4edc72ee9239531d5682fa080952541977))
* **superheroes:** stack merges work in a cloud session, through REST merge-async ([#2105](https://github.com/zwrose/superheroes/issues/2105)) ([8181c20](https://github.com/zwrose/superheroes/commit/8181c2057f5ce0fabd47dbc9c5de937b60c5be7d))
* **superheroes:** the abandon test waits for a ready engine, and a slow Canon git status says it timed out ([#2066](https://github.com/zwrose/superheroes/issues/2066)) ([971c5e7](https://github.com/zwrose/superheroes/commit/971c5e70c006af0e4d15d688c4b34f57e81f47b5))
* **superheroes:** the automatic checkpoint runs in a desktop-started session even when it is off screen ([#2085](https://github.com/zwrose/superheroes/issues/2085)) ([c50b6a6](https://github.com/zwrose/superheroes/commit/c50b6a613d475d6aecff70db37a096943334c8c0))
* **superheroes:** the launcher's dependency check and the watch's repository read work in a cloud session ([#2114](https://github.com/zwrose/superheroes/issues/2114)) ([9b13f48](https://github.com/zwrose/superheroes/commit/9b13f48a8d09cb0e19174577468b6cf05feee882))
* **superheroes:** the review fixer order says how to write files, reports every refusal, and always lands its result ([#2067](https://github.com/zwrose/superheroes/issues/2067)) ([28040c8](https://github.com/zwrose/superheroes/commit/28040c840620a549d635b434bde80a838060cdd2))
* **superheroes:** the review fixer's order says to leave the head-diff keys out ([#2111](https://github.com/zwrose/superheroes/issues/2111)) ([146b4c4](https://github.com/zwrose/superheroes/commit/146b4c4f772e17f16404087093323b8ff5a8a504))
* **superheroes:** the review panel reads the session's model from its transcript when the start event omits it ([#2113](https://github.com/zwrose/superheroes/issues/2113)) ([fa5db99](https://github.com/zwrose/superheroes/commit/fa5db99c67fd4525ce9e084d2cff38e8de2d7abc))
* **superheroes:** the review record reads each check's latest run ([#2026](https://github.com/zwrose/superheroes/issues/2026)) ([3c6a83b](https://github.com/zwrose/superheroes/commit/3c6a83b555a43539edd8e525c59da5cdde911ef0))
* **superheroes:** the showrunner board duty says a new issue files only on the owner's word ([#2097](https://github.com/zwrose/superheroes/issues/2097)) ([b3beb7c](https://github.com/zwrose/superheroes/commit/b3beb7c19d39deb13f17c16a9339b9289464f323))
* **superheroes:** the wave watch's PR list and activity read and the launcher's base-layer lookup work in a cloud session ([#2122](https://github.com/zwrose/superheroes/issues/2122)) ([720668d](https://github.com/zwrose/superheroes/commit/720668da0ea05aac0670e09ed554f068da96258f))
* **superheroes:** the worktree guard tells text from a command, and every refusal names its next step ([#2077](https://github.com/zwrose/superheroes/issues/2077)) ([6a98f3d](https://github.com/zwrose/superheroes/commit/6a98f3de6cf0aeaddb1a794b418abb0666388957))


### Chores

* **superheroes:** retire identifiers.py's content hash and the unreached cross-vendor escalation step ([#2055](https://github.com/zwrose/superheroes/issues/2055)) ([179e007](https://github.com/zwrose/superheroes/commit/179e007fdb394e4ec6f42bca03cb864227bcac7c))
* **superheroes:** retire the certification loop's leftovers ([#2074](https://github.com/zwrose/superheroes/issues/2074)) ([c24c2e3](https://github.com/zwrose/superheroes/commit/c24c2e38cb03370b51d37cf29543ccc415cad218))

## [0.45.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.44.0...superheroes-v0.45.0) (2026-10-21)


### Features

* **superheroes:** a cloud builder keeps a progress comment, so the wave watch tells a long step from a stall ([#2020](https://github.com/zwrose/superheroes/issues/2020)) ([69b4b62](https://github.com/zwrose/superheroes/commit/69b4b623e2aad793521303e0fb5f526c0fcfd4ab))
* **superheroes:** a project lists setup commands that its cloud setup text runs, in order ([#2000](https://github.com/zwrose/superheroes/issues/2000)) ([9e2efe6](https://github.com/zwrose/superheroes/commit/9e2efe652618502fbd00ca0b628c9cb1d065028b))
* **superheroes:** configure can turn on a start-of-session hook that keeps cloud dependencies current ([#2013](https://github.com/zwrose/superheroes/issues/2013)) ([1651b3d](https://github.com/zwrose/superheroes/commit/1651b3dc20fbffe1302c7dba016d1f60c7c2267a))
* **superheroes:** configure's cloud setup sitting offers the dependency hook ([#2014](https://github.com/zwrose/superheroes/issues/2014)) ([1fb284b](https://github.com/zwrose/superheroes/commit/1fb284bbd7d57fb1f2910d9aa57c0fe3fb0418a6))
* **superheroes:** the advisor can keep craft findings off the owner's merge sheet, listed and reversible ([#1972](https://github.com/zwrose/superheroes/issues/1972)) ([cdbd124](https://github.com/zwrose/superheroes/commit/cdbd1249cf63523e71b3b094ad1ba585c94521f3))
* **superheroes:** the cloud check fails without a git commit identity, and cloud stack recovery is one adoption per layer ([#2019](https://github.com/zwrose/superheroes/issues/2019)) ([07f61eb](https://github.com/zwrose/superheroes/commit/07f61ebfbc6f34d48d5894672785391acac22fad))


### Bug Fixes

* **superheroes:** a command the owner is asked to run lives in a reviewed file, never in the PR body ([#1993](https://github.com/zwrose/superheroes/issues/1993)) ([a167eb4](https://github.com/zwrose/superheroes/commit/a167eb4efcf0498e543b9cc68bc10a494825c36e))
* **superheroes:** a finding is never dismissed by a check that could not run ([#1990](https://github.com/zwrose/superheroes/issues/1990)) ([f7c710b](https://github.com/zwrose/superheroes/commit/f7c710b139e905fa38c006478d8950e6cb84da39))
* **superheroes:** a project's setup inputs join the setup stamp, so a lockfile change asks for a re-paste ([#2010](https://github.com/zwrose/superheroes/issues/2010)) ([7122038](https://github.com/zwrose/superheroes/commit/712203883a2ff48ea3449d7e56ee5ff453b958a8))
* **superheroes:** a refused or denied command is a stop in every plugin-written order ([#2015](https://github.com/zwrose/superheroes/issues/2015)) ([6a618c6](https://github.com/zwrose/superheroes/commit/6a618c6ace9fe26162b40ff9fcbd64df49cd2bda))
* **superheroes:** a subagent's turn never leaves the session marked busy, so the auto checkpoint fires ([#1999](https://github.com/zwrose/superheroes/issues/1999)) ([c376aa1](https://github.com/zwrose/superheroes/commit/c376aa1b6f0886d089313e28b42368af235d3e40))
* **superheroes:** an owner ruling cited by a finding counts on an organisation-owned repository ([#1994](https://github.com/zwrose/superheroes/issues/1994)) ([6a66e4c](https://github.com/zwrose/superheroes/commit/6a66e4c5ec345b5b568ae3827b765defb76c05a5))
* **superheroes:** containment tests and the citation check adapt inside the claude write sandbox ([#1983](https://github.com/zwrose/superheroes/issues/1983)) ([44686bc](https://github.com/zwrose/superheroes/commit/44686bc990746f3eb937e9fad65233753534dcd4))
* **superheroes:** every review seat reads the project's CLAUDE.md ([#1970](https://github.com/zwrose/superheroes/issues/1970)) ([d785e40](https://github.com/zwrose/superheroes/commit/d785e407210c6ed19905274fa1a9cc6ae866e5ca))
* **superheroes:** read CI green in the review record only when the project's CI ran ([#1985](https://github.com/zwrose/superheroes/issues/1985)) ([adcfa39](https://github.com/zwrose/superheroes/commit/adcfa39020f78b6bdcbf83e713ee0de5195f6db8))
* **superheroes:** refuse an adoption whose head is not on its base before launch ([#2006](https://github.com/zwrose/superheroes/issues/2006)) ([5b7d2a3](https://github.com/zwrose/superheroes/commit/5b7d2a338e6969687e9d93c20cf82d24f35e6e0b))
* **superheroes:** review-code records its rulings before it asks for the fixer step ([#2005](https://github.com/zwrose/superheroes/issues/2005)) ([60c802b](https://github.com/zwrose/superheroes/commit/60c802b8c7d77995ae9f8f6d4fd7d9e475377caa))
* **superheroes:** the dispatch size count ignores main merged into the branch mid-build ([#1987](https://github.com/zwrose/superheroes/issues/1987)) ([ed0bb60](https://github.com/zwrose/superheroes/commit/ed0bb60d2313724a18749d37c6a6c1210bfc8f03))
* **superheroes:** the review driver derives the post-fix diff from git and refuses a mismatched one ([#1971](https://github.com/zwrose/superheroes/issues/1971)) ([bcb7f22](https://github.com/zwrose/superheroes/commit/bcb7f2276901c26689ff7e5880d087e927655729))
* **superheroes:** the review fixer writes its own landing payload from inside its write sandbox ([#2003](https://github.com/zwrose/superheroes/issues/2003)) ([9e62fdd](https://github.com/zwrose/superheroes/commit/9e62fdd1de33698bbeebc1ebe3875d2c6552b1b3))
* **superheroes:** the review record names a composed seat the loop does not run ([#1988](https://github.com/zwrose/superheroes/issues/1988)) ([211bedf](https://github.com/zwrose/superheroes/commit/211bedfe278f7652474e9bee1a78605c848dce02))

## [0.44.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.43.0...superheroes-v0.44.0) (2026-10-18)


### Features

* **superheroes:** a project names its Python launcher for break-it tests in calibration ([#1968](https://github.com/zwrose/superheroes/issues/1968)) ([49a2ee8](https://github.com/zwrose/superheroes/commit/49a2ee825800c16bc2af1f08f7649a12d7e07ac8))
* **superheroes:** install and network fence for native implementer subagents ([#1947](https://github.com/zwrose/superheroes/issues/1947) L2) ([#1953](https://github.com/zwrose/superheroes/issues/1953)) ([f0fc50a](https://github.com/zwrose/superheroes/commit/f0fc50a0eb7bc15aa392293fb19a52bcfdec0e56))
* **superheroes:** iPhone lanes approve the plugin's own iPhone commands ([#1899](https://github.com/zwrose/superheroes/issues/1899)) ([7690b72](https://github.com/zwrose/superheroes/commit/7690b723633567a4cd41bfef79775b46e36fc8e0))
* **superheroes:** iPhone lanes can check more than one phone size ([#1902](https://github.com/zwrose/superheroes/issues/1902)) ([2f35cf3](https://github.com/zwrose/superheroes/commit/2f35cf34f4ecb39ef8f23170c3ddea3ae93104a7))
* **superheroes:** native implementer engine run wrapper ([#1947](https://github.com/zwrose/superheroes/issues/1947) L1) ([#1952](https://github.com/zwrose/superheroes/issues/1952)) ([57027b5](https://github.com/zwrose/superheroes/commit/57027b5346276a0c07828795ea8415123351a4a0))


### Bug Fixes

* **superheroes:** a cloud build can run claude write dispatches when the calibration turns on localPorts ([#1945](https://github.com/zwrose/superheroes/issues/1945)) ([61e1100](https://github.com/zwrose/superheroes/commit/61e1100c15e252c85850da595d96a7235c8516ba))
* **superheroes:** a cloud build gets an honest green local run and reads its PR body over REST ([#1942](https://github.com/zwrose/superheroes/issues/1942)) ([6df9a0a](https://github.com/zwrose/superheroes/commit/6df9a0aa33abf742bdc71458a58f62975b507599))
* **superheroes:** a cloud check after first setup uses the account's recorded environment ([#1934](https://github.com/zwrose/superheroes/issues/1934)) ([4e879a1](https://github.com/zwrose/superheroes/commit/4e879a18d90186a77a5027429bbdceaf28f34c8f))
* **superheroes:** a cloud launch refuses when the launching checkout is off its base ([#1904](https://github.com/zwrose/superheroes/issues/1904)) ([2f3de26](https://github.com/zwrose/superheroes/commit/2f3de2606dd58422deb5f8dccbafeac76182dcaa))
* **superheroes:** a leftover the owner ruled on mid-build reaches the record and leaves the PR sheet ([#1962](https://github.com/zwrose/superheroes/issues/1962)) ([7f59d1c](https://github.com/zwrose/superheroes/commit/7f59d1c491303694607b2b6c495ed6aafe3b4a8a))
* **superheroes:** a review sheet's history reads a normal multi-round review as normal ([#1943](https://github.com/zwrose/superheroes/issues/1943)) ([21b6471](https://github.com/zwrose/superheroes/commit/21b6471fdc0e6b821713966d6e64bd5f7becd2df))
* **superheroes:** a review sheet's leftovers carry the full decision spine ([#1935](https://github.com/zwrose/superheroes/issues/1935)) ([0d09f38](https://github.com/zwrose/superheroes/commit/0d09f38cd7dc8fe5600d5644277faa0463969eea))
* **superheroes:** adopt-version holds only on before-switching upgrade steps ([#1895](https://github.com/zwrose/superheroes/issues/1895)) ([49f94d3](https://github.com/zwrose/superheroes/commit/49f94d34f78cab8953f6bffc394e784b1f9864af))
* **superheroes:** cloud recovery reads a handover comment that carries the cloud's footer ([#1930](https://github.com/zwrose/superheroes/issues/1930)) ([dae7c1e](https://github.com/zwrose/superheroes/commit/dae7c1e73c0fee4f51c60eb9eee8061aa09059ec))
* **superheroes:** every cloud GitHub list read pages by number ([#1905](https://github.com/zwrose/superheroes/issues/1905)) ([04ed0e3](https://github.com/zwrose/superheroes/commit/04ed0e383ca028de5a71a9409b05b110eeb08109))
* **superheroes:** four tests stop assuming a non-root user ([#1920](https://github.com/zwrose/superheroes/issues/1920)) ([0487686](https://github.com/zwrose/superheroes/commit/0487686b39c884368ba9d7b1ef57eb00cf90c9ea))
* **superheroes:** guardian's coupling lens keeps a baseline past a flat Python layout ([#1967](https://github.com/zwrose/superheroes/issues/1967)) ([8be8f48](https://github.com/zwrose/superheroes/commit/8be8f48317f3c261dc5a16aef9523eb9bfd23f6d))
* **superheroes:** review record reads GitHub lists page by number ([#1896](https://github.com/zwrose/superheroes/issues/1896)) ([6f80b67](https://github.com/zwrose/superheroes/commit/6f80b6753a39b0fa3f8554a06f5d6b8256a5aa0b))
* **superheroes:** review records survive the cloud egress, and read names a damaged span ([#1963](https://github.com/zwrose/superheroes/issues/1963)) ([2eb5771](https://github.com/zwrose/superheroes/commit/2eb5771526e3fb4431542e2033723adfb982889f))
* **superheroes:** review-code finishes a review with nothing left to verify, and break-it findings reach the fixer ([#1928](https://github.com/zwrose/superheroes/issues/1928)) ([1f8f522](https://github.com/zwrose/superheroes/commit/1f8f522e572ada62efc485690ae72ef2248083d9))
* **superheroes:** reviewers read a changed calibration file in full, and the record names what they could not read ([#1939](https://github.com/zwrose/superheroes/issues/1939)) ([d731a9f](https://github.com/zwrose/superheroes/commit/d731a9fa6314b0f9f08c94641c5e540596210b15))
* **superheroes:** the fix audit admits a same-round fix and a revert ([#1964](https://github.com/zwrose/superheroes/issues/1964)) ([8a56b2c](https://github.com/zwrose/superheroes/commit/8a56b2ce1b3fceb390cdb77cd975a6291f9b5eca))
* **superheroes:** the guardian ledger records the sweep's decisions, and the lenses collect on very large repos ([#1926](https://github.com/zwrose/superheroes/issues/1926)) ([cf0978d](https://github.com/zwrose/superheroes/commit/cf0978d08d8fa066584c0923d822145885cdbf4d))
* **superheroes:** the session resumes on its own after the mod's compaction or a manual /compact ([#1894](https://github.com/zwrose/superheroes/issues/1894)) ([b5fcdc6](https://github.com/zwrose/superheroes/commit/b5fcdc6c241db86d765869c264c904a093fd21b4))
* **superheroes:** the watch and cloud recovery read a cloud builder's handback and stop ([#1940](https://github.com/zwrose/superheroes/issues/1940)) ([3412f63](https://github.com/zwrose/superheroes/commit/3412f638b73bcccd04c80d51f277aeea2c139e57))
* **superheroes:** title a published review sheet by its project and what it reviews ([#1932](https://github.com/zwrose/superheroes/issues/1932)) ([d13d180](https://github.com/zwrose/superheroes/commit/d13d180d737c77855b4dde7a6db25d5159fbd8a6))
* **superheroes:** UTF-8 clipboard copies, driver-made round folders, order-lint timeout warning ([#1925](https://github.com/zwrose/superheroes/issues/1925)) ([338ac63](https://github.com/zwrose/superheroes/commit/338ac63ba24cd45f87540861becf07c282082075))


### Chores

* **superheroes:** remove the dead handback gate and the review redesign's orphaned code ([#1923](https://github.com/zwrose/superheroes/issues/1923)) ([df27a8f](https://github.com/zwrose/superheroes/commit/df27a8f483176c6bdce0857ba156c80221a78020))

## [0.43.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.42.0...superheroes-v0.43.0) (2026-10-17)


### Features

* **superheroes:** a damaged review session repairs and carries on, and the loop's tooling folds (review C7, layer 3b) ([#1879](https://github.com/zwrose/superheroes/issues/1879)) ([458cc40](https://github.com/zwrose/superheroes/commit/458cc409ac56bcf2b23a04bd8dfe0a33d805deb9))
* **superheroes:** a fix changes only what its finding needs, and each round says what it looked at ([#1877](https://github.com/zwrose/superheroes/issues/1877)) ([5ceb301](https://github.com/zwrose/superheroes/commit/5ceb301ea23d30f370a61b4ffc054c5392c74e4d))
* **superheroes:** a long review record posts whole, and the writer re-checks what it records (review C7, layer 3a) ([#1878](https://github.com/zwrose/superheroes/issues/1878)) ([b01150e](https://github.com/zwrose/superheroes/commit/b01150ec1d4bfaf617ef3c53fbf6657d49e39cc0))
* **superheroes:** a merge verdict survives a head move that isn't material ([#1864](https://github.com/zwrose/superheroes/issues/1864)) ([87d2639](https://github.com/zwrose/superheroes/commit/87d26397646603d17c1e32b29e56c1efdc03fc36))
* **superheroes:** a mod steers every compaction with the session's directive and notes ([#1814](https://github.com/zwrose/superheroes/issues/1814) L1b) ([#1821](https://github.com/zwrose/superheroes/issues/1821)) ([59dc3a4](https://github.com/zwrose/superheroes/commit/59dc3a45f24d30efbccb573ef3829d19b3361f64))
* **superheroes:** a ruling given while a fix is pending reaches the next fix ([#1876](https://github.com/zwrose/superheroes/issues/1876)) ([78ecf4c](https://github.com/zwrose/superheroes/commit/78ecf4ca633383e7d96b1d304bc4bb3e5ba2f0d7))
* **superheroes:** an owner ruling keeps binding a finding after a later round rewords it ([#1874](https://github.com/zwrose/superheroes/issues/1874)) ([8e84b3e](https://github.com/zwrose/superheroes/commit/8e84b3e7a03d67c29f99f2a2430803db164c1aed))
* **superheroes:** automatic checkpoint at 500K with a heads-up band and settings ([#1814](https://github.com/zwrose/superheroes/issues/1814) L2) ([#1832](https://github.com/zwrose/superheroes/issues/1832)) ([43f2c71](https://github.com/zwrose/superheroes/commit/43f2c715d870cc93e8af4c46bf1bfeefed500f53))
* **superheroes:** break_it runs a break-it test in a throwaway copy and checks it was kept ([#1813](https://github.com/zwrose/superheroes/issues/1813)) ([bc2417b](https://github.com/zwrose/superheroes/commit/bc2417b7b07049d5fa23e0cb34dea95f0128730f))
* **superheroes:** calibration changes only on the owner's yes, and seat tallies count from the adoption day ([#1859](https://github.com/zwrose/superheroes/issues/1859)) ([412b136](https://github.com/zwrose/superheroes/commit/412b136470a7c944637b2b78efa2551fb0cb948c))
* **superheroes:** catch a malformed follow-ups marker at handback ([#1737](https://github.com/zwrose/superheroes/issues/1737)) ([8d29556](https://github.com/zwrose/superheroes/commit/8d2955629017ae0e2ffc080da6f1a607aa514614))
* **superheroes:** checkpoint notes upkeep — presence on /clear, unmark after a failed compaction, reaping ([#1814](https://github.com/zwrose/superheroes/issues/1814) L4) ([#1839](https://github.com/zwrose/superheroes/issues/1839)) ([7afe77c](https://github.com/zwrose/superheroes/commit/7afe77c903270362c1c59ab9359afd42d601dc13))
* **superheroes:** clean up a finished cloud lane ([#1863](https://github.com/zwrose/superheroes/issues/1863)) ([bd3cabc](https://github.com/zwrose/superheroes/commit/bd3cabc3712a21a75a5da0e5ce3894da12dbad96))
* **superheroes:** cloud builders start headless; cloud setup and builder doctrine (C8b) ([#1875](https://github.com/zwrose/superheroes/issues/1875)) ([e8f2fbf](https://github.com/zwrose/superheroes/commit/e8f2fbffbd28459ce5957e9e3f99d7929610e7e9))
* **superheroes:** cloud C8c, acting on the builders account through the relay, plus the vet 497 and 500 folds ([#1880](https://github.com/zwrose/superheroes/issues/1880)) ([06269f3](https://github.com/zwrose/superheroes/commit/06269f3d0dfc22670ac34a62745f2cae0e2830f8))
* **superheroes:** compaction directives for every session, steered in plain text ([#1814](https://github.com/zwrose/superheroes/issues/1814) L1a) ([#1818](https://github.com/zwrose/superheroes/issues/1818)) ([f72f971](https://github.com/zwrose/superheroes/commit/f72f971e2a146f949870dbc7b641593b03d60e32))
* **superheroes:** configure's Risk and trust item, its one reader and the setup sitting ([#1781](https://github.com/zwrose/superheroes/issues/1781)) ([9713f40](https://github.com/zwrose/superheroes/commit/9713f40df1a8832ee23124efef5685f24541049a))
* **superheroes:** every review finding states its consequence and ends with an outcome ([#1872](https://github.com/zwrose/superheroes/issues/1872)) ([00c1f0a](https://github.com/zwrose/superheroes/commit/00c1f0aed84894f88e0f61a6756cd8a65c15c335))
* **superheroes:** launch starts a builder in a cloud session ([#1762](https://github.com/zwrose/superheroes/issues/1762)) ([8c6a011](https://github.com/zwrose/superheroes/commit/8c6a011463dfab23557b7a0514968d2162b3ba83))
* **superheroes:** non-panel review results count only from the vendor their order named, outside every maker family ([#1865](https://github.com/zwrose/superheroes/issues/1865)) ([3c0eba3](https://github.com/zwrose/superheroes/commit/3c0eba3cb91c3e0aa93b98832706c7ec1222fc71))
* **superheroes:** non-panel seats, synthesis included, sit only on a cell proved live for their phase ([#1867](https://github.com/zwrose/superheroes/issues/1867)) ([6127664](https://github.com/zwrose/superheroes/commit/61276643a5217177a7057013c8d8e3167ae85ab9))
* **superheroes:** record and watch a cloud lane on the launch ledger ([#1758](https://github.com/zwrose/superheroes/issues/1758)) ([d33598d](https://github.com/zwrose/superheroes/commit/d33598dc9407e7a8553a2df17666544c13fd9b7e))
* **superheroes:** relaunch a cloud lane refused for a version mismatch, and the resume table's cloud rows ([#1841](https://github.com/zwrose/superheroes/issues/1841)) ([8a45b98](https://github.com/zwrose/superheroes/commit/8a45b98ab4b30be8f79870ebfa052a9bb41096c4))
* **superheroes:** repair a never-started lane under the ledger lock, and read the ledger before naming a remedy ([#1830](https://github.com/zwrose/superheroes/issues/1830)) ([cb67dfb](https://github.com/zwrose/superheroes/commit/cb67dfbc4ec3b5c239ddd4be86bc6752ba816190))
* **superheroes:** retire the certificate gate and the exact-head evidence chain ([#1761](https://github.com/zwrose/superheroes/issues/1761)) ([ad5c217](https://github.com/zwrose/superheroes/commit/ad5c21758ac43054ed70f4c54df22532b498e07b))
* **superheroes:** retire the planted-bug review control ([#1765](https://github.com/zwrose/superheroes/issues/1765)) ([e423b57](https://github.com/zwrose/superheroes/commit/e423b5705aef66f819ea17babd14545f651b450c))
* **superheroes:** route each build to the cloud or the owner's machine ([#1783](https://github.com/zwrose/superheroes/issues/1783)) ([736a7d6](https://github.com/zwrose/superheroes/commit/736a7d6359fca31ef6a837ee99cf39d4ecf7b012))
* **superheroes:** stack layers build in the cloud ([#1845](https://github.com/zwrose/superheroes/issues/1845)) ([a14e2a3](https://github.com/zwrose/superheroes/commit/a14e2a3dcaf8f3cb85cdbbfc06c0e708809546c6))
* **superheroes:** tell the owner of a lapsed-pass park and send it back for review once renewed ([#1811](https://github.com/zwrose/superheroes/issues/1811)) ([29e3bca](https://github.com/zwrose/superheroes/commit/29e3bca5bb366f2a3a292e89038e61eac9c89b9d))
* **superheroes:** the advisor answers a cloud builder's note through a relay ([#1807](https://github.com/zwrose/superheroes/issues/1807)) ([e5d4ed5](https://github.com/zwrose/superheroes/commit/e5d4ed5a1f029c30b88b099f311d39e2e907e2ae))
* **superheroes:** the advisor recovers a stopped cloud builder from its pushed work ([#1837](https://github.com/zwrose/superheroes/issues/1837)) ([0ab8f97](https://github.com/zwrose/superheroes/commit/0ab8f973424d931c2cc878341346d003d8306ddd))
* **superheroes:** the advisor's vet reads the review record ([#1760](https://github.com/zwrose/superheroes/issues/1760)) ([07f2042](https://github.com/zwrose/superheroes/commit/07f2042dbe79285c5462581bdb5e398423560e75))
* **superheroes:** the auto-checkpoint works in the desktop app ([#1846](https://github.com/zwrose/superheroes/issues/1846)) ([8706b5d](https://github.com/zwrose/superheroes/commit/8706b5d4792b0ea1282256b8f38260b089d43534))
* **superheroes:** the cloud builder's machine side (intake, history, GitHub probe, pass scrub, calibration guard) ([#1779](https://github.com/zwrose/superheroes/issues/1779)) ([c4fa00d](https://github.com/zwrose/superheroes/commit/c4fa00d2a91fa6f2360c16f53f02232e0d89bda2))
* **superheroes:** the cloud setup sitting's library and its check session ([#1773](https://github.com/zwrose/superheroes/issues/1773)) ([5adaecf](https://github.com/zwrose/superheroes/commit/5adaecf4b5c6605253ce42f78fdcdf3be726dff4))
* **superheroes:** the cloud setup sitting's skill text and the environment-pick reader ([#1780](https://github.com/zwrose/superheroes/issues/1780)) ([3d51b78](https://github.com/zwrose/superheroes/commit/3d51b782a4e2f1bfda9162d24a252f1c13c588c0))
* **superheroes:** the cloud-builds setting and the setup record ([#1753](https://github.com/zwrose/superheroes/issues/1753)) ([ad18a08](https://github.com/zwrose/superheroes/commit/ad18a0868449888dea9bdb3eac9705a0fb8b8711))
* **superheroes:** the full review lane writes the review record from its session ([#1756](https://github.com/zwrose/superheroes/issues/1756)) ([ab05967](https://github.com/zwrose/superheroes/commit/ab059678eea2f8a22ae78f57373938bddc08c4b4))
* **superheroes:** the index — what blocks work, and every PR under Needs you, Being fixed or Ready (review C9, layer 3) ([#1843](https://github.com/zwrose/superheroes/issues/1843)) ([aefc716](https://github.com/zwrose/superheroes/commit/aefc71648b845bd4038956fa4b3fb6d9f0851985))
* **superheroes:** the lane floor follows Risk and trust (review C5 L1) ([#1802](https://github.com/zwrose/superheroes/issues/1802)) ([bfedd2e](https://github.com/zwrose/superheroes/commit/bfedd2e2d89280a1332d4deee3b6c234acb48475))
* **superheroes:** the launch report and the "Still on your machine" line ([#1788](https://github.com/zwrose/superheroes/issues/1788)) ([cc86878](https://github.com/zwrose/superheroes/commit/cc868787a523fb023479de2369603b21b142c16d))
* **superheroes:** the learning-from-escapes doctrine (review C10, layer 2) ([#1870](https://github.com/zwrose/superheroes/issues/1870)) ([6ed2d9a](https://github.com/zwrose/superheroes/commit/6ed2d9a492309a1967dce3c61c74513e1d6cae83))
* **superheroes:** the owner's decisions come in three batches, and the merge word is a saved Merge verdict plus done ([#1803](https://github.com/zwrose/superheroes/issues/1803)) ([ccac503](https://github.com/zwrose/superheroes/commit/ccac50335f2f987754df0301662a7ecc95cd4d5e))
* **superheroes:** the PR sheet kinds and the PR sheet builder ([#1805](https://github.com/zwrose/superheroes/issues/1805)) ([e4d7962](https://github.com/zwrose/superheroes/commit/e4d796278d9ef34b3528c5544d3f3e9dd479c890))
* **superheroes:** the PR sheet's walk and its pictures ([#1835](https://github.com/zwrose/superheroes/issues/1835)) ([9a83d36](https://github.com/zwrose/superheroes/commit/9a83d36f298f1754d4cccf119537115eedda1f32))
* **superheroes:** the review doctrine requires the review record ([#1772](https://github.com/zwrose/superheroes/issues/1772)) ([6b3b302](https://github.com/zwrose/superheroes/commit/6b3b30284bb855ee311133a1d445816e2011af0d))
* **superheroes:** the review loop runs break-it tests before compile and keeps them ([#1819](https://github.com/zwrose/superheroes/issues/1819)) ([c57525c](https://github.com/zwrose/superheroes/commit/c57525ccdf9fc13a7fe53818e36e3277ba58e3f0))
* **superheroes:** the review page draws the PR sheet and its merge verdict ([#1825](https://github.com/zwrose/superheroes/issues/1825)) ([1b599a7](https://github.com/zwrose/superheroes/commit/1b599a76d1461903b41a8b683244b4e48f479e58))
* **superheroes:** the review panel follows the lane call; every seat order carries its brief, the threat model and the rulings ([#1840](https://github.com/zwrose/superheroes/issues/1840)) ([262f453](https://github.com/zwrose/superheroes/commit/262f4534fa853c44e7a32efa2452f9d35faee658))
* **superheroes:** the review record writer, its findings contract, and the light, micro and review-only exits ([#1730](https://github.com/zwrose/superheroes/issues/1730)) ([ccfbb71](https://github.com/zwrose/superheroes/commit/ccfbb71e0119076c065719f261a185eeaee3c11a))
* **superheroes:** the setup text and the reviewer-pass command ([#1755](https://github.com/zwrose/superheroes/issues/1755)) ([c68a63a](https://github.com/zwrose/superheroes/commit/c68a63a2536d285f3288e35d4f2b64744051bcee))
* **superheroes:** the successor launch names the branch it adopts, and the cloud builder continues it ([#1836](https://github.com/zwrose/superheroes/issues/1836)) ([e73e3d0](https://github.com/zwrose/superheroes/commit/e73e3d0f0f048ee8efbaa5f431fb97df43d0592c))
* **superheroes:** the test role replaces the test reviewer (review C6, layer 1) ([#1809](https://github.com/zwrose/superheroes/issues/1809)) ([c5e88d9](https://github.com/zwrose/superheroes/commit/c5e88d909677db66491025a23f4eda9a1fccc262))
* **superheroes:** the wave watch wakes the advisor on a cloud builder's note ([#1789](https://github.com/zwrose/superheroes/issues/1789)) ([2e46c22](https://github.com/zwrose/superheroes/commit/2e46c22c1d7d48f5c877dc7d677dfae48e3c1093))
* **superheroes:** the workhorse charter's cloud-path doctrine ([#1782](https://github.com/zwrose/superheroes/issues/1782)) ([eb2571a](https://github.com/zwrose/superheroes/commit/eb2571a66e867b0d019ed70e28a324d9d05f34a6))


### Bug Fixes

* **superheroes:** a Canon write helper refuses go-words and dispositions, and chat rulings get a standard collector record ([#1823](https://github.com/zwrose/superheroes/issues/1823)) ([6d13033](https://github.com/zwrose/superheroes/commit/6d130330d6b28b7c92da95d05e8935f2f74c5eb8))
* **superheroes:** close the iPhone check's seven field gaps from the first real run ([#1739](https://github.com/zwrose/superheroes/issues/1739)) ([ef8e6d3](https://github.com/zwrose/superheroes/commit/ef8e6d3c049222c26513df581d34f13770b31638))
* **superheroes:** cloud C8a — folded lower-layer cleanup fixes ([#1873](https://github.com/zwrose/superheroes/issues/1873)) ([ea6cf71](https://github.com/zwrose/superheroes/commit/ea6cf71d1e11014132b41a9d7db6b15edb6c593a))
* **superheroes:** drive restarts the phone's typing helper instead of silently dropping keystrokes ([#1738](https://github.com/zwrose/superheroes/issues/1738)) ([4e505f3](https://github.com/zwrose/superheroes/commit/4e505f3a4865278a8920e93f7ff1fd047f9723a9))
* **superheroes:** every reviewer independent of every maker, and the single reviewer's reading ([#1826](https://github.com/zwrose/superheroes/issues/1826)) ([d087d8f](https://github.com/zwrose/superheroes/commit/d087d8ff3e40d259f29b6c0e22cd6536f0f10217))
* **superheroes:** iPhone screenshot labels come from the phone, never from typed text ([#1733](https://github.com/zwrose/superheroes/issues/1733)) ([b19bbf0](https://github.com/zwrose/superheroes/commit/b19bbf0eaaf106957f588a517d47e6e2b3c2c54e))
* **superheroes:** make the launcher SIGTERM process-group tests deterministic ([#1886](https://github.com/zwrose/superheroes/issues/1886)) ([4970986](https://github.com/zwrose/superheroes/commit/4970986a60ddfa0d60cc64354e0fdb143217b702))
* **superheroes:** remove the plugin's dependence on Claude Design ([#1731](https://github.com/zwrose/superheroes/issues/1731)) ([36e5d39](https://github.com/zwrose/superheroes/commit/36e5d398aa7cedc35f0d6a16b6c2b5f741289ca7))
* **superheroes:** review records survive damage in transit and never block the next one ([#1889](https://github.com/zwrose/superheroes/issues/1889)) ([998fe0d](https://github.com/zwrose/superheroes/commit/998fe0deb424a4c72109acfc2013e5737da9569c))
* **superheroes:** the advisor's slot write refuses instead of deleting builder content in its span ([#1810](https://github.com/zwrose/superheroes/issues/1810)) ([31563c6](https://github.com/zwrose/superheroes/commit/31563c6baae2e0af737395db45d7f960ca45dbeb))
* **superheroes:** the showrunner charter loads in one Read again (C11) ([#1882](https://github.com/zwrose/superheroes/issues/1882)) ([0935e31](https://github.com/zwrose/superheroes/commit/0935e316d0c4381a7760c1896e246fc7b7026722))
* **superheroes:** the walk's open Minors — screenshot guard and retry, stop order and ids, schema-offered answers (review C9, layer 4) ([#1850](https://github.com/zwrose/superheroes/issues/1850)) ([72a6a03](https://github.com/zwrose/superheroes/commit/72a6a038c27a38c3e8acf3e29cb77cf89ade0e0e))
* **superheroes:** wait on the engine-started event in the rotation e2e test ([#1793](https://github.com/zwrose/superheroes/issues/1793)) ([50b993e](https://github.com/zwrose/superheroes/commit/50b993e0459f7c21690932bc1cea4df4c1a58e1f))


### Chores

* **superheroes:** retire session moves and restart in-flight reviews at upgrade ([#1767](https://github.com/zwrose/superheroes/issues/1767)) ([2214f99](https://github.com/zwrose/superheroes/commit/2214f999df55736c427be0893d80396369efe5ea))
* **superheroes:** retire the certificate parts' records and write the release notes ([#1774](https://github.com/zwrose/superheroes/issues/1774)) ([e26b430](https://github.com/zwrose/superheroes/commit/e26b430f89141a7e61802bbc820c78bd385e6381))

## [0.42.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.41.0...superheroes-v0.42.0) (2026-10-09)


### Features

* **superheroes:** Canon's contract says what stays out and how an entry stays honest ([#1686](https://github.com/zwrose/superheroes/issues/1686)) ([1c067fc](https://github.com/zwrose/superheroes/commit/1c067fcea3600c4b9e08e84640841f389946fbe9))
* **superheroes:** guidance for a project's development-only iPhone reporting script ([#1696](https://github.com/zwrose/superheroes/issues/1696)) ([725cc01](https://github.com/zwrose/superheroes/commit/725cc01497b653541af1a2b97d95e262a8f44388))
* **superheroes:** the advisor launches iPhone lanes, vets their iPhone evidence, and reaps their phones ([#1689](https://github.com/zwrose/superheroes/issues/1689)) ([2d75686](https://github.com/zwrose/superheroes/commit/2d756869847e97506fbbb664bd96d8520ae7e70a))
* **superheroes:** the launcher gives an iPhone-check lane its own simulated phone and keeps Device Hub up ([#1688](https://github.com/zwrose/superheroes/issues/1688)) ([8c7fbcf](https://github.com/zwrose/superheroes/commit/8c7fbcffafe4a302fc7cf3738ad08b9a9ddf4f67))
* **superheroes:** the pilot checks the change on the lane's iPhone and posts labelled evidence ([#1694](https://github.com/zwrose/superheroes/issues/1694)) ([627b8ec](https://github.com/zwrose/superheroes/commit/627b8ec75ed5153099f3400a8cea9004c4b857de))


### Bug Fixes

* **superheroes:** one home for the external-identifier literal-pin exception ([#1699](https://github.com/zwrose/superheroes/issues/1699)) ([431e6f4](https://github.com/zwrose/superheroes/commit/431e6f48d0fe3d7148be2ea352a3dd058ce73871))
* **superheroes:** review-code refuses over-long owner guidance instead of cutting it off ([#1695](https://github.com/zwrose/superheroes/issues/1695)) ([6fce11a](https://github.com/zwrose/superheroes/commit/6fce11a6f5b66d56c019677dfcf5a2691508ec86))

## [0.41.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.40.0...superheroes-v0.41.0) (2026-10-08)


### ⚠ BREAKING CHANGES

* **superheroes:** retire audit-debt, and the escalation rubric defers to the owner-vs-craft line (C9) ([#1666](https://github.com/zwrose/superheroes/issues/1666))
* **superheroes:** retire review-spec — every spec gets the three spec checks (C5 layer 2) ([#1662](https://github.com/zwrose/superheroes/issues/1662))

### Features

* **superheroes:** a review card's pictures open large, zoom on a phone, and say so when missing ([#1656](https://github.com/zwrose/superheroes/issues/1656)) ([1629abe](https://github.com/zwrose/superheroes/commit/1629abe0c67f89ff262777afcfed628f93839973))
* **superheroes:** Canon, the record of the owner's decisions — contract, lookup, anchor amendment, pointers, this repo's seed ([#1643](https://github.com/zwrose/superheroes/issues/1643)) ([b99bea7](https://github.com/zwrose/superheroes/commit/b99bea787f6ce009ae38d9aab28fa5063f706092))
* **superheroes:** configure item 13 points to Canon, and the migration that moves it there ([#1653](https://github.com/zwrose/superheroes/issues/1653)) ([37d7352](https://github.com/zwrose/superheroes/commit/37d735284aebda924b81f78c25a501e45807815f))
* **superheroes:** configure item 14 (who it's for) and the spec-reviewer seat ([#1647](https://github.com/zwrose/superheroes/issues/1647)) ([ad0ee22](https://github.com/zwrose/superheroes/commit/ad0ee22e5d368dc0b329eb87f051d1b79bb8a0f9))
* **superheroes:** discovery draws before it writes — journeys, choices, then the build board (C4 layer 2) ([#1669](https://github.com/zwrose/superheroes/issues/1669)) ([8c07ce8](https://github.com/zwrose/superheroes/commit/8c07ce86024426b184188bdf0d8dc4f7fba02f66))
* **superheroes:** discovery grounds itself and asks only owner calls (C4 layer 1) ([#1667](https://github.com/zwrose/superheroes/issues/1667)) ([c41b7e6](https://github.com/zwrose/superheroes/commit/c41b7e64b528d33ed77339dd504cc369c43f9249))
* **superheroes:** discovery writes the spec from the approved board, every statement tagged with its source (C4 layer 3) ([#1671](https://github.com/zwrose/superheroes/issues/1671)) ([a101bfa](https://github.com/zwrose/superheroes/commit/a101bfaeb1b14fb8d8cecd94ac7c3483c1bb35dc))
* **superheroes:** discovery's sheets, ready for vet, and the final sheet (C4 layer 4) ([#1675](https://github.com/zwrose/superheroes/issues/1675)) ([423c0ae](https://github.com/zwrose/superheroes/commit/423c0ae930469235ff18a1953e5f109f3cb61132))
* **superheroes:** retire audit-debt, and the escalation rubric defers to the owner-vs-craft line (C9) ([#1666](https://github.com/zwrose/superheroes/issues/1666)) ([945ed23](https://github.com/zwrose/superheroes/commit/945ed2303082d61d5a688834144f24a5c5726907))
* **superheroes:** retire review-spec — every spec gets the three spec checks (C5 layer 2) ([#1662](https://github.com/zwrose/superheroes/issues/1662)) ([9b910e0](https://github.com/zwrose/superheroes/commit/9b910e05d293d39502a4b633a7a78fee9da17a52))
* **superheroes:** review sheet answers match the card, the bar scrolls away, and the sender writes the context ([#1676](https://github.com/zwrose/superheroes/issues/1676)) ([4330d19](https://github.com/zwrose/superheroes/commit/4330d19aff638b6c46089038ff21968b331d74b5))
* **superheroes:** review sheets count your answers, fold what's done, say why only these, and fall back to chat prose ([#1649](https://github.com/zwrose/superheroes/issues/1649)) ([f11b613](https://github.com/zwrose/superheroes/commit/f11b613ca5922b357ac4ae9065009613b481a026))
* **superheroes:** the advisor's spec vet hands findings back, and one merge word covers spec and breakdown ([#1668](https://github.com/zwrose/superheroes/issues/1668)) ([19fb9ef](https://github.com/zwrose/superheroes/commit/19fb9ef40451ef90e4d9d9e170733f03b96f5eff))
* **superheroes:** the Comic panel theme stylesheet and its specimen page ([#1639](https://github.com/zwrose/superheroes/issues/1639)) ([ad3a45d](https://github.com/zwrose/superheroes/commit/ad3a45d7296a76ee46e4d2484f80dd18ee99bc2e))
* **superheroes:** the final review sheet, where a verdict counts only once it is sent ([#1655](https://github.com/zwrose/superheroes/issues/1655)) ([8e1cd49](https://github.com/zwrose/superheroes/commit/8e1cd499f259bba4a68fb455a26c106bf0835775))
* **superheroes:** the owner-vs-craft line in one rubric home, every older statement repointed ([#1660](https://github.com/zwrose/superheroes/issues/1660)) ([7a2ef8f](https://github.com/zwrose/superheroes/commit/7a2ef8f7c4438606c8f3c18ab0a0e935067f3b36))
* **superheroes:** the owner's live-check changes to review sheets — no Done for now, no Send verdict, clear fold cues, Previous/Next below the card, trackpad pinch ([#1659](https://github.com/zwrose/superheroes/issues/1659)) ([3d1a628](https://github.com/zwrose/superheroes/commit/3d1a628aa46e2978400b4e7f73d11468109b92f6))
* **superheroes:** the review sheet's cards take answers and save them to the sheet's own store ([#1648](https://github.com/zwrose/superheroes/issues/1648)) ([712e9a8](https://github.com/zwrose/superheroes/commit/712e9a80563ff4e8cc1ef862af35cf30ab7b51a8))
* **superheroes:** the review template shell and the sheet data schema ([#1641](https://github.com/zwrose/superheroes/issues/1641)) ([0634345](https://github.com/zwrose/superheroes/commit/06343453b786dac852de25ff0abed69766b08313))
* **superheroes:** the sheet's final-sheet rules, and a chat-prose fallback that refuses what the page refuses ([#1652](https://github.com/zwrose/superheroes/issues/1652)) ([23e99b0](https://github.com/zwrose/superheroes/commit/23e99b029e416d264df84ef3605f08de6c776fd6))
* **superheroes:** the three spec checks — gap review, source check, grounding (C5 layer 1) ([#1661](https://github.com/zwrose/superheroes/issues/1661)) ([814ae23](https://github.com/zwrose/superheroes/commit/814ae2384369ae46cb0f70749b38f31ba051bec8))


### Bug Fixes

* **superheroes:** guardian dead-code ids are repo-relative, so a sweep from a new checkout no longer resurfaces the baseline ([#1640](https://github.com/zwrose/superheroes/issues/1640)) ([cd32a9b](https://github.com/zwrose/superheroes/commit/cd32a9b91d55d8f57dee7c53c041c3d0249f0b9f))

## [0.40.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.39.0...superheroes-v0.40.0) (2026-10-03)


### Features

* **superheroes:** a per-project size-exclusion calibration key ([#1589](https://github.com/zwrose/superheroes/issues/1589)) ([#1595](https://github.com/zwrose/superheroes/issues/1595)) ([2b88444](https://github.com/zwrose/superheroes/commit/2b884443ef152852692e1003c91c1a983ec0b8f6))
* **superheroes:** a stack-layer PR closes its own layer sub-issue ([#1592](https://github.com/zwrose/superheroes/issues/1592)) ([afea1a7](https://github.com/zwrose/superheroes/commit/afea1a728b28b17e4cb9bd48b781c12b1f5d9c4e))
* **superheroes:** dispatch-write reports the size tripwire at every implementer fold ([#1585](https://github.com/zwrose/superheroes/issues/1585)) ([#1593](https://github.com/zwrose/superheroes/issues/1593)) ([107d7fa](https://github.com/zwrose/superheroes/commit/107d7fa725553e1fe108f119fc85b20d3448dadf))
* **superheroes:** size_count counts the working tree read-only ([#1584](https://github.com/zwrose/superheroes/issues/1584)) ([#1588](https://github.com/zwrose/superheroes/issues/1588)) ([1b5841b](https://github.com/zwrose/superheroes/commit/1b5841bbfe73002c3637713604ab3060e0b3bd80))
* **superheroes:** the claude write sandbox auto-approves common toolchains and allows localhost and /tmp by default ([#1607](https://github.com/zwrose/superheroes/issues/1607)) ([96f5fbc](https://github.com/zwrose/superheroes/commit/96f5fbc05df56168b15c5cc151fb42c8f6845e6d))
* **superheroes:** the size count leaves out lockfiles and each project's listed paths ([#1590](https://github.com/zwrose/superheroes/issues/1590)) ([#1596](https://github.com/zwrose/superheroes/issues/1596)) ([63d6d5a](https://github.com/zwrose/superheroes/commit/63d6d5a71b823e92c2577917a182eb522b99e67e))

## [0.39.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.38.0...superheroes-v0.39.0) (2026-10-02)


### Features

* **superheroes:** four sandbox access options as calibration, set and viewed through configure ([#1562](https://github.com/zwrose/superheroes/issues/1562) layer 1) ([#1566](https://github.com/zwrose/superheroes/issues/1566)) ([06424f8](https://github.com/zwrose/superheroes/commit/06424f80e2a7bf27c4e099ae96eae1fd1900a680))
* **superheroes:** review panels consider every installed cross-vendor engine ([#1577](https://github.com/zwrose/superheroes/issues/1577)) ([140117f](https://github.com/zwrose/superheroes/commit/140117f1b11ea5691fc192081036c3f98e06495a))
* **superheroes:** the sandbox access options reach the claude write sandbox, offline by default ([#1562](https://github.com/zwrose/superheroes/issues/1562) layer 2) ([#1567](https://github.com/zwrose/superheroes/issues/1567)) ([5d3efe9](https://github.com/zwrose/superheroes/commit/5d3efe9348358791ccaf3f32b5549db370df9af2))


### Bug Fixes

* **superheroes:** a wrong-typed verifyCommand refuses at parse instead of silently disabling the verify gate ([#1572](https://github.com/zwrose/superheroes/issues/1572)) ([9738771](https://github.com/zwrose/superheroes/commit/9738771b0c949bb02be2f9f0ea65993703ec7ed8))
* **superheroes:** sandboxed Claude implementers can run their own Python tests ([#1573](https://github.com/zwrose/superheroes/issues/1573), part of [#1569](https://github.com/zwrose/superheroes/issues/1569)) ([#1579](https://github.com/zwrose/superheroes/issues/1579)) ([e86aa89](https://github.com/zwrose/superheroes/commit/e86aa89eb503af31fb5cb823ac4c84bd65b92fd5))
* **superheroes:** the sandboxed Claude channel cleans its .claude/.cc-writes residue at run close ([#1574](https://github.com/zwrose/superheroes/issues/1574), part of [#1569](https://github.com/zwrose/superheroes/issues/1569)) ([#1580](https://github.com/zwrose/superheroes/issues/1580)) ([0df3b40](https://github.com/zwrose/superheroes/commit/0df3b40757e194f210164167ffbfc48c82e7ea44))

## [0.38.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.37.0...superheroes-v0.38.0) (2026-10-01)


### Features

* **superheroes:** a sandboxed-shell Claude write channel and the sonnet-5.5 registry id ([#1554](https://github.com/zwrose/superheroes/issues/1554) layer 1) ([#1557](https://github.com/zwrose/superheroes/issues/1557)) ([c6ab58b](https://github.com/zwrose/superheroes/commit/c6ab58ba228c3033317868ae0573bac3f7b1a8eb))
* **superheroes:** add the gate-receipt/1 schema reference ([#1551](https://github.com/zwrose/superheroes/issues/1551)) ([b95a56b](https://github.com/zwrose/superheroes/commit/b95a56b40a1b3c46e7dfc52f77766b671b297ef6))
* **superheroes:** the implementer is one calibration setting, and the seat map excludes both makers ([#1554](https://github.com/zwrose/superheroes/issues/1554) layer 2) ([#1558](https://github.com/zwrose/superheroes/issues/1558)) ([e746195](https://github.com/zwrose/superheroes/commit/e7461957e8b5293919e551fe709fa07883812497))


### Bug Fixes

* **superheroes:** wave_watch refuses a missing launch ledger instead of reporting clean ([#1552](https://github.com/zwrose/superheroes/issues/1552)) ([77515eb](https://github.com/zwrose/superheroes/commit/77515eb40815de7fc837792170f5f62d51736288))

## [0.37.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.36.0...superheroes-v0.37.0) (2026-09-30)


### Features

* **superheroes:** GPT-6.1 Sol becomes the codex default; GPT-6 Sol stays as a pin ([#1542](https://github.com/zwrose/superheroes/issues/1542)) ([95cb23f](https://github.com/zwrose/superheroes/commit/95cb23fefedbeab0d3c42e2646be5ac08256390b))
* **superheroes:** record host load and command time on every engine attempt ([#1538](https://github.com/zwrose/superheroes/issues/1538)) ([94d9f84](https://github.com/zwrose/superheroes/commit/94d9f8474ac14707ce63f174ca4a35a78666ebd3))


### Bug Fixes

* **superheroes:** admit a result file rewritten before the deadline, and name dirtied paths on a dirty-tree forfeit ([#1537](https://github.com/zwrose/superheroes/issues/1537)) ([401ac1a](https://github.com/zwrose/superheroes/commit/401ac1a3a73b17cf9aee1d1b0ac42068b617db66))
* **superheroes:** count common test-support directories as test code in the size counter ([#1545](https://github.com/zwrose/superheroes/issues/1545)) ([9819e44](https://github.com/zwrose/superheroes/commit/9819e44e6c778f1efa93c8fe7679ee700f72d9a7))
* **superheroes:** the control probe credits a Critical on the planted code, not only a finding that names the function ([#1549](https://github.com/zwrose/superheroes/issues/1549)) ([7460da7](https://github.com/zwrose/superheroes/commit/7460da75ee5e521807d30ca8811b95c480cb80de))

## [0.36.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.35.1...superheroes-v0.36.0) (2026-09-29)


### Features

* **superheroes:** adopt a newly installed plugin version in the live session ([#1515](https://github.com/zwrose/superheroes/issues/1515)) ([ac9dfca](https://github.com/zwrose/superheroes/commit/ac9dfcaf174fc5fcf7c07e1f5294f9e7288b332e))


### Bug Fixes

* **superheroes:** a binary file in a reviewed diff becomes a placeholder in the sanitized view, never a refusal ([#1525](https://github.com/zwrose/superheroes/issues/1525)) ([38b00e4](https://github.com/zwrose/superheroes/commit/38b00e4de11b2cbb8e73e25d0d65d3795281573b))
* **superheroes:** every new issue filing needs the owner's word ([#1522](https://github.com/zwrose/superheroes/issues/1522)) ([dd51b4b](https://github.com/zwrose/superheroes/commit/dd51b4b49e60ac661f033374a13dab8a757005a8))
* **superheroes:** hand cursor a dash-free result path so a collapsed "--" never loses the result ([#1531](https://github.com/zwrose/superheroes/issues/1531)) ([3f363da](https://github.com/zwrose/superheroes/commit/3f363da9e483858ef22da574705986dc36340c02))
* **superheroes:** record-outcome confirms a live pid is the lane's own builder before refusing terminal-child-live ([#1521](https://github.com/zwrose/superheroes/issues/1521)) ([b35b8b6](https://github.com/zwrose/superheroes/commit/b35b8b6f114595d04775e1e26d207cde5ac6c2ce))


### Chores

* **superheroes:** retire lib-homed legacy drift pins and amend the verification-strategy removal basis (C19 layer 1) ([#1516](https://github.com/zwrose/superheroes/issues/1516)) ([24d1c12](https://github.com/zwrose/superheroes/commit/24d1c120d0bc43c73be6eef945a1fc9799b35fd9))
* **superheroes:** retire the charters' restated doctrine and their drift pins (C19 layer 2) ([#1523](https://github.com/zwrose/superheroes/issues/1523)) ([077c6bd](https://github.com/zwrose/superheroes/commit/077c6bd7b4864488ccdbdcdbab70a4e577310908))

## [0.35.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.35.0...superheroes-v0.35.1) (2026-09-27)


### Bug Fixes

* **superheroes:** retire claude's background dispatch mode — print is the only claude mode ([#1507](https://github.com/zwrose/superheroes/issues/1507)) ([ad9c7e8](https://github.com/zwrose/superheroes/commit/ad9c7e89eba4bc6fae9d4df59dc540529004951d))
* **superheroes:** the order-lint semantic seat is a named read-only agent ([#1510](https://github.com/zwrose/superheroes/issues/1510)) ([a046903](https://github.com/zwrose/superheroes/commit/a04690342b0bcce2b71092930ca993090f21a056))
* **superheroes:** the size counter recognizes common test-path conventions, not only a tests/ directory ([#1506](https://github.com/zwrose/superheroes/issues/1506)) ([b2426db](https://github.com/zwrose/superheroes/commit/b2426db7fe11996d4fe23ef572301b19fd22b942))

## [0.35.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.34.0...superheroes-v0.35.0) (2026-09-27)


### Features

* **superheroes:** bounded certification — the fix batch excludes discharged findings and an empty fix leg converges (C13 layer 3) ([#1385](https://github.com/zwrose/superheroes/issues/1385)) ([3ae8354](https://github.com/zwrose/superheroes/commit/3ae8354399da49271788ef07943d4f4eb0f1fee9))
* **superheroes:** builder follow-ups are keyed, and the owner-half writer refuses a dropped one ([#1449](https://github.com/zwrose/superheroes/issues/1449)) ([400afa7](https://github.com/zwrose/superheroes/commit/400afa73bf1cee63a8a9f7c15432771212e5054f))
* **superheroes:** C13 layer 4a — a seat proves it ran; fix-audit rulings carry runner evidence ([#1403](https://github.com/zwrose/superheroes/issues/1403)) ([fc86d36](https://github.com/zwrose/superheroes/commit/fc86d3619f4fb2bbe5625682aac3b2d18e4b61da))
* **superheroes:** C13 layer 4b — the control probe is a sampled competence probe, never a certification gate ([#1412](https://github.com/zwrose/superheroes/issues/1412)) ([0f7bfae](https://github.com/zwrose/superheroes/commit/0f7bfae19cb2cc0ddf9f8c48f07d7dd17a2bba8b))
* **superheroes:** C13 layer 4c-1 — the run-kind check at certification, the auditor-role family (D-B), and control-probe refusal tests ([#1418](https://github.com/zwrose/superheroes/issues/1418)) ([171ced6](https://github.com/zwrose/superheroes/commit/171ced672728f1d34aec10f3fe3781341d087214))
* **superheroes:** C13 layer 4c-2 — the audited-chain finish, with the canonical audit-fold chokepoint ([#1433](https://github.com/zwrose/superheroes/issues/1433)) ([5aee881](https://github.com/zwrose/superheroes/commit/5aee88105cdbc9dbc1b7b5fa627c92c2f3684e72))
* **superheroes:** C13 layer 4c-3 — the fix-audit proof, with the reconciliation rule for audits that found a new issue ([#1439](https://github.com/zwrose/superheroes/issues/1439)) ([e55b92c](https://github.com/zwrose/superheroes/commit/e55b92c6639462e4b9bed59b9bb7575d54568ac1))
* **superheroes:** C13 layer 4d-2 — the rulings channel: rulings reach the round driver as a declared input ([#1459](https://github.com/zwrose/superheroes/issues/1459)) ([9555aac](https://github.com/zwrose/superheroes/commit/9555aac7787bd77241b978e3018c8207dcbbf08d))
* **superheroes:** reset C13 layer 1a — one finding identity and one chokepoint for recorded journal rows (release re-statement of [#1322](https://github.com/zwrose/superheroes/issues/1322)) ([#1497](https://github.com/zwrose/superheroes/issues/1497)) ([bfdc1b7](https://github.com/zwrose/superheroes/commit/bfdc1b740f69146ebd7f0e2986277df23b3a26b7))
* **superheroes:** reset C13 layer 1b — seat provenance from the runner record, the recorded fixer vendor, and the typed receipt fault ([#1327](https://github.com/zwrose/superheroes/issues/1327)) ([f0b9662](https://github.com/zwrose/superheroes/commit/f0b96627a1b68c5749c0c748bc4a692ab190d5c9))
* **superheroes:** reset C13 layer 1c — the cited head a recorded row carries is the runner-observed view head ([#1354](https://github.com/zwrose/superheroes/issues/1354)) ([8e65ab1](https://github.com/zwrose/superheroes/commit/8e65ab1fac144864de1c9464a65a284084eeb17a))
* **superheroes:** reset C13 layer 2a — one finding identity minted at compile, and one home each for the digest subject, the list-type tokens, the audit-provenance vocabulary, and the unauthenticated cause ([#1330](https://github.com/zwrose/superheroes/issues/1330)) ([685bc64](https://github.com/zwrose/superheroes/commit/685bc645e3f179592bc7e2408381a37dcdc97494))
* **superheroes:** reset C13 layer 2b — a re-dispatched finding carries its prior audit and gate ruling into the fixer order; numeric-string lines are coerced, other non-integer lines refused loudly ([#1343](https://github.com/zwrose/superheroes/issues/1343)) ([1c9730f](https://github.com/zwrose/superheroes/commit/1c9730fe10a434211598f9cd5dc3dded4562313b))
* **superheroes:** reset C13 layer 2c — the disposition ledger is the one owner, and a fixed receipt's verify proof is bound to its own head ([#1349](https://github.com/zwrose/superheroes/issues/1349)) ([63c1272](https://github.com/zwrose/superheroes/commit/63c12724b952ffa0f381211489031b7436bc3b88))
* **superheroes:** reset C13 layer 2d — round economy: one verify-gate run per round, the gate beside the audits, fixer batches capped and split ([#1344](https://github.com/zwrose/superheroes/issues/1344)) ([acb7aaa](https://github.com/zwrose/superheroes/commit/acb7aaa3e04d65c60821d01123db0d794bfdf402))
* **superheroes:** the C13 folds — follow-ups validated where given, staged ids never skipped, the ceiling gate on the post-fix head, and the transition rule (C13 layer 2e) ([#1383](https://github.com/zwrose/superheroes/issues/1383)) ([de0c787](https://github.com/zwrose/superheroes/commit/de0c787d44a9f2bd905f8b0b25b9bd57fa0c74e6))
* **superheroes:** the certification writer reads one disposition owner and re-binds fixed receipts to the certified head (C13 layer 2f) ([#1362](https://github.com/zwrose/superheroes/issues/1362)) ([3ecf5b3](https://github.com/zwrose/superheroes/commit/3ecf5b3c3febf09ac1a26f788141f125f713627d))
* **superheroes:** the review loop can move a parked session to another checkout (C13 layer 2i-a) ([#1372](https://github.com/zwrose/superheroes/issues/1372)) ([bdc403f](https://github.com/zwrose/superheroes/commit/bdc403f482e47d98939278dc1855fdaf20a650f5))
* **superheroes:** the round driver can re-emit an order a relocation made stale (C13 layer 2i-b) ([#1380](https://github.com/zwrose/superheroes/issues/1380)) ([5437405](https://github.com/zwrose/superheroes/commit/5437405351d5415d88df2e21dc09a94de687dd15))
* **superheroes:** the terminal finalization returns — fixed receipts re-bind to the certified head inside one step (C13 layer 2g) ([#1365](https://github.com/zwrose/superheroes/issues/1365)) ([cb77cbf](https://github.com/zwrose/superheroes/commit/cb77cbf1645fcf8f464c432d8b113e71aa686fd8))
* **superheroes:** the verify submit refuses recoverably when it cannot resolve its head (C13 layer 2h) ([#1368](https://github.com/zwrose/superheroes/issues/1368)) ([90a370a](https://github.com/zwrose/superheroes/commit/90a370a1e951ff7792b6106daff03fd565926cbb))


### Bug Fixes

* **superheroes:** C13 layer 4d-1 — an unknown-surface panel reviews the diff at its head, or parks ([#1450](https://github.com/zwrose/superheroes/issues/1450)) ([7947f86](https://github.com/zwrose/superheroes/commit/7947f86a9576d1bf97636b8039342b157ba4b245))
* **superheroes:** the charter detector recognizes showrunner-resume and showrunner-handoff seats ([#1495](https://github.com/zwrose/superheroes/issues/1495)) ([d80b42e](https://github.com/zwrose/superheroes/commit/d80b42e812ea4d01bc84f0f47de3d56b7a011d04))
* **superheroes:** the clamp-exact legacy-key collision that holds the C13 stack (layer 2e-b) ([#1384](https://github.com/zwrose/superheroes/issues/1384)) ([a00643b](https://github.com/zwrose/superheroes/commit/a00643b9b12ab0e266db10cc888e89c9739d11d3))
* **superheroes:** the guardian sweep collects what it reports ([#1491](https://github.com/zwrose/superheroes/issues/1491)) ([70adb92](https://github.com/zwrose/superheroes/commit/70adb92b973977ae2d90c3799f24c045cf9e373c))
* **superheroes:** the launcher's stack gate lets an adoption re-occupy its own layer position ([#1489](https://github.com/zwrose/superheroes/issues/1489)) ([65a3ad1](https://github.com/zwrose/superheroes/commit/65a3ad17c324f82743852c6113a8daff165e722c))
* **superheroes:** wave_watch counts a stack position occupied when the stack already has a PR there ([#1455](https://github.com/zwrose/superheroes/issues/1455)) ([325843f](https://github.com/zwrose/superheroes/commit/325843ff7b0e75b65e6d7862d13448783ea76e4c))


### Chores

* **superheroes:** after GPT-6 Sol — registration-probe name, one tier-map source, honest pin tests, size counter, doctrine fixes (release re-statement of [#1464](https://github.com/zwrose/superheroes/issues/1464)) ([#1498](https://github.com/zwrose/superheroes/issues/1498)) ([f4e152a](https://github.com/zwrose/superheroes/commit/f4e152a1a4425d63d2cfd62af2c6152177e998be))
* **superheroes:** C7 eval suite, layer 1 — R8, workhorse cases, README ([#1481](https://github.com/zwrose/superheroes/issues/1481)) ([2f5c3d3](https://github.com/zwrose/superheroes/commit/2f5c3d3ae967d2034927647db97eae8f7e11cc65))
* **superheroes:** C7 eval suite, layer 2 — showrunner cases ([#1482](https://github.com/zwrose/superheroes/issues/1482)) ([a6303b3](https://github.com/zwrose/superheroes/commit/a6303b3ecc95e5c911cdde2d7523eed93118ecde))
* **superheroes:** C7 eval suite, layer 3 — detective and covenant cases, baseline ([#1483](https://github.com/zwrose/superheroes/issues/1483)) ([57c9d8f](https://github.com/zwrose/superheroes/commit/57c9d8f7daa0d7e71170ded9686f3db18f8bc377))
* **superheroes:** C7 layer 1a — dispatch-mechanics swept of provenance, with the await and check-runner sections ([#1474](https://github.com/zwrose/superheroes/issues/1474)) ([3488dee](https://github.com/zwrose/superheroes/commit/3488deee659ea36b37a53fa8f457be87626f754c))
* **superheroes:** C7 layer 1b — the workhorse charter as a map ([#1475](https://github.com/zwrose/superheroes/issues/1475)) ([96cf158](https://github.com/zwrose/superheroes/commit/96cf158c6cd818f1850ee47dd0308917b7226008))
* **superheroes:** C7 layer 2 — the showrunner charter as a map ([#1494](https://github.com/zwrose/superheroes/issues/1494)) ([e8e0a05](https://github.com/zwrose/superheroes/commit/e8e0a051b8dde08a5cb7c58de385774c8aad0a3f))
* **superheroes:** C7 layer 2b — the merge policy's pointers, the vet-receipt fields and the owner-decisions satellites ([#1500](https://github.com/zwrose/superheroes/issues/1500)) ([222ad09](https://github.com/zwrose/superheroes/commit/222ad09ac43cd243f976fe0a2f1a48d07a0cac2f))
* **superheroes:** C7 layer 3 — the detective charter as a map, skill descriptions as pointers, and the landing note ([#1503](https://github.com/zwrose/superheroes/issues/1503)) ([089f6f0](https://github.com/zwrose/superheroes/commit/089f6f0ec40286abddceddcce92d9162be0490ad))
* **superheroes:** one liveness signal — retire the heartbeat's stale half, keep its ending stamp ([#1488](https://github.com/zwrose/superheroes/issues/1488)) ([80f63a8](https://github.com/zwrose/superheroes/commit/80f63a83474431c3904e8b54327c2575dddaf5c1))
* **superheroes:** retire the dispatch salvage paths; a sizing note for long cursor write dispatches ([#1463](https://github.com/zwrose/superheroes/issues/1463)) ([a08376c](https://github.com/zwrose/superheroes/commit/a08376c23dca0bb9720a96ce57124e6a286d1b1b))

## [0.34.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.33.0...superheroes-v0.34.0) (2026-09-25)


### ⚠ BREAKING CHANGES

* **superheroes:** reset C11 layer 1 — one exit-code rule, the fail-closed residuals, and the readout scrub egress ([#1306](https://github.com/zwrose/superheroes/issues/1306))
* **superheroes:** the launcher refuses a CLAUDE_CONFIG_DIR pin that is not the calling seat's own ([#1315](https://github.com/zwrose/superheroes/issues/1315))
* **superheroes:** reset C12 layer 2 — the receipt writer, the evidence seam, and codex runner-side telemetry ([#1295](https://github.com/zwrose/superheroes/issues/1295))
* **superheroes:** reset C12 layer 1 — the authenticated seat-result envelope and the CAS-token record identity ([#1290](https://github.com/zwrose/superheroes/issues/1290))
* **superheroes:** the certified review loop's automated fixer no longer runs a file-scope guard and no longer refuses to edit any file. `escalation.py` loses its `SAFETY_MACHINERY` tuple, its `is_safety_machinery` predicate and its `guard` CLI verb; `escalation_resolve.py` loses its `guard` verb; the `dispatch-fixer` order loses its `Escalation guard` input and the gating step that used it; and `rubric/review-discipline.md` loses the safety-machinery route section. A caller invoking either `guard` verb now gets an argparse rejection, and a fixer dispatched on a finding in the dispatch shell or the loop's own driver edits the file like any other. The checks on those edits are the independent fix audit and each gate's bite-proof.
* **superheroes:** reset C22 — the unconditional orchestration retirements ([#1304](https://github.com/zwrose/superheroes/issues/1304))
* **superheroes:** reset C2 — the routing-time vocabulary, the tier rename, and the narrowed census ([#1292](https://github.com/zwrose/superheroes/issues/1292))
* **superheroes:** reset C10 — the dispatch shell's entry surface shrinks to one seat bundle ([#1283](https://github.com/zwrose/superheroes/issues/1283))
* **superheroes:** reset C5 — retire the owner-authority gate family by census ([#1293](https://github.com/zwrose/superheroes/issues/1293))
* **superheroes:** reset C3 — the review-facing doctrine rules and the pointer-only amendments ([#1286](https://github.com/zwrose/superheroes/issues/1286))
* **superheroes:** reset C4 — the host position, the micro-lane vocabulary, and the host-model sites ([#1285](https://github.com/zwrose/superheroes/issues/1285))
* **superheroes:** reset C17 — the thirteen configuration items, their one homes, and the door's fail direction ([#1282](https://github.com/zwrose/superheroes/issues/1282))
* **superheroes:** reset C16 — the sanitized view shrinks to trusted-repo pollution, and configuration changes become reviewable ([#1280](https://github.com/zwrose/superheroes/issues/1280))
* **superheroes:** reset C1 — promise 1's new shape across its four homes, plus the canonical glossary ([#1277](https://github.com/zwrose/superheroes/issues/1277))

### Features

* **superheroes:** C11 layer 2a — codex reviews come home on the native result channel ([#1310](https://github.com/zwrose/superheroes/issues/1310)) ([d8081e1](https://github.com/zwrose/superheroes/commit/d8081e10765b0c79cc770c48345cecc692f78f96))
* **superheroes:** C11 layer 2a2 — the declared schema is the one admission authority ([#1319](https://github.com/zwrose/superheroes/issues/1319)) ([f44fbb7](https://github.com/zwrose/superheroes/commit/f44fbb742356fac3b36743b608c7429f4cea5a6c))
* **superheroes:** C11 layer 2b — codex writes come home on the native result channel ([#1326](https://github.com/zwrose/superheroes/issues/1326)) ([25ddf27](https://github.com/zwrose/superheroes/commit/25ddf279c49a4153ed19f78b2af58e9ee15de3bf))
* **superheroes:** C11 layer 2c — the marker parser and salvage tiers leave codex's path; the prose for the native channel ([#1328](https://github.com/zwrose/superheroes/issues/1328)) ([7528aa7](https://github.com/zwrose/superheroes/commit/7528aa7ce28caec9e045e0d01758dc75e42b576f))
* **superheroes:** C11 layer 3 — the per-engine conformance probe, the cursor trial's record, and the closing note ([#1332](https://github.com/zwrose/superheroes/issues/1332)) ([6f60dfb](https://github.com/zwrose/superheroes/commit/6f60dfb462d8364172e65b92da4091bf3f41bbf2))
* **superheroes:** C11 layer 3b — the 2c craft follow-ups and the vet-244 fold ([#1335](https://github.com/zwrose/superheroes/issues/1335)) ([1ff04f4](https://github.com/zwrose/superheroes/commit/1ff04f4ba8c65a0a7a4631222eceeca6a600aceb))
* **superheroes:** C11 layer 3c — cursor moves to the typed-file result channel ([#1341](https://github.com/zwrose/superheroes/issues/1341)) ([aaf27b8](https://github.com/zwrose/superheroes/commit/aaf27b8089159c2ea4020b03ccbddcd263c57e8a))
* **superheroes:** C14 layer 1 — command-line Claude as a dispatchable engine, print mode ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1346](https://github.com/zwrose/superheroes/issues/1346)) ([072785e](https://github.com/zwrose/superheroes/commit/072785edf17fd4610ec99cf693abc87d1ee5134d))
* **superheroes:** C14 layer 2a — the claude dispatch-mode contract ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1351](https://github.com/zwrose/superheroes/issues/1351)) ([1eee4ff](https://github.com/zwrose/superheroes/commit/1eee4ff7ed090f2f1e0c35df171e99306f8e2560))
* **superheroes:** C14 layer 2b — the claude background dispatch flow ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1358](https://github.com/zwrose/superheroes/issues/1358)) ([2d59c2c](https://github.com/zwrose/superheroes/commit/2d59c2c5b5c5cb7b0fa3cc1bd324c3135c460187))
* **superheroes:** C14 layer 3a — the engine result contracts ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1360](https://github.com/zwrose/superheroes/issues/1360)) ([4dccfb4](https://github.com/zwrose/superheroes/commit/4dccfb4913e0bfc363032a40c41bba00cb778760))
* **superheroes:** C14 layer 3a-b — the result-completion contract ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1364](https://github.com/zwrose/superheroes/issues/1364)) ([10ab6e1](https://github.com/zwrose/superheroes/commit/10ab6e1af2a3290da76ec3b1405d3d810acdf779))
* **superheroes:** C14 layer 3a-c — stdout is parsed exactly once ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1369](https://github.com/zwrose/superheroes/issues/1369)) ([f887760](https://github.com/zwrose/superheroes/commit/f8877604e7e15233c35193929e29e5e9848de377))
* **superheroes:** C14 layer 3b — the codex role pin reaches the panel, the host model sets the families, the receipt names the real model ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1377](https://github.com/zwrose/superheroes/issues/1377)) ([da41bd7](https://github.com/zwrose/superheroes/commit/da41bd75697e1bb8326c36aa4baa70c5167b81e5))
* **superheroes:** C14 layer 3b-2 — the Astra registration probe and one design for codex role pins ([#1382](https://github.com/zwrose/superheroes/issues/1382)) ([f287dce](https://github.com/zwrose/superheroes/commit/f287dce940e7758d7cf145297e373b1d39927c9c))
* **superheroes:** C14 layer 3c — the engine-dispatch residuals ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1399](https://github.com/zwrose/superheroes/issues/1399)) ([1af416c](https://github.com/zwrose/superheroes/commit/1af416ca939a52209848dec1df332e62401d6495))
* **superheroes:** C14 layer 4a-1 — the adapter is the one home for claude argv; the ledger's background launch record ([#1273](https://github.com/zwrose/superheroes/issues/1273)) ([#1404](https://github.com/zwrose/superheroes/issues/1404)) ([cb66c64](https://github.com/zwrose/superheroes/commit/cb66c6471df230f9dd2cafa6753a37c3d60b867d))
* **superheroes:** C14 layer 4a-2p — builders stay on claude -p, their command comes from the adapter; the builder canary ([#1410](https://github.com/zwrose/superheroes/issues/1410)) ([4d1b99b](https://github.com/zwrose/superheroes/commit/4d1b99b2f33bab8e8893ad133d045d3cbb319953))
* **superheroes:** C15 layer 1a — wave_watch run is a one-shot ([#1413](https://github.com/zwrose/superheroes/issues/1413)) ([8bbd874](https://github.com/zwrose/superheroes/commit/8bbd874595d696f67964c30c2724e5c748d5c68f))
* **superheroes:** C15 layer 1b — wave_watch loop passes over benign wakes and reports them ([#1414](https://github.com/zwrose/superheroes/issues/1414)) ([74674f5](https://github.com/zwrose/superheroes/commit/74674f57e14a309ef78029421593ef2cf7bcccdd))
* **superheroes:** C15 layer 1c — wave_watch loop refuses a second live loop on the same batch ([#1415](https://github.com/zwrose/superheroes/issues/1415)) ([2adac79](https://github.com/zwrose/superheroes/commit/2adac793e0539107d288729c8bb8fee98afa2cb9))
* **superheroes:** every planned stack layer is a sub-issue of its feature issue ([#1430](https://github.com/zwrose/superheroes/issues/1430)) ([11ac4eb](https://github.com/zwrose/superheroes/commit/11ac4eb87b64c89ea4d7b87c17bbf6245a9ec973))
* **superheroes:** gpt-6-sol becomes the codex default; Terra retires; 5.6 Sol stays as a pin ([#1442](https://github.com/zwrose/superheroes/issues/1442)) ([6a4635f](https://github.com/zwrose/superheroes/commit/6a4635fe945e35b6c39f406d0e2cf199710f13f8))
* **superheroes:** order lint before every implementer dispatch — the deterministic half, the semantic seat, and the fixer-emission hook ([#1342](https://github.com/zwrose/superheroes/issues/1342)) ([23acef8](https://github.com/zwrose/superheroes/commit/23acef87aa3dc67022da29c2febf11cf833501eb))
* **superheroes:** reset C1 — promise 1's new shape across its four homes, plus the canonical glossary ([#1277](https://github.com/zwrose/superheroes/issues/1277)) ([3d78d3f](https://github.com/zwrose/superheroes/commit/3d78d3f7e62dedefa1bfeb59d63b5dae82ec9f58))
* **superheroes:** reset C10 — the dispatch shell's entry surface shrinks to one seat bundle ([#1283](https://github.com/zwrose/superheroes/issues/1283)) ([898c0ff](https://github.com/zwrose/superheroes/commit/898c0ff21d9270781962cff90c31507ca4ef8d90))
* **superheroes:** reset C11 layer 1 — one exit-code rule, the fail-closed residuals, and the readout scrub egress ([#1306](https://github.com/zwrose/superheroes/issues/1306)) ([3874783](https://github.com/zwrose/superheroes/commit/3874783138a802a5ee4ef997a8765632a726fb1d))
* **superheroes:** reset C12 layer 1 — the authenticated seat-result envelope and the CAS-token record identity ([#1290](https://github.com/zwrose/superheroes/issues/1290)) ([71dfde2](https://github.com/zwrose/superheroes/commit/71dfde2a8c990d2b0898dc7a741c739411accf73))
* **superheroes:** reset C12 layer 2 — the receipt writer, the evidence seam, and codex runner-side telemetry ([#1295](https://github.com/zwrose/superheroes/issues/1295)) ([0176207](https://github.com/zwrose/superheroes/commit/0176207bb3c4e35f6991dc14b51b7869a0de0731))
* **superheroes:** reset C16 — the sanitized view shrinks to trusted-repo pollution, and configuration changes become reviewable ([#1280](https://github.com/zwrose/superheroes/issues/1280)) ([06f3ce3](https://github.com/zwrose/superheroes/commit/06f3ce3cf49814d1222602bcaa4cf088da1aa11f))
* **superheroes:** reset C17 — the thirteen configuration items, their one homes, and the door's fail direction ([#1282](https://github.com/zwrose/superheroes/issues/1282)) ([33d7c1a](https://github.com/zwrose/superheroes/commit/33d7c1a4b906d9b8ce5363080786337faefa0aa2))
* **superheroes:** reset C2 — the routing-time vocabulary, the tier rename, and the narrowed census ([#1292](https://github.com/zwrose/superheroes/issues/1292)) ([fa4211c](https://github.com/zwrose/superheroes/commit/fa4211c648919e3782d32f1ec12548c3219698f4))
* **superheroes:** reset C21 — retire the safety-machinery fixer refusal ([#1305](https://github.com/zwrose/superheroes/issues/1305)) ([a758c34](https://github.com/zwrose/superheroes/commit/a758c345186e44d684709ee455cf5d19a2869a3f))
* **superheroes:** reset C22 — the unconditional orchestration retirements ([#1304](https://github.com/zwrose/superheroes/issues/1304)) ([b1ea870](https://github.com/zwrose/superheroes/commit/b1ea87030f7d7475de9efd16c2b99bab11bbe3b5))
* **superheroes:** reset C3 — the review-facing doctrine rules and the pointer-only amendments ([#1286](https://github.com/zwrose/superheroes/issues/1286)) ([f6570e0](https://github.com/zwrose/superheroes/commit/f6570e0e2f5fb56bb62970d5538a0c7c255e37d2))
* **superheroes:** reset C4 — the host position, the micro-lane vocabulary, and the host-model sites ([#1285](https://github.com/zwrose/superheroes/issues/1285)) ([bf49fa1](https://github.com/zwrose/superheroes/commit/bf49fa1296e93e086ef12779e66b57ccb1ef7960))
* **superheroes:** reset C5 — retire the owner-authority gate family by census ([#1293](https://github.com/zwrose/superheroes/issues/1293)) ([3c9bd58](https://github.com/zwrose/superheroes/commit/3c9bd58b71689c88883fec79db0d3384399f2237))
* **superheroes:** reset C6 — the keep-or-retire list, workaround markers, and the consumer-report channel ([#1281](https://github.com/zwrose/superheroes/issues/1281)) ([8ba68be](https://github.com/zwrose/superheroes/commit/8ba68be05067d7a10b964a27749036da4918b89a))
* **superheroes:** showrunner-handoff and showrunner-resume — the advisor seat moves by two commands ([#1318](https://github.com/zwrose/superheroes/issues/1318)) ([1875d85](https://github.com/zwrose/superheroes/commit/1875d855d91a05344e2e0272d8e42710cbdd190c))
* **superheroes:** stack-native builds, layer 1 — the native-stack doctrine and the verification rewrite ([#1350](https://github.com/zwrose/superheroes/issues/1350)) ([e7c6f7f](https://github.com/zwrose/superheroes/commit/e7c6f7f4388e772c7fdac02b228695e8f9a19fff))
* **superheroes:** stack-native builds, layer 2a — the membership read ([#1352](https://github.com/zwrose/superheroes/issues/1352)) ([90693c8](https://github.com/zwrose/superheroes/commit/90693c88a3bdf6b0f215cb25f65ecbe42f8bd8ba))
* **superheroes:** stack-native builds, layer 2b — the stack-reading half (premise fields, the base-not-layer-head gate, and one shared read budget) ([#1355](https://github.com/zwrose/superheroes/issues/1355)) ([227f3c5](https://github.com/zwrose/superheroes/commit/227f3c52d1d938e295d98bf5ebc427d4726ca3b6))
* **superheroes:** stack-native builds, layer 2c — the consumers half (wave watch, register copy, the gate's own causes, and the doctrine correction) ([#1357](https://github.com/zwrose/superheroes/issues/1357)) ([7928482](https://github.com/zwrose/superheroes/commit/79284828a31dcc9133cf183bc42f136dc1a60f88))
* **superheroes:** stack-native builds, layer 2d — one home for the shared reads, the premise's planned layer count, and the passed git environment ([#1361](https://github.com/zwrose/superheroes/issues/1361)) ([325ad7c](https://github.com/zwrose/superheroes/commit/325ad7c3a6f4354a5f13caff7e2f1a3212b607a8))
* **superheroes:** stack-native builds, layer 2f — the verdict reader and the dependency gate ([#1367](https://github.com/zwrose/superheroes/issues/1367)) ([794f6ed](https://github.com/zwrose/superheroes/commit/794f6ed6a27e0c4adfe99fce0af4ecdc0c1d6060))
* **superheroes:** the builder's size tripwire resolves by agent message ([#1436](https://github.com/zwrose/superheroes/issues/1436)) ([b87ebeb](https://github.com/zwrose/superheroes/commit/b87ebeb155ad16baf439383861e9dabfe9ecfa4d))
* **superheroes:** the launcher refuses a CLAUDE_CONFIG_DIR pin that is not the calling seat's own ([#1315](https://github.com/zwrose/superheroes/issues/1315)) ([70af138](https://github.com/zwrose/superheroes/commit/70af138890d52fe3ab5c72e6c3973ccee3bef79d))
* **superheroes:** the stack completion signal, and the advisor seat read from a versioned binary ([#1340](https://github.com/zwrose/superheroes/issues/1340) layer 2g) ([#1370](https://github.com/zwrose/superheroes/issues/1370)) ([86ed6f6](https://github.com/zwrose/superheroes/commit/86ed6f68f3a78411df3c97b7d8dbc4119a3ba296))
* **superheroes:** vet checks as a vetChecks key in core.md's JSON block ([#1238](https://github.com/zwrose/superheroes/issues/1238)) ([#1437](https://github.com/zwrose/superheroes/issues/1437)) ([f529c4a](https://github.com/zwrose/superheroes/commit/f529c4ac68d1846f21d846996e1158569e68b8b2))


### Bug Fixes

* **superheroes:** C15 layer 2 — the launcher findings, the all-six-kept record, and the heartbeat outcome ([#1429](https://github.com/zwrose/superheroes/issues/1429)) ([2345957](https://github.com/zwrose/superheroes/commit/23459575784f1f4a5d2d5666f97dae05c3705b75))
* **superheroes:** keep the test suite from writing the real checkout's review scope marker ([#1381](https://github.com/zwrose/superheroes/issues/1381)) ([8e9a12a](https://github.com/zwrose/superheroes/commit/8e9a12a00c0f6e791bb889d85e30f9712f85b1de))
* **superheroes:** showrunner-resume never adopts a lane whose pull request is ready ([#1323](https://github.com/zwrose/superheroes/issues/1323)) ([cb36417](https://github.com/zwrose/superheroes/commit/cb364170eda6bbf55f737479d514599ad7134054))
* **superheroes:** the order lint passes an order that inlines the shipped implementer template ([#1378](https://github.com/zwrose/superheroes/issues/1378)) ([b956741](https://github.com/zwrose/superheroes/commit/b9567412689eceb33b2ee544a5c163b244bc2a53))
* **superheroes:** the verify command binds a {baseRef} token to the pinned base commit ([#1336](https://github.com/zwrose/superheroes/issues/1336)) ([a9f1095](https://github.com/zwrose/superheroes/commit/a9f1095e3c3d113105c2f5437693b19d242d7435))


### Chores

* **superheroes:** C15 layer 3 — the plugin-root seam and its lint retire ([#1432](https://github.com/zwrose/superheroes/issues/1432)) ([b5f25c4](https://github.com/zwrose/superheroes/commit/b5f25c4afbf6f53f7a3954bcbfbf26e066a9b5df))
* **superheroes:** one pinned Python, drift-guarded ([#1228](https://github.com/zwrose/superheroes/issues/1228)) ([#1427](https://github.com/zwrose/superheroes/issues/1427)) ([911a957](https://github.com/zwrose/superheroes/commit/911a9578b8cb8cda3351633b7d65958646e28de9))

## [0.33.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.32.0...superheroes-v0.33.0) (2026-08-31)


### Features

* **superheroes:** fold-time owner-gate guidance reaches the emitted fixer order ([#1255](https://github.com/zwrose/superheroes/issues/1255)) ([c6391e0](https://github.com/zwrose/superheroes/commit/c6391e0caa0f8c63ec11c53fd4c508c43be2d295))
* **superheroes:** seat_canary engagement needs investigation evidence; undetected plant is never a pass ([#1253](https://github.com/zwrose/superheroes/issues/1253)) ([59c8dee](https://github.com/zwrose/superheroes/commit/59c8deefbe2826ba7833e4d99de74ce57d59ced8))


### Bug Fixes

* **superheroes:** deflake the pilot process-group teardown family under -n auto ([#1216](https://github.com/zwrose/superheroes/issues/1216)) ([c3b45e6](https://github.com/zwrose/superheroes/commit/c3b45e6aa18801621e8b9ae1534ccb0b3aad9ff6))
* **superheroes:** launcher injects CLAUDE_CONFIG_DIR into spawned children ([#1249](https://github.com/zwrose/superheroes/issues/1249)) ([909ece2](https://github.com/zwrose/superheroes/commit/909ece2c5b9df473377f07109cc0f245bd5339e3))
* **superheroes:** prove the tripwire-residual guards on test_round_driver.py and scope per-round seatMapUnjudgeable to its own round ([#1218](https://github.com/zwrose/superheroes/issues/1218)) ([8156fb0](https://github.com/zwrose/superheroes/commit/8156fb0ada872c9fff75bed289d9620d44f8ca28))

## [0.32.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.31.0...superheroes-v0.32.0) (2026-08-28)


### ⚠ BREAKING CHANGES

* **superheroes:** retire the presence flag — provisional-default plus disclosure at every question site (release re-statement of #1142) ([#1208](https://github.com/zwrose/superheroes/issues/1208))
* **superheroes:** remove review-code --post — zero recorded consumers; resolve_diff_lines.py goes with it ([#1137](https://github.com/zwrose/superheroes/issues/1137))

### Features

* **superheroes:** dispatch the grounding seat behind one trust boundary ([#609](https://github.com/zwrose/superheroes/issues/609) stage 2) ([#1130](https://github.com/zwrose/superheroes/issues/1130)) ([5607de0](https://github.com/zwrose/superheroes/commit/5607de09963003f82550e41373cf1f49095b49c4))
* **superheroes:** dogfood version-skew guard — named degradation when the installed plugin is behind the repo's own semantics ([#677](https://github.com/zwrose/superheroes/issues/677)) ([#1117](https://github.com/zwrose/superheroes/issues/1117)) ([91cdb85](https://github.com/zwrose/superheroes/commit/91cdb85011058f300eea11459be1d6fc4f233372))
* **superheroes:** encode the three surviving trap classes as review lenses ([#1099](https://github.com/zwrose/superheroes/issues/1099)) ([f731745](https://github.com/zwrose/superheroes/commit/f731745c2bbb52960c5360482bcde3fdde58ee14))
* **superheroes:** grounding-seat PR-body staging machinery, fail-closed ([#609](https://github.com/zwrose/superheroes/issues/609) stage 1) ([#1106](https://github.com/zwrose/superheroes/issues/1106)) ([5aa1e2f](https://github.com/zwrose/superheroes/commit/5aa1e2f7242dd4c36ab02e2aa5a72263b047e8cf))
* **superheroes:** launcher pins Opus builders to effort medium — CLAUDE_EFFORT injected at spawn, --effort overrides ([#1159](https://github.com/zwrose/superheroes/issues/1159)) ([19fb379](https://github.com/zwrose/superheroes/commit/19fb379f57ce453797c3f682a4efd02077be359c))
* **superheroes:** one owner each for session-mode and the skew status vocabulary ([#1151](https://github.com/zwrose/superheroes/issues/1151)) ([#1160](https://github.com/zwrose/superheroes/issues/1160)) ([abe1075](https://github.com/zwrose/superheroes/commit/abe10757133d3e8c990dd0b063941315a6ab316f))
* **superheroes:** per-round seat-map receipts replace the shared accumulator (release re-statement of [#1183](https://github.com/zwrose/superheroes/issues/1183)) ([#1207](https://github.com/zwrose/superheroes/issues/1207)) ([1914afe](https://github.com/zwrose/superheroes/commit/1914afe146758973a568fd127903df08e84b0dc2))
* **superheroes:** receipt truth by construction — liveness provenance, disclosure reconcile, severity normalize-on-ingest ([#1119](https://github.com/zwrose/superheroes/issues/1119)) ([0806527](https://github.com/zwrose/superheroes/commit/0806527b904a7bacee13174297bde46bb51c3057))
* **superheroes:** remove review-code --post — zero recorded consumers; resolve_diff_lines.py goes with it ([#1137](https://github.com/zwrose/superheroes/issues/1137)) ([88d9eac](https://github.com/zwrose/superheroes/commit/88d9eac50ffc6b4f2d80a4cfc7513f7b9e15f33e))
* **superheroes:** retire the presence flag — provisional-default plus disclosure at every question site (release re-statement of [#1142](https://github.com/zwrose/superheroes/issues/1142)) ([#1208](https://github.com/zwrose/superheroes/issues/1208)) ([3e1395d](https://github.com/zwrose/superheroes/commit/3e1395d732e7c1fb317a50d41a093bc090b29693))
* **superheroes:** review-payload grading gets a per-dispatch nonce — key-spelling and echo forfeits of engaged reviews end ([#1145](https://github.com/zwrose/superheroes/issues/1145)) ([#1173](https://github.com/zwrose/superheroes/issues/1173)) ([0c12ab7](https://github.com/zwrose/superheroes/commit/0c12ab7394f260d62f4a1ea7581b6652804ec0ce))
* **superheroes:** state-schema v4 with a version-spelling census; one home for seat-map resolution; the _provenance producer ([#1194](https://github.com/zwrose/superheroes/issues/1194)) ([7696d37](https://github.com/zwrose/superheroes/commit/7696d37221a35fef76cd739a3cb2bbb3f4497cd0))
* **superheroes:** the driver mandate — bridge the loop-skip excuses now, flip non-driver full-lane review to a vet finding at the milestone close ([#1103](https://github.com/zwrose/superheroes/issues/1103)) ([f9910f7](https://github.com/zwrose/superheroes/commit/f9910f7d9b8c0ebac435b5cd6aa114946ea805c0))
* **superheroes:** the safety-machinery route — guard refuses the fixer, ordered work orders or park ([#1127](https://github.com/zwrose/superheroes/issues/1127)) ([06777cd](https://github.com/zwrose/superheroes/commit/06777cd0122600c2b35870b157a94499e6740f67))
* **superheroes:** the worth-it gate and the venue ladder — unified residual-triage doctrine ([#1113](https://github.com/zwrose/superheroes/issues/1113)) ([#1118](https://github.com/zwrose/superheroes/issues/1118)) ([616be23](https://github.com/zwrose/superheroes/commit/616be2317b5dae165f74c10d10efc97c49bc8135))


### Bug Fixes

* **superheroes:** anchor source_guard's shipped-source match to the operation's own dir_fd ([#1171](https://github.com/zwrose/superheroes/issues/1171)) ([0aa064a](https://github.com/zwrose/superheroes/commit/0aa064a29fcd7c7f7ef1aa3d284508218e488779))
* **superheroes:** certification-receipt surfaces consume the shared machinery (release re-statement of [#1201](https://github.com/zwrose/superheroes/issues/1201)) ([#1211](https://github.com/zwrose/superheroes/issues/1211)) ([5a6ae1d](https://github.com/zwrose/superheroes/commit/5a6ae1d546dacdcbeefbdbbd25f904dc923f94b8))
* **superheroes:** certified-record fidelity — per-round verifyPasses, owner-fold provenance vocabulary, record-result round/phase fences ([#1184](https://github.com/zwrose/superheroes/issues/1184)) ([d3be3be](https://github.com/zwrose/superheroes/commit/d3be3be4eb368665540e3c1177f0777bb6180628))
* **superheroes:** de-time the answer_at_exit pair and decouple the pilot-cleanup sentinel budget ([#1146](https://github.com/zwrose/superheroes/issues/1146)) ([#1150](https://github.com/zwrose/superheroes/issues/1150)) ([7268870](https://github.com/zwrose/superheroes/commit/7268870202c71d5dc89c0a5e3bf9d691d409b2a9))
* **superheroes:** de-time two wall-clock test assertions ([#1132](https://github.com/zwrose/superheroes/issues/1132)) ([#1134](https://github.com/zwrose/superheroes/issues/1134)) ([0ca10ec](https://github.com/zwrose/superheroes/commit/0ca10ecfac7c174514e7c70f4042860297595c92))
* **superheroes:** decide panel liveness per cell, not per vendor ([#1101](https://github.com/zwrose/superheroes/issues/1101)) ([e5f2861](https://github.com/zwrose/superheroes/commit/e5f28612e8c0647d5c3200b35115de64059b76d7))
* **superheroes:** dirt probe proves the guard teardown arm fires end-to-end (release re-statement of [#1128](https://github.com/zwrose/superheroes/issues/1128)) ([#1209](https://github.com/zwrose/superheroes/issues/1209)) ([93f57ad](https://github.com/zwrose/superheroes/commit/93f57adb844654b2062368ef4a4acb6d9ff3039e))
* **superheroes:** dispatch receiver minors — stream-honest markers, one cap-arithmetic home, diagnosable rewrite failure ([#1124](https://github.com/zwrose/superheroes/issues/1124)) ([#1157](https://github.com/zwrose/superheroes/issues/1157)) ([afbaeb4](https://github.com/zwrose/superheroes/commit/afbaeb4c9f805677cb253f103631a750aa5c2e38))
* **superheroes:** dispatch result path — payload-semantics registry, contracts below the transport core ([#1123](https://github.com/zwrose/superheroes/issues/1123)) ([#1129](https://github.com/zwrose/superheroes/issues/1129)) ([503dee9](https://github.com/zwrose/superheroes/commit/503dee91e2c0906a3ffab4cb414bb28f5ed307ee))
* **superheroes:** dispatch runner honesty — grade by declared payload contract, name the stdout cap, stop counting sibling worktrees as dirt ([#1120](https://github.com/zwrose/superheroes/issues/1120)) ([59bf510](https://github.com/zwrose/superheroes/commit/59bf5107cd7a97071b23ee9e084f8f81369768fc))
* **superheroes:** literal-pin the findings-example marker; investigated-echo reuses _build_placeholder_set ([#1180](https://github.com/zwrose/superheroes/issues/1180)) ([afd0f44](https://github.com/zwrose/superheroes/commit/afd0f44c04ebdd3e9cb6f11c42a86fca134a0720))
* **superheroes:** one severity vocabulary on the review driver's fold path ([#1102](https://github.com/zwrose/superheroes/issues/1102)) ([30a6321](https://github.com/zwrose/superheroes/commit/30a6321bec1081f2dd7f012bb4bd273483262c89))
* **superheroes:** partial clones fail fast in sanitized-view construction ([#1100](https://github.com/zwrose/superheroes/issues/1100)) ([4d7a4cf](https://github.com/zwrose/superheroes/commit/4d7a4cf5fc5f173905f7402475ac04bd96530f07))
* **superheroes:** post-[#1121](https://github.com/zwrose/superheroes/issues/1121) fast-follows — reap cache-only probe mode, three accuracy fixes ([#1139](https://github.com/zwrose/superheroes/issues/1139)) ([c63992a](https://github.com/zwrose/superheroes/commit/c63992af887f4f22fbf895ce36539aaf9c697aaf))
* **superheroes:** recordsPath reaches the CLI — the disclosure-faithful producer rides submit-accept and the corrupt-resume park fires from next ([#1196](https://github.com/zwrose/superheroes/issues/1196)) ([#1200](https://github.com/zwrose/superheroes/issues/1200)) ([5a2a3a6](https://github.com/zwrose/superheroes/commit/5a2a3a616034706ccc01b05c251075e42d423965))
* **superheroes:** review-only headless — prose degradation instead of a stall ([#1133](https://github.com/zwrose/superheroes/issues/1133)) ([#1135](https://github.com/zwrose/superheroes/issues/1135)) ([e5caf38](https://github.com/zwrose/superheroes/commit/e5caf38a259086ab570f48e8f5e6622195b75b0c))
* **superheroes:** round_adapters joins SAFETY_MACHINERY; retire the self-comparing VERDICTS test ([#1147](https://github.com/zwrose/superheroes/issues/1147)) ([#1149](https://github.com/zwrose/superheroes/issues/1149)) ([7aa5b94](https://github.com/zwrose/superheroes/commit/7aa5b9414881716f2335e75f1e1694fdae8a40ff))
* **superheroes:** round_records presence checks ask about the entry, not the target (release re-statement of [#1192](https://github.com/zwrose/superheroes/issues/1192)) ([#1206](https://github.com/zwrose/superheroes/issues/1206)) ([2f35e36](https://github.com/zwrose/superheroes/commit/2f35e3693194c059dcee0664e079655bca145fd8))
* **superheroes:** separate what a submitted seat map is trusted to assert from what it may reveal ([#1190](https://github.com/zwrose/superheroes/issues/1190)) ([#1202](https://github.com/zwrose/superheroes/issues/1202)) ([156e66b](https://github.com/zwrose/superheroes/commit/156e66b3eb389bd150690e2f8f6ba695d8e4f34f))
* **superheroes:** seven review-driver defects on the hand-maintained-mirror seam, plus the drift pins that stop the class returning ([#1107](https://github.com/zwrose/superheroes/issues/1107)) ([#1169](https://github.com/zwrose/superheroes/issues/1169)) ([84c612b](https://github.com/zwrose/superheroes/commit/84c612be7b7917e22a5fa54690c6d00bfa8d0064))
* **superheroes:** stall fix batch unions the not-discharged audit targets ([#1165](https://github.com/zwrose/superheroes/issues/1165)) ([#1176](https://github.com/zwrose/superheroes/issues/1176)) ([6c74c1f](https://github.com/zwrose/superheroes/commit/6c74c1f30e81a0a3c9502f34f18759277f7c9395))
* **superheroes:** stop the test suite disabling handback-gate guards under -n auto ([#1153](https://github.com/zwrose/superheroes/issues/1153)) ([4a9efbb](https://github.com/zwrose/superheroes/commit/4a9efbbf2680f2418758d7413076c7edd1b83420))
* **superheroes:** the decision-point census says what it checks — final enumerated-set pass, with the unproven legs proven ([#1144](https://github.com/zwrose/superheroes/issues/1144)) ([#1163](https://github.com/zwrose/superheroes/issues/1163)) ([c62d50e](https://github.com/zwrose/superheroes/commit/c62d50ea3c98bfd527d47c8f72ff363ef83e732a))
* **superheroes:** the driver persists the per-round disclosure block its resume path restores ([#1193](https://github.com/zwrose/superheroes/issues/1193)) ([871e1b7](https://github.com/zwrose/superheroes/commit/871e1b72498a3c07b0d565e4fc68affd73ab5a5a))
* **superheroes:** the review loop's record verbs stop lying about what landed ([#1131](https://github.com/zwrose/superheroes/issues/1131)) ([#1179](https://github.com/zwrose/superheroes/issues/1179)) ([7bf4ac3](https://github.com/zwrose/superheroes/commit/7bf4ac35330c24d708e380af038366666c46d051))
* **superheroes:** truncation grading — a stamped pre-cap stdoutBytes outranks marker text ([#1125](https://github.com/zwrose/superheroes/issues/1125)) ([#1143](https://github.com/zwrose/superheroes/issues/1143)) ([3d84bc2](https://github.com/zwrose/superheroes/commit/3d84bc28dedef22ae607137a56145e4ba8f510df))
* **superheroes:** walk-9 test-quality bundle — loose assertions tightened, tautologies replaced, producer round-key spelling pinned ([#1199](https://github.com/zwrose/superheroes/issues/1199)) ([72aad7d](https://github.com/zwrose/superheroes/commit/72aad7d8ba87b3f00417a2ea40888c5d3479dd3f))


### Chores

* **superheroes:** walk-10 cleanup bundle — detector pins, dead alias, one decode home, doc drift-pin ([#1214](https://github.com/zwrose/superheroes/issues/1214)) ([32704af](https://github.com/zwrose/superheroes/commit/32704af68f389d0e0d469c3c0bbf908e9a602caf))

## [0.31.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.30.0...superheroes-v0.31.0) (2026-08-21)


### Features

* **superheroes:** a hard round ceiling that halts the review loop loud regardless of the latest round ([#1064](https://github.com/zwrose/superheroes/issues/1064)) ([3fc88c5](https://github.com/zwrose/superheroes/commit/3fc88c59a5ca2a471a18c1cf58fc88dd75f3da16))
* **superheroes:** advance --owner-artifact — close the owner-gate dead end on the durable-record path ([#1076](https://github.com/zwrose/superheroes/issues/1076)) ([e352ee4](https://github.com/zwrose/superheroes/commit/e352ee4ac9900756500f92905b0c72fa8fc6ac17))
* **superheroes:** decomposition + the epic contract — coverage map, register, package read, verbatim injection ([#1073](https://github.com/zwrose/superheroes/issues/1073)) ([7cc0ef2](https://github.com/zwrose/superheroes/commit/7cc0ef2acf2fe5f846b644b194eceeec44f8b9e2))
* **superheroes:** detector hygiene under the byte-literal-floor ruling — fixes, the rubric section, and the structural trim ([#1072](https://github.com/zwrose/superheroes/issues/1072)) ([3300e67](https://github.com/zwrose/superheroes/commit/3300e6713c309ed40c67a0110178ac7148f463e5))
* **superheroes:** discovery — consent-gated investigation, adaptive elicitation, three exits, the weight call ([#1067](https://github.com/zwrose/superheroes/issues/1067)) ([cf02260](https://github.com/zwrose/superheroes/commit/cf02260f5486ce245c661f8f119c51b710fdca46))
* **superheroes:** dispatch-review/dispatch-write create their own run directory (release re-statement of [#1082](https://github.com/zwrose/superheroes/issues/1082)) ([#1087](https://github.com/zwrose/superheroes/issues/1087)) ([abeadbf](https://github.com/zwrose/superheroes/commit/abeadbf433baaafc93fda85d7445a1a0060b8764))
* **superheroes:** four-route intake + the builder's side of the discovery boundary ([#1068](https://github.com/zwrose/superheroes/issues/1068)) ([bbca624](https://github.com/zwrose/superheroes/commit/bbca624721c1b58a80c44e99ffc2ea730554a753))
* **superheroes:** package-read audit validator — declared per-kind schemas replace the hand-rolled ladder ([#1086](https://github.com/zwrose/superheroes/issues/1086)) ([af1455d](https://github.com/zwrose/superheroes/commit/af1455d5075f07cf776cc56d17d47ee30961efd8))
* **superheroes:** pre-doctrine issue on-ramp — the intake stop-report carries its own repair ([#1090](https://github.com/zwrose/superheroes/issues/1090)) ([49b8deb](https://github.com/zwrose/superheroes/commit/49b8deb615aa42ef5313bd740f2ae703f95ba9a8))
* **superheroes:** set_gate refuses on unrewritten managed keys; the v1 parent vestige is removed for real ([#1074](https://github.com/zwrose/superheroes/issues/1074)) ([7ba0fac](https://github.com/zwrose/superheroes/commit/7ba0fac4df1b6363fc30dc60614b83e4661e5368))
* **superheroes:** spec closure — the closure receipt and the owner's delivery decision ([#1081](https://github.com/zwrose/superheroes/issues/1081)) ([985e35d](https://github.com/zwrose/superheroes/commit/985e35d6505a3e419044418a81fe13bff07ef136))
* **superheroes:** spec content rules — the merged Dispositions table, the elicitation test, and what may change after approval ([#1075](https://github.com/zwrose/superheroes/issues/1075)) ([351fc15](https://github.com/zwrose/superheroes/commit/351fc15b5e8e7d8057cb8bd4af9cf0523be29c5d))
* **superheroes:** the anchor invariant at all three layers — filing, build intake, vet ([#1065](https://github.com/zwrose/superheroes/issues/1065)) ([5f79d63](https://github.com/zwrose/superheroes/commit/5f79d6311333def996dfc87523686cf92ff14a00))
* **superheroes:** the approval path owns the `approved:` date ([#1069](https://github.com/zwrose/superheroes/issues/1069)) ([e166609](https://github.com/zwrose/superheroes/commit/e166609b9b63406c75905cd84d7368831c5caa0b))


### Bug Fixes

* **superheroes:** fail-closed model-tier accessor — tier read failures are no longer invisible ([#1085](https://github.com/zwrose/superheroes/issues/1085)) ([b4d406f](https://github.com/zwrose/superheroes/commit/b4d406fc1ace99ade3810967d3de786e24ca43a2))
* **superheroes:** pin declare_batch idempotency and close the batch-declared doors ([#1084](https://github.com/zwrose/superheroes/issues/1084)) ([fbb2de1](https://github.com/zwrose/superheroes/commit/fbb2de1c2b7ca0449d3655a345b5af98b8863ef9))
* **superheroes:** validate collectionManifest keys at the earliest boundary — a mis-keyed manifest refuses loudly instead of burning the loop ([#1083](https://github.com/zwrose/superheroes/issues/1083)) ([8b8d2d0](https://github.com/zwrose/superheroes/commit/8b8d2d068a0b06e2cefd12513115e1a4d058da62))

## [0.30.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.29.1...superheroes-v0.30.0) (2026-08-17)


### Features

* **superheroes:** orchestrator-fulfilled run-verify fold writes its seat record and refuses landing-ambiguous ([#1059](https://github.com/zwrose/superheroes/issues/1059)) ([1e679c6](https://github.com/zwrose/superheroes/commit/1e679c63418591cd0e2b40b7c7e59bbf6c90adb4))
* **superheroes:** surface overlap becomes a recorded, disclosed warning ([#1058](https://github.com/zwrose/superheroes/issues/1058)) ([9a4415b](https://github.com/zwrose/superheroes/commit/9a4415b3ee6b601363a540a5ef797d4cdbdd6b13))
* **superheroes:** the exact-text checker — one script, three invocation points (seam child 2) ([#1056](https://github.com/zwrose/superheroes/issues/1056)) ([325fa4c](https://github.com/zwrose/superheroes/commit/325fa4c965402b15bebfde8022923eafd4b6266d))


### Bug Fixes

* **superheroes:** seat_map compose --pins accepts a string vendor shorthand and refuses other shapes by name ([#1057](https://github.com/zwrose/superheroes/issues/1057)) ([1a983cf](https://github.com/zwrose/superheroes/commit/1a983cf4078dc0844482e650a3a19559b7babba0))


### Chores

* **superheroes:** hygiene trio — safe gh body read-modify-write, pycache_prefix on the local gate, 0o000 fixtures hand their mode back ([#1053](https://github.com/zwrose/superheroes/issues/1053)) ([f53563a](https://github.com/zwrose/superheroes/commit/f53563a6a62c8c9dddf767c9c49be9cfb47cea94))

## [0.29.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.29.0...superheroes-v0.29.1) (2026-08-16)


### Chores

* **superheroes:** re-state [#1050](https://github.com/zwrose/superheroes/issues/1050) for release — superpowers mentions retired from plugin surfaces ([#1051](https://github.com/zwrose/superheroes/issues/1051)) ([f169e1c](https://github.com/zwrose/superheroes/commit/f169e1caa9dc45cdc57ffde82d17f98df881bfdf))

## [0.29.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.28.0...superheroes-v0.29.0) (2026-08-16)


### Features

* **superheroes:** the detective — observe-only diagnosis hero (spec the-detective-16c561, whole) ([#1046](https://github.com/zwrose/superheroes/issues/1046)) ([826fa4c](https://github.com/zwrose/superheroes/commit/826fa4ccde7df49f8596e6ce73719ce5aeeb2297))
* **superheroes:** the issue contract — three-slot skeleton, anchor block, DoD bar (seam child) ([#1042](https://github.com/zwrose/superheroes/issues/1042)) ([03f9da4](https://github.com/zwrose/superheroes/commit/03f9da4673d8339fdbd80869a8ac9150ca8b657d))

## [0.28.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.27.0...superheroes-v0.28.0) (2026-08-16)


### Features

* **superheroes:** adopt cursor-grok-4.6 as the cursor judge model — replace 4.5, §7.5 pair amendment, post-acquisition family-prose fix (release re-statement of [#1013](https://github.com/zwrose/superheroes/issues/1013)) ([#1033](https://github.com/zwrose/superheroes/issues/1033)) ([fe83ac7](https://github.com/zwrose/superheroes/commit/fe83ac7c53431ef1bbdcf6450926130a5a824125))
* **superheroes:** dispatch-review --mode brief-check — sanctioned diff-less brief-check dispatch through the runner ([#1020](https://github.com/zwrose/superheroes/issues/1020)) ([5dfd186](https://github.com/zwrose/superheroes/commit/5dfd186b5576d1145ec914177778b29a625c05aa))
* **superheroes:** launcher record-outcome --await-exit — wait out the builder's exit so wave_watch loop is the sole watcher ([#1045](https://github.com/zwrose/superheroes/issues/1045)) ([fc14211](https://github.com/zwrose/superheroes/commit/fc14211635ea27113c8631433cce3932b6e644aa))
* **superheroes:** owner-decisions delivery contract — reference, charter pointers, collector preamble, /superheroes:discuss-open-decisions ([#1018](https://github.com/zwrose/superheroes/issues/1018)) ([fc85fdd](https://github.com/zwrose/superheroes/commit/fc85fddf8a1ed96d860b200d3ba893e6c8ee88e0))
* **superheroes:** wave_watch discloses an unresolved transcript read (transcript-unresolved) and searches the lane's recorded config dir ([#1041](https://github.com/zwrose/superheroes/issues/1041)) ([bae2e48](https://github.com/zwrose/superheroes/commit/bae2e48228be9e75f16dbbabbbfbbd7cff174533))
* **superheroes:** wave_watch loop verb — one background arm per batch, arming doctrine rewrite, wave_watch.py rider family (release re-statement of [#1012](https://github.com/zwrose/superheroes/issues/1012)) ([#1032](https://github.com/zwrose/superheroes/issues/1032)) ([aca7b64](https://github.com/zwrose/superheroes/commit/aca7b64a78d726f792faf20c00903e2de7ab5676))


### Bug Fixes

* **superheroes:** dispatch-review carries verdict-shaped results as a first-class kind; retire --schema-path ([#1027](https://github.com/zwrose/superheroes/issues/1027)) ([d675f28](https://github.com/zwrose/superheroes/commit/d675f28e93fbd40650e2af9be9dd159f37a2a24e))
* **superheroes:** emitted seat orders' output contract follows the seat's channel — engine seats emit on stdout, never a landing-path write ([#1043](https://github.com/zwrose/superheroes/issues/1043)) ([eaee0a7](https://github.com/zwrose/superheroes/commit/eaee0a7d51d2ff45835e8541c804188fb03bf95f))
* **superheroes:** empty-object findings members parse as a completed review — close the residual fail-open at the parse boundary ([#1010](https://github.com/zwrose/superheroes/issues/1010)) ([cd3db0c](https://github.com/zwrose/superheroes/commit/cd3db0c129c0ef4fadcad902e03bf26f61ee69b5))
* **superheroes:** owner-authority gate — a `+`-prefixed refspec is a force spelling (asks as force-push) ([#1025](https://github.com/zwrose/superheroes/issues/1025)) ([92d514c](https://github.com/zwrose/superheroes/commit/92d514c81b09c0c98a2dbfcb996046e5ee3411f3))
* **superheroes:** owner-authority gate — state end-of-word once, closing the silent-bypass class ([#1022](https://github.com/zwrose/superheroes/issues/1022)) ([dc6b001](https://github.com/zwrose/superheroes/commit/dc6b0014e7c90eae40870e87e65f57ecdfbd6aae))
* **superheroes:** record-outcome --await-exit accepts up to 1800 s (30 min), sized from the field ([#1048](https://github.com/zwrose/superheroes/issues/1048)) ([236b6cb](https://github.com/zwrose/superheroes/commit/236b6cb340874c389841e70e4788bfb4393b2bbc))
* **superheroes:** resolve a lane's transcript by recorded session id, not inference ([#1029](https://github.com/zwrose/superheroes/issues/1029)) ([9398660](https://github.com/zwrose/superheroes/commit/9398660cd9d9b183e679718c7ed7aa1d3447a3e1))
* **superheroes:** round_driver certification is reachable when the loop converges — last-two-rounds stall breaker, three-choice stall menu with a once-only one-more-round, accept-risk from stalled targets, advance folds run-verify; lens-coverage receipt field ([#1028](https://github.com/zwrose/superheroes/issues/1028)) ([5154a32](https://github.com/zwrose/superheroes/commit/5154a32aa1ae8ba7e6ff7b25c7d8f658305d049a))
* **superheroes:** seat_canary probe --effort is optional so cursor's effort-less config is expressible ([#1019](https://github.com/zwrose/superheroes/issues/1019)) ([60ad237](https://github.com/zwrose/superheroes/commit/60ad2376c4b8a9d1af7bd09108cf8493408cbf57))


### Chores

* **superheroes:** drain the vets-92–105 hygiene collector ([#1005](https://github.com/zwrose/superheroes/issues/1005)) ([#1011](https://github.com/zwrose/superheroes/issues/1011)) ([af7c21f](https://github.com/zwrose/superheroes/commit/af7c21fda25869ccafa041af7b83ceb44f89d9cf))

## [0.27.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.26.0...superheroes-v0.27.0) (2026-08-15)


### Features

* **superheroes:** launcher pre-creates the build worktree and starts the session inside it ([#979](https://github.com/zwrose/superheroes/issues/979)) ([1432aa4](https://github.com/zwrose/superheroes/commit/1432aa480f979187ae5eb1726c6fe6a502fdb5ff))
* **superheroes:** owner-authority allowlist — grantable ref shape for branch-preview workflow dispatches ([#987](https://github.com/zwrose/superheroes/issues/987)) ([879bdf7](https://github.com/zwrose/superheroes/commit/879bdf7a8ba1b8ffc23e02d32b87a22a6ce7c3e7))
* **superheroes:** wave_watch — ledger-driven single-shot wave watcher ([#988](https://github.com/zwrose/superheroes/issues/988)) ([7357fe1](https://github.com/zwrose/superheroes/commit/7357fe175dffa5004a22c18f057429f04f8da90d))


### Bug Fixes

* **superheroes:** dispatch-review result contract — canonical schema, loud rejects, readable clean verdicts, and the demonstrated cause of empty investigated records ([#984](https://github.com/zwrose/superheroes/issues/984)) ([4cc0395](https://github.com/zwrose/superheroes/commit/4cc0395b2e62c2ae654af8e8013840eea553a73c))
* **superheroes:** owner-authority gate classifies gh/git commands with inherited flags ([#997](https://github.com/zwrose/superheroes/issues/997)) ([3883d35](https://github.com/zwrose/superheroes/commit/3883d35cfae3a6f2c4911beef3e872427d356dfd))
* **superheroes:** round-driver certification path — record/submit fence, manifest disclosure, durable-path docs (release re-statement of [#983](https://github.com/zwrose/superheroes/issues/983)) ([#994](https://github.com/zwrose/superheroes/issues/994)) ([404be8f](https://github.com/zwrose/superheroes/commit/404be8f139af0b7fa67f1b1220fcfa3363f0e37c))


### Chores

* **superheroes:** align agent-facing language with writing-for-agents principles ([#998](https://github.com/zwrose/superheroes/issues/998)) ([5beef05](https://github.com/zwrose/superheroes/commit/5beef050e40bb0f350c8582b8fc4f5e941d5d87a))
* **superheroes:** doctrine/consumer batch for 0.27.0 — wave_watch arm-pointer + LEDGERS row, §10.7 sentence, naming gloss, gated-strings as-data restore ([#999](https://github.com/zwrose/superheroes/issues/999)) ([012d617](https://github.com/zwrose/superheroes/commit/012d617bd6ad03aa52cc96898199d0fda076436c))
* **superheroes:** hygiene 9 — commit-graph pin split, four untested guards pinned, lock reason fidelity, de-timing ([#986](https://github.com/zwrose/superheroes/issues/986)) ([2fc0761](https://github.com/zwrose/superheroes/commit/2fc0761012d2a007111908d1f7df85c53aab9bd0))
* **superheroes:** hygiene C — doctrine/prose family ([#753](https://github.com/zwrose/superheroes/issues/753)) ([#980](https://github.com/zwrose/superheroes/issues/980)) ([5ae50ab](https://github.com/zwrose/superheroes/commit/5ae50abe3918b1786dbf89d27f426e68785c0a23))
* **superheroes:** hygiene D — guards-and-validators family, [#699](https://github.com/zwrose/superheroes/issues/699) riders 17, 19-21, 23, 29-31 ([#981](https://github.com/zwrose/superheroes/issues/981)) ([e95f662](https://github.com/zwrose/superheroes/commit/e95f662eb9033d618239fbee8cc1e02158c9cf69))
* **superheroes:** relocate the perceivability list + dispatch-preflight checks to showrunner reference ([#703](https://github.com/zwrose/superheroes/issues/703)) ([#985](https://github.com/zwrose/superheroes/issues/985)) ([985a2b7](https://github.com/zwrose/superheroes/commit/985a2b7f1caeb87730b954f1e434be69fb07901e))

## [0.26.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.25.0...superheroes-v0.26.0) (2026-08-12)


### Features

* **superheroes:** write-path skill step-bodies at pointable reference paths — orders cite, never inline ([#965](https://github.com/zwrose/superheroes/issues/965)) ([92448a1](https://github.com/zwrose/superheroes/commit/92448a1ff685afbbac1437dbffdd4dae3af08ddb))


### Bug Fixes

* **superheroes:** file_lock staleness survives hostname change + kern.boottime jitter ([#964](https://github.com/zwrose/superheroes/issues/964)) ([84e19cf](https://github.com/zwrose/superheroes/commit/84e19cf471137eff0a2d998ed8345ca868e95978))
* **superheroes:** state the write-report contract the runner grades against, and name report loss honestly ([#969](https://github.com/zwrose/superheroes/issues/969)) ([d88f910](https://github.com/zwrose/superheroes/commit/d88f910dcb1484e27bc12b435ebe843df5cd518b))

## [0.25.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.24.0...superheroes-v0.25.0) (2026-08-11)


### Features

* **superheroes:** car 4a — order emission + per-order hash binding + templates as shipped data ([#723](https://github.com/zwrose/superheroes/issues/723)) ([#942](https://github.com/zwrose/superheroes/issues/942)) ([c9bf103](https://github.com/zwrose/superheroes/commit/c9bf103f20b510590ecbeaae3caee9fa8f90a182))
* **superheroes:** car 4b — gate-policy/1 grammar, advance wiring, configure surface, caller contracts ([#723](https://github.com/zwrose/superheroes/issues/723)) ([#943](https://github.com/zwrose/superheroes/issues/943)) ([06ae7c3](https://github.com/zwrose/superheroes/commit/06ae7c3977d7f96fda59ffec0cdb683b85d1d7ad))
* **superheroes:** car 5 — per-phase contracts published, handback gate shipped dark, LEDGERS truth ([#723](https://github.com/zwrose/superheroes/issues/723)) ([#955](https://github.com/zwrose/superheroes/issues/955)) ([ea12306](https://github.com/zwrose/superheroes/commit/ea12306d67cbf57f5fec1994f46cabf8c1936536))
* **superheroes:** compaction checkpoint command + charter-scoped compaction recovery hooks ([#917](https://github.com/zwrose/superheroes/issues/917)) ([23b10f3](https://github.com/zwrose/superheroes/commit/23b10f32c31b041060dab50c802eecb1cd18f01d))
* **superheroes:** launcher batch accounting — record re-handbacks and vet outcomes the terminal counter cannot see ([#878](https://github.com/zwrose/superheroes/issues/878)) ([246be79](https://github.com/zwrose/superheroes/commit/246be79bb40d4d69fdb2edc490d918e8f3449f27))
* **superheroes:** launcher refuses an unslotted parallel launch on a slot-calibrated project ([#913](https://github.com/zwrose/superheroes/issues/913)) ([825c468](https://github.com/zwrose/superheroes/commit/825c468dead1fda52d7174bfa97ac9d25c9db724))
* **superheroes:** owner-calibrated workflow allowlist for the owner-authority gate ([#950](https://github.com/zwrose/superheroes/issues/950)) ([6e5a9fd](https://github.com/zwrose/superheroes/commit/6e5a9fdde8505a5d23fa09c9e9ad2de8ffad2834))
* **superheroes:** pilot framework A1 — contract home: schema, types, probe vocabulary, seed/mint interfaces ([#837](https://github.com/zwrose/superheroes/issues/837)) ([9af98da](https://github.com/zwrose/superheroes/commit/9af98da037169530e16d6d7945d1cc40e887b382))
* **superheroes:** pilot framework A2a — slot lifecycle: identity, generations, provisioning journal, partial-failure report ([#849](https://github.com/zwrose/superheroes/issues/849)) ([4cb84be](https://github.com/zwrose/superheroes/commit/4cb84be134d1dbebf5dd08d2e402eb2bb1165988))
* **superheroes:** pilot framework A2b — reclaim safety: quarantine, sweep, reassignment probe, deletion rules ([#858](https://github.com/zwrose/superheroes/issues/858)) ([0f1c148](https://github.com/zwrose/superheroes/commit/0f1c1480db12a01dad3c57b6441a64b19d370151))
* **superheroes:** pilot framework A3 — target boundary: per-slot binding, policy out of builder reach, observed datastore identity ([#841](https://github.com/zwrose/superheroes/issues/841)) ([c3fc350](https://github.com/zwrose/superheroes/commit/c3fc350dbcdbd9099cfb7a69f284db6f8f3e0295))
* **superheroes:** pilot framework B4 — attended seeding: per-slot owner sign-in, verify-at-seed, no stored credential ([#916](https://github.com/zwrose/superheroes/issues/916)) ([41d28f7](https://github.com/zwrose/superheroes/commit/41d28f76e8e72eec0661c668c637c6a07e268bf7))
* **superheroes:** pilot framework B5 — per-slot app lifecycle: stand-up, readiness, wave teardown, deadline runtime ([#856](https://github.com/zwrose/superheroes/issues/856)) ([65701b0](https://github.com/zwrose/superheroes/commit/65701b06bf427550b5692c17bcb8cc4f5b9ccc41))
* **superheroes:** pilot framework B6 — auth contract exercises: identity probes, margin math, mint client, lapse path ([#852](https://github.com/zwrose/superheroes/issues/852)) ([c22ee25](https://github.com/zwrose/superheroes/commit/c22ee252e54c345a5323b6550286900328ffeedb))
* **superheroes:** pilot framework C10 — per-slot artifact store + headless conformance run ([#923](https://github.com/zwrose/superheroes/issues/923)) ([82098f7](https://github.com/zwrose/superheroes/commit/82098f70458e3e127c3afba2e5ea355e096ca3c4))
* **superheroes:** pilot framework C7 — per-slot browser topology: Playwright provisioning, seed injection, per-generation teardown ([#854](https://github.com/zwrose/superheroes/issues/854)) ([b995d0c](https://github.com/zwrose/superheroes/commit/b995d0c81b02e2a0163b41449c7ad381261510e5))
* **superheroes:** pilot framework C8 — charter integration: advisor provisioning duty, workhorse verify-or-create, ledger grammar ([#906](https://github.com/zwrose/superheroes/issues/906)) ([934c11e](https://github.com/zwrose/superheroes/commit/934c11e64576049974ce7840c829ddc130fcf889))
* **superheroes:** pilot framework C9 — cleanup effect receipt + resurrection/reseed ([#857](https://github.com/zwrose/superheroes/issues/857)) ([9c3d08e](https://github.com/zwrose/superheroes/commit/9c3d08e2d480eb903c12cd49e8b44750268253fe))
* **superheroes:** pilot framework D11a — acceptance matrix + mechanical §14 tripwires ([#925](https://github.com/zwrose/superheroes/issues/925)) ([f2e0c0e](https://github.com/zwrose/superheroes/commit/f2e0c0e2cd63a0a52a0359adf6d885c963a65a1a))
* **superheroes:** review-loop durability — per-seat durable records, advance/record-result/attest ([#723](https://github.com/zwrose/superheroes/issues/723) PR-1) ([#914](https://github.com/zwrose/superheroes/issues/914)) ([c02e7af](https://github.com/zwrose/superheroes/commit/c02e7afedc0011e2cec04883c66a2cc00333e304))
* **superheroes:** round-driver commit protocol — durable intent/parts/completion + replay for multi-artifact writes ([#918](https://github.com/zwrose/superheroes/issues/918)) ([#921](https://github.com/zwrose/superheroes/issues/921)) ([027e33a](https://github.com/zwrose/superheroes/commit/027e33ac75f1e9b6eaabc8ecef2294cf4f4e4fb6))


### Bug Fixes

* **superheroes:** assert_results_only key collision — account names no longer collide with plan-step keys ([#870](https://github.com/zwrose/superheroes/issues/870)) ([1ae4207](https://github.com/zwrose/superheroes/commit/1ae4207bac3c8dc550c76f0ff193693416f9699c))
* **superheroes:** audit target ids are per-location and unique — same-titled findings no longer collapse ([#915](https://github.com/zwrose/superheroes/issues/915)) ([#924](https://github.com/zwrose/superheroes/issues/924)) ([e840479](https://github.com/zwrose/superheroes/commit/e8404798f6104e0da0b1009e111bae58bbf43200))
* **superheroes:** builder-tier config hardening — resolver display form, self-maintaining round-trip guard, engine-pin writer ([#840](https://github.com/zwrose/superheroes/issues/840)) ([544b31c](https://github.com/zwrose/superheroes/commit/544b31cfbccf793ff59f3058e5fba9c4bc1b586b))
* **superheroes:** calibration_resolve refuses an unresolvable --root loudly instead of reporting a confident "none" ([#880](https://github.com/zwrose/superheroes/issues/880)) ([d61dbfd](https://github.com/zwrose/superheroes/commit/d61dbfd8cf7e906596d7da33683ba458c3c22743))
* **superheroes:** cleanup source binding refuses a receipt when any argv-tail path cannot be content-digested ([#868](https://github.com/zwrose/superheroes/issues/868)) ([900fbda](https://github.com/zwrose/superheroes/commit/900fbda38423c49c34e357efcab1eda766db6420))
* **superheroes:** cursor write-dispatch — diagnose the dead report channel and add declared-item delivery verification ([#951](https://github.com/zwrose/superheroes/issues/951)) ([77558ed](https://github.com/zwrose/superheroes/commit/77558edb2b303d0eeac05c654da7848585fe19c4))
* **superheroes:** end_effect verifies the effect's origin — close the silent wrong-kind/same-slot journal hole ([#892](https://github.com/zwrose/superheroes/issues/892)) ([abca0b5](https://github.com/zwrose/superheroes/commit/abca0b51dc41581acb2204b35b881a5cb0c4cdc4))
* **superheroes:** FR-8 document-review confirmation rule fires in production ([#890](https://github.com/zwrose/superheroes/issues/890)) ([2af20a5](https://github.com/zwrose/superheroes/commit/2af20a56619caae6106449caed3b95f265476a95))
* **superheroes:** independent dispatches batch — concurrent shape on three surfaces, invariant pinned ([#956](https://github.com/zwrose/superheroes/issues/956)) ([a736714](https://github.com/zwrose/superheroes/commit/a736714f14129b5360ada7b07f1da6e7d5f7ab2c))
* **superheroes:** pilot_appctl.stop() reaps before its kill loops — no more 20s burned per stop ([#876](https://github.com/zwrose/superheroes/issues/876)) ([5825467](https://github.com/zwrose/superheroes/commit/582546700d0964ea18418dde02603c30206dd007))
* **superheroes:** PR-body skeleton emits the advisor-vet slot marker + charter specifies the owner-half register ([#900](https://github.com/zwrose/superheroes/issues/900)) ([8093041](https://github.com/zwrose/superheroes/commit/8093041b1f23a128a075d2aa47b5c4e5629c427c))
* **superheroes:** refuse out-of-range engine_dispatch --max-wait; reclaim run.lock from a confirmed-dead holder ([#869](https://github.com/zwrose/superheroes/issues/869)) ([8cff857](https://github.com/zwrose/superheroes/commit/8cff857ff9b9f30811925e37ea8f67517a7c3a2a))
* **superheroes:** round_driver panel submit refuses a mis-keyed seats artifact ([#877](https://github.com/zwrose/superheroes/issues/877)) ([30cfd50](https://github.com/zwrose/superheroes/commit/30cfd50d6ff8f11973fdc91d51138aa869cbecab))
* **superheroes:** round_driver refuses malformed verify/audit submit artifacts instead of halting the loop ([#899](https://github.com/zwrose/superheroes/issues/899)) ([1f50c2a](https://github.com/zwrose/superheroes/commit/1f50c2a5a2eab7ca1f3736651b45756a633f6210))
* **superheroes:** SAFETY_MACHINERY covers the owner-named-risk guards and their hook wrappers ([#851](https://github.com/zwrose/superheroes/issues/851)) ([63398aa](https://github.com/zwrose/superheroes/commit/63398aacbde9a15a05c38c32a900cf4aea7553e8))
* **superheroes:** stable parametrize IDs in test_pilot_malformed_input — repr(object()) embedded a per-process address ([#898](https://github.com/zwrose/superheroes/issues/898)) ([266ebce](https://github.com/zwrose/superheroes/commit/266ebce4f418f772651a2ebf94ff177158bf4ed5))
* **superheroes:** worktree-guard refusal message hints at the prose-mention case ([#875](https://github.com/zwrose/superheroes/issues/875)) ([ae99a18](https://github.com/zwrose/superheroes/commit/ae99a181d425a86d801ec963d5fca32375b6cd86))
* **superheroes:** write-dispatch report salvage — recover the implementer's report from the raw stream ([#839](https://github.com/zwrose/superheroes/issues/839)) ([0a5fe48](https://github.com/zwrose/superheroes/commit/0a5fe48dd40913785d7103616230b3a92e6bdfe4))


### Chores

* **superheroes:** audit cleanup — dead modules, stale refs, vestigial tail ([#838](https://github.com/zwrose/superheroes/issues/838)) ([04c9375](https://github.com/zwrose/superheroes/commit/04c937526ac6472726309542b74189128650b46c))
* **superheroes:** config-knobs sweep — retire five dead knobs, document the guardian-config fence ([#881](https://github.com/zwrose/superheroes/issues/881)) ([1e90dc7](https://github.com/zwrose/superheroes/commit/1e90dc79b144bfd6fdac59573e7f4660b1e8c088))
* **superheroes:** pilot hygiene batch — conftest env pinning, bounded-runner extraction, vocabulary single-homing, contract ToC + LEDGERS row repairs ([#879](https://github.com/zwrose/superheroes/issues/879)) ([16d39ad](https://github.com/zwrose/superheroes/commit/16d39ad2a6e001bf26fb067a454baf6c51ec60e3))
* **superheroes:** remove provision_server's legacy non-pre-spawn path — zero live callers ([#874](https://github.com/zwrose/superheroes/issues/874)) ([b441fef](https://github.com/zwrose/superheroes/commit/b441fef5c92a8147d2c930a11909f4d58da594ef))

## [0.24.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.23.0...superheroes-v0.24.0) (2026-08-02)


### Features

* **superheroes:** builder-dispatch model tier — opus default in loaded surfaces, owner knob, launcher pin ([#755](https://github.com/zwrose/superheroes/issues/755)) ([#805](https://github.com/zwrose/superheroes/issues/805)) ([b503c9c](https://github.com/zwrose/superheroes/commit/b503c9cbe1c4cef518d625b0a5bd675fc9240c83))
* **superheroes:** forfeit observability — per-attempt telemetry, attribution ledger, forfeit-with-engaged-artifact + verified salvage valve ([#804](https://github.com/zwrose/superheroes/issues/804)) ([87ebf63](https://github.com/zwrose/superheroes/commit/87ebf63a73c454fdbc859a900f7ef00988f5fbd1))
* **superheroes:** launch-shape mechanization — the ledger's grammar has one authority ([#656](https://github.com/zwrose/superheroes/issues/656)) ([#758](https://github.com/zwrose/superheroes/issues/758)) ([e4ea239](https://github.com/zwrose/superheroes/commit/e4ea239d7cd1473dfcfd12a5a0879c09481c4cd6))
* **superheroes:** recovery doctrine into plugin surfaces — adopt-never-resume, unpushed-work sweep, transcript pinning ([#775](https://github.com/zwrose/superheroes/issues/775)) ([#788](https://github.com/zwrose/superheroes/issues/788)) ([ca4fbfc](https://github.com/zwrose/superheroes/commit/ca4fbfcf067149546f92304c3e73a601e9010987))
* **superheroes:** semantic liveness signal for headless builds (advisor-consumed heartbeat) ([#657](https://github.com/zwrose/superheroes/issues/657)) ([#791](https://github.com/zwrose/superheroes/issues/791)) ([16f2931](https://github.com/zwrose/superheroes/commit/16f293179bfcebf1f3f0e3024f2cfe72fa4e8501))


### Bug Fixes

* **superheroes:** close the file_lock crash window — one guarded reclaimer, no unreclaimable locks ([#733](https://github.com/zwrose/superheroes/issues/733)) ([#759](https://github.com/zwrose/superheroes/issues/759)) ([c27e642](https://github.com/zwrose/superheroes/commit/c27e6427754401b515d782eb1b3ea05fd7b83e0b))
* **superheroes:** findings delivery contract is channel-keyed at its source — review-base.md ordered a write the review sandbox forbids ([#776](https://github.com/zwrose/superheroes/issues/776)) ([#783](https://github.com/zwrose/superheroes/issues/783)) ([8db94c2](https://github.com/zwrose/superheroes/commit/8db94c230d16332aaf3ab22bccbcb2bdccebcd12))
* **superheroes:** hygiene B — config-surface family, riders 7/18/25-27 ([#752](https://github.com/zwrose/superheroes/issues/752)) ([#778](https://github.com/zwrose/superheroes/issues/778)) ([3d85c74](https://github.com/zwrose/superheroes/commit/3d85c7408fa407e3b89d82bf21693e592757647f))
* **superheroes:** lean the workhorse/showrunner charters — conflict-pass + relocation, no rule loss ([#801](https://github.com/zwrose/superheroes/issues/801)) ([9d7f001](https://github.com/zwrose/superheroes/commit/9d7f00129406c44fa6f5861f5d4c50fe91aac8c0))
* **superheroes:** liveness probe dispatches through the hardened path — no inherited stdin, no positional prompt ([#745](https://github.com/zwrose/superheroes/issues/745)) ([aa3a5ae](https://github.com/zwrose/superheroes/commit/aa3a5ae1eba5db1a38f64689a6961300fed54f5d))
* **superheroes:** pin the codex dispatch fast-exit trigger — transport diagnosis, real telemetry, pre-spawn schema refusal ([#746](https://github.com/zwrose/superheroes/issues/746)) ([625c898](https://github.com/zwrose/superheroes/commit/625c8980a97e30a9ae90bf3b049004eac48f87bf))
* **superheroes:** resolve the review-diff merge-base outside the repository's git directory ([#748](https://github.com/zwrose/superheroes/issues/748)) ([#761](https://github.com/zwrose/superheroes/issues/761)) ([93ac9c5](https://github.com/zwrose/superheroes/commit/93ac9c55f45e70a9686f1701c3ed2e634c62233d))
* **superheroes:** review-code auto-fix branch guard accepts adopted builds ([#769](https://github.com/zwrose/superheroes/issues/769)) ([#780](https://github.com/zwrose/superheroes/issues/780)) ([4a78de1](https://github.com/zwrose/superheroes/commit/4a78de116e46dc1d2566b4ec848a88e03707114a))
* **superheroes:** six sibling _repo_root copies + get_gitdir fall open on a broken repo — one fail-closed chokepoint ([#742](https://github.com/zwrose/superheroes/issues/742)) ([#760](https://github.com/zwrose/superheroes/issues/760)) ([e5932e1](https://github.com/zwrose/superheroes/commit/e5932e165759c0f3850d39e7d0e589c1845fb1ae))
* **superheroes:** workhorse preserves advisor-authored PR-body content verbatim; retire the LEDGERS residual ([#734](https://github.com/zwrose/superheroes/issues/734)) ([#779](https://github.com/zwrose/superheroes/issues/779)) ([07d05c8](https://github.com/zwrose/superheroes/commit/07d05c8857294088f72d28a62c53737fbf400919))
* **superheroes:** worktree guard — refuse destructive git discards on dirty trees ([#682](https://github.com/zwrose/superheroes/issues/682)) ([#756](https://github.com/zwrose/superheroes/issues/756)) ([f8faa45](https://github.com/zwrose/superheroes/commit/f8faa452f787d9788fe44684b92bd24024c3d09e))


### Chores

* **superheroes:** cursor implementer order template — targeted verify, short structured returns, forfeit recovery ([#713](https://github.com/zwrose/superheroes/issues/713)) ([#743](https://github.com/zwrose/superheroes/issues/743)) ([62833de](https://github.com/zwrose/superheroes/commit/62833de464e1683a36cdb3a7268418289febbf9b))
* **superheroes:** every new detector ships a recorded bite-proof ([#765](https://github.com/zwrose/superheroes/issues/765)) ([#799](https://github.com/zwrose/superheroes/issues/799)) ([4c3cf49](https://github.com/zwrose/superheroes/commit/4c3cf4972792f3200cf08db972e516a5ed1bd879))
* **superheroes:** implementer contract — one open reporting obligation + a total precedence ladder ([#750](https://github.com/zwrose/superheroes/issues/750)) ([#757](https://github.com/zwrose/superheroes/issues/757)) ([ab45ce8](https://github.com/zwrose/superheroes/commit/ab45ce88f295b595026f3b93c3f194cddb21e7d8))
* **superheroes:** review-code body diet — 508 → 363 lines, ceiling 515 → 400 ([#646](https://github.com/zwrose/superheroes/issues/646)) ([#802](https://github.com/zwrose/superheroes/issues/802)) ([6bab310](https://github.com/zwrose/superheroes/commit/6bab31099d13c056b7f9b630c2f0ff42fea2737d))

## [0.23.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.22.0...superheroes-v0.23.0) (2026-07-31)


### ⚠ BREAKING CHANGES

* **superheroes:** remove migrate_on_read — the legacy-profile migration path is deleted, replaced by a named refusal ([#724](https://github.com/zwrose/superheroes/issues/724)) (#730)

### Features

* **superheroes:** orchestration doctrine — LEDGERS §4 + covenant merge-line repair + R1–R5 charter text ([#697](https://github.com/zwrose/superheroes/issues/697)) ([4f1b962](https://github.com/zwrose/superheroes/commit/4f1b96284dacce4945376938b5f4df59e484f107))
* **superheroes:** PR-body doctrine — owner half + build record, show-it wayfinding, omission floor ([#661](https://github.com/zwrose/superheroes/issues/661) ratified) ([#715](https://github.com/zwrose/superheroes/issues/715)) ([1925eb5](https://github.com/zwrose/superheroes/commit/1925eb5f811025c2c20ae4ad93926a5bdcbaf9bd))
* **superheroes:** remove migrate_on_read — the legacy-profile migration path is deleted, replaced by a named refusal ([#724](https://github.com/zwrose/superheroes/issues/724)) ([#730](https://github.com/zwrose/superheroes/issues/730)) ([c115e8a](https://github.com/zwrose/superheroes/commit/c115e8a3d04fe0bb1de14c84a28ae16b3e05c94d))
* **superheroes:** supervised dispatch — write verb, durable journaling, reviewer retrofit (release re-statement of [#726](https://github.com/zwrose/superheroes/issues/726)) ([#740](https://github.com/zwrose/superheroes/issues/740)) ([4fe4d89](https://github.com/zwrose/superheroes/commit/4fe4d89ffb12323d09062c8d98d3ce36d3166ec6))
* **superheroes:** the check-runner seat + "a review seat never changes the repository, and never claims a run it did not make" ([#719](https://github.com/zwrose/superheroes/issues/719)) ([#731](https://github.com/zwrose/superheroes/issues/731)) ([da90558](https://github.com/zwrose/superheroes/commit/da90558ea778b0ebb41f0c701863130f67f59614))
* **superheroes:** three-lane build doctrine (full/light/micro) — review-discipline + charters, micro hard-line named ([#709](https://github.com/zwrose/superheroes/issues/709)) ([4e1f0bf](https://github.com/zwrose/superheroes/commit/4e1f0bf20e0f14f31de58626ec0d58ca03d9f6da))
* **superheroes:** vet-receipt doctrine — spine + triggered fields, owner-half verdict write, collector reconciliation ([#672](https://github.com/zwrose/superheroes/issues/672) ratified) ([#729](https://github.com/zwrose/superheroes/issues/729)) ([ed29199](https://github.com/zwrose/superheroes/commit/ed29199ffdeaee00796d540b82ae6bf1b8a74ba7))


### Bug Fixes

* **superheroes:** charter hygiene 8 part B — config-surface fall-opens become named refusals ([#699](https://github.com/zwrose/superheroes/issues/699) riders 7-12) [PARKED — rework tripwire fired] ([#732](https://github.com/zwrose/superheroes/issues/732)) ([2d197b7](https://github.com/zwrose/superheroes/commit/2d197b785e73397dbb305d80954d1c9450591a08))
* **superheroes:** config gates fail closed on an unreadable core.md — one (prefs, status) accessor ([#701](https://github.com/zwrose/superheroes/issues/701)) ([6249bbf](https://github.com/zwrose/superheroes/commit/6249bbf01eefc1341848ceef05ac67f4f5854b02))
* **superheroes:** seat_map verify() violations drive the certification shape — per-seat excusal evidence ([#680](https://github.com/zwrose/superheroes/issues/680)) ([#700](https://github.com/zwrose/superheroes/issues/700)) ([e7006ec](https://github.com/zwrose/superheroes/commit/e7006ecbc34cc73b243ad3b8285f50c117d918a7))
* **superheroes:** test-pilot execution calibration teeth — accessible-name selection, pointer events, aria-disabled, N/N procedure-suspicion ([#728](https://github.com/zwrose/superheroes/issues/728)) ([c48b5f6](https://github.com/zwrose/superheroes/commit/c48b5f6c6806ea72f8c18bd702d322a84079130f))


### Chores

* release re-statement of [#726](https://github.com/zwrose/superheroes/issues/726) and [#716](https://github.com/zwrose/superheroes/issues/716) — two commits the release-please parser silently dropped from 0.23.0 ([#739](https://github.com/zwrose/superheroes/issues/739)) ([868dce5](https://github.com/zwrose/superheroes/commit/868dce5b978a729348f7c72b4f506f6128213d71))
* **superheroes:** charter hygiene 7 — four riders ([#685](https://github.com/zwrose/superheroes/issues/685)) ([#698](https://github.com/zwrose/superheroes/issues/698)) ([e2419ec](https://github.com/zwrose/superheroes/commit/e2419ec142c1183f5dde441f53339cb5cce0e652))
* **superheroes:** charter hygiene 8 — part A of [#699](https://github.com/zwrose/superheroes/issues/699), riders 1-6 and 13-15 (release re-statement of [#716](https://github.com/zwrose/superheroes/issues/716)) ([#741](https://github.com/zwrose/superheroes/issues/741)) ([6743317](https://github.com/zwrose/superheroes/commit/67433175164f49ffbdc5b3ce89dab752a61fd9e5))
* **superheroes:** extend the boundary sync guard to the named cross-lane invariants ([#721](https://github.com/zwrose/superheroes/issues/721)) ([#727](https://github.com/zwrose/superheroes/issues/727)) ([62f8855](https://github.com/zwrose/superheroes/commit/62f88552fff5fd82976a0f2f754aaafcb7707660))
* **superheroes:** PHILOSOPHY amendment — approval/execution distinction (owner-ratified) + covenant note removal + LEDGERS R3 resolution ([#708](https://github.com/zwrose/superheroes/issues/708)) ([0d918cf](https://github.com/zwrose/superheroes/commit/0d918cfca0f43ec0ee2955ff1922936ac7402338))
* **superheroes:** retire the orphaned pr-body model tier role ([#692](https://github.com/zwrose/superheroes/issues/692)) ([#696](https://github.com/zwrose/superheroes/issues/696)) ([721ca00](https://github.com/zwrose/superheroes/commit/721ca00a8a206e0ceb008c0f2405c894d85d0617))

## [0.22.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.21.2...superheroes-v0.22.0) (2026-07-27)


### ⚠ BREAKING CHANGES

* **superheroes:** Claude 5 model refresh + cursor first-party family merge (release re-statement of #653) ([#673](https://github.com/zwrose/superheroes/issues/673))

### Features

* **superheroes:** Claude 5 model refresh + cursor first-party family merge (release re-statement of [#653](https://github.com/zwrose/superheroes/issues/653)) ([#673](https://github.com/zwrose/superheroes/issues/673)) ([9f73450](https://github.com/zwrose/superheroes/commit/9f7345072a357cccfca71ad8ef1e744963ca9fe5))
* **superheroes:** cursor CLI is first-party-only; sunset the fable-on-external fall-open ([#650](https://github.com/zwrose/superheroes/issues/650)) ([#675](https://github.com/zwrose/superheroes/issues/675)) ([00f730f](https://github.com/zwrose/superheroes/commit/00f730f76194bc880af6b8bef99a62b91d4fab0b))
* **superheroes:** maker family barred from every panel seat — disclosed same-family degradation only when no alternative family is live ([#670](https://github.com/zwrose/superheroes/issues/670)) ([#679](https://github.com/zwrose/superheroes/issues/679)) ([9b26f25](https://github.com/zwrose/superheroes/commit/9b26f250121d01a329d7fa4defb7aac70af56a7e))
* **superheroes:** review base guard as machinery — round_driver enforces resolve-to-commit + non-empty diff; fork mismatch fails loud ([#648](https://github.com/zwrose/superheroes/issues/648)) ([#667](https://github.com/zwrose/superheroes/issues/667)) ([ae6ebbe](https://github.com/zwrose/superheroes/commit/ae6ebbe4cb4dbc2e5b1f2d00ae14879e8b6788c4))
* **superheroes:** review-trust cluster — pinned read seats, an investigation floor, and a standing control probe ([#665](https://github.com/zwrose/superheroes/issues/665), [#666](https://github.com/zwrose/superheroes/issues/666), [#668](https://github.com/zwrose/superheroes/issues/668)) ([#683](https://github.com/zwrose/superheroes/issues/683)) ([abcbcf0](https://github.com/zwrose/superheroes/commit/abcbcf032ed2dd74d9c17e24a7000440640e16f2))
* **superheroes:** sanitized view for external review seats — the reviewed repo can neither steer nor hide from its own reviewer ([#684](https://github.com/zwrose/superheroes/issues/684)) ([#688](https://github.com/zwrose/superheroes/issues/688)) ([e2bc300](https://github.com/zwrose/superheroes/commit/e2bc300451bc613d3d7a2790db3653b48d30dcc2))


### Chores

* **superheroes:** charter hygiene 5 — eight mechanical riders ([#638](https://github.com/zwrose/superheroes/issues/638)) ([#663](https://github.com/zwrose/superheroes/issues/663)) ([a0b32e9](https://github.com/zwrose/superheroes/commit/a0b32e96cfede2f91eb626affdf16a53b9a37c09))
* **superheroes:** charter hygiene 6 — eight riders ([#652](https://github.com/zwrose/superheroes/issues/652)) ([#686](https://github.com/zwrose/superheroes/issues/686)) ([9d4f107](https://github.com/zwrose/superheroes/commit/9d4f107b9b7c1cbe2550534f7208eeb276c964ab))

## [0.21.2](https://github.com/zwrose/superheroes/compare/superheroes-v0.21.1...superheroes-v0.21.2) (2026-07-26)


### Bug Fixes

* **superheroes:** guardian duplication lens — jscpd input via config file, replacing the 100KB argv ceiling ([#644](https://github.com/zwrose/superheroes/issues/644)) ([b0290fd](https://github.com/zwrose/superheroes/commit/b0290fd7b396e4dbb406ea78e0547d1d03effb10))
* **superheroes:** pin review-code's diff base to a fetched remote commit ([#637](https://github.com/zwrose/superheroes/issues/637)) ([#641](https://github.com/zwrose/superheroes/issues/641)) ([5faab2f](https://github.com/zwrose/superheroes/commit/5faab2f71c137c3371b189b88cddf7d328093573))
* **superheroes:** source dispatch-calibration model columns from the registry ([#642](https://github.com/zwrose/superheroes/issues/642)) ([0dccb4f](https://github.com/zwrose/superheroes/commit/0dccb4f464c169d7efd52d0745ffaa0d0a5590bd))
* **superheroes:** unify the dispatch model vocabulary — round-tripping tokens, honored pins, named refusals ([#636](https://github.com/zwrose/superheroes/issues/636)) ([#643](https://github.com/zwrose/superheroes/issues/643)) ([bf8c194](https://github.com/zwrose/superheroes/commit/bf8c194581ca795d5cd923178a178667abd4c9bf))

## [0.21.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.21.0...superheroes-v0.21.1) (2026-07-25)


### Bug Fixes

* **superheroes:** slim the SessionStart bootstrap to its unique payload + harness-dependency tripwire ([#631](https://github.com/zwrose/superheroes/issues/631)) ([c9c5f97](https://github.com/zwrose/superheroes/commit/c9c5f974488402b24bb2a9858b49c5bb8d516b4f))


### Chores

* **superheroes:** charter context-fit pass ([#630](https://github.com/zwrose/superheroes/issues/630)) — prune, mechanics relocation, await-widening, host-precedence note, LEDGERS records ([#633](https://github.com/zwrose/superheroes/issues/633)) ([47becd3](https://github.com/zwrose/superheroes/commit/47becd3c946be22a707035e8a29eaa03d6a0e538))
* **superheroes:** charter hygiene 4 — riders 1,3,4,5,6 ([#620](https://github.com/zwrose/superheroes/issues/620)) ([#634](https://github.com/zwrose/superheroes/issues/634)) ([3958c7f](https://github.com/zwrose/superheroes/commit/3958c7f201fd435ce638432cb26bc41737e4d6c5))

## [0.21.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.20.0...superheroes-v0.21.0) (2026-07-24)


### Features

* **superheroes:** coarsen transient identity markers out of the deps drift key ([#613](https://github.com/zwrose/superheroes/issues/613)) ([#619](https://github.com/zwrose/superheroes/issues/619)) ([d208240](https://github.com/zwrose/superheroes/commit/d2082401bdb8d5f62f86601e740e54593e812844))
* **superheroes:** loud fall-open by machinery — fell-open dispatch provenance ([#563](https://github.com/zwrose/superheroes/issues/563) PR C) ([#612](https://github.com/zwrose/superheroes/issues/612)) ([78aea6a](https://github.com/zwrose/superheroes/commit/78aea6af5cb2022961e737b0403e29e8f4746b79))
* **superheroes:** owner per-seat pin config surface — enginePreferences.seatPins feeds seat_map --pins ([#607](https://github.com/zwrose/superheroes/issues/607)) ([#617](https://github.com/zwrose/superheroes/issues/617)) ([17ae7b6](https://github.com/zwrose/superheroes/commit/17ae7b6e40b6f8bf0c623dcf29d999e8976a7e99))
* **superheroes:** panel composition v2 — per-seat engines, seat map, vendor preflight, loud pins ([#510](https://github.com/zwrose/superheroes/issues/510)) ([#603](https://github.com/zwrose/superheroes/issues/603)) ([ed20551](https://github.com/zwrose/superheroes/commit/ed205514d04919b6fb69051c96fff4643991f5bb))
* **superheroes:** reviewer-scoped engine dispatch runner — auto-retry + liveness ([#563](https://github.com/zwrose/superheroes/issues/563) PR B) ([#606](https://github.com/zwrose/superheroes/issues/606)) ([6b2bd5b](https://github.com/zwrose/superheroes/commit/6b2bd5b27adcf097817bbeb7bf0c90598f1b5d4a))
* **superheroes:** seat-map preflight economics — gate to panel paths, TTL liveness cache, pin-reachable probes ([#610](https://github.com/zwrose/superheroes/issues/610)) ([#622](https://github.com/zwrose/superheroes/issues/622)) ([3d8d0a3](https://github.com/zwrose/superheroes/commit/3d8d0a344869c20582228bb40edc27e0ffedde62))
* **superheroes:** workhorse dispatch-path model validation — consume the [#510](https://github.com/zwrose/superheroes/issues/510) registry allowlists ([#600](https://github.com/zwrose/superheroes/issues/600)) ([#611](https://github.com/zwrose/superheroes/issues/611)) ([02a0fcc](https://github.com/zwrose/superheroes/commit/02a0fcc8840e170bc079b04bb2923936b936f4d7))


### Bug Fixes

* **superheroes:** codex reviewer-seat reliability PR A — parse-result bounds, empty-prompt guard, dispatch docs ([#563](https://github.com/zwrose/superheroes/issues/563)) ([#602](https://github.com/zwrose/superheroes/issues/602)) ([c859d82](https://github.com/zwrose/superheroes/commit/c859d826a569555a55c1c1694fd9e191d6d2de13))
* **superheroes:** round_driver --fixer-vendor degrade on unknown fixer + pin engine_dispatch.py ([#608](https://github.com/zwrose/superheroes/issues/608)) ([#621](https://github.com/zwrose/superheroes/issues/621)) ([163b677](https://github.com/zwrose/superheroes/commit/163b6778a6ddc9e2de334e6925d451703ac9b92e))


### Chores

* **superheroes:** guardian collect/classify status-seam cleanup ([#567](https://github.com/zwrose/superheroes/issues/567) items 4, 10) ([#605](https://github.com/zwrose/superheroes/issues/605)) ([c734fbc](https://github.com/zwrose/superheroes/commit/c734fbcc8d89c6afb42237d60b8f95fd3e713514))

## [0.20.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.19.0...superheroes-v0.20.0) (2026-07-23)


### Features

* **superheroes:** guardian inaugural-baseline validation — validate the quiet before it fossilizes ([#574](https://github.com/zwrose/superheroes/issues/574)) ([#593](https://github.com/zwrose/superheroes/issues/593)) ([c1ceb49](https://github.com/zwrose/superheroes/commit/c1ceb49ce4f6c303c3ffc5eb31e9ef51967283d3))
* **superheroes:** rated Python audit — lockfile + transitive coverage (poetry/uv/Pipfile) ([#582](https://github.com/zwrose/superheroes/issues/582)) ([#596](https://github.com/zwrose/superheroes/issues/596)) ([3c8595e](https://github.com/zwrose/superheroes/commit/3c8595eeb5ed7e18f917b2a8c14b020b781129a8))
* **superheroes:** vitals gap identity — key comparability on ecosystem+part+cause code ([#585](https://github.com/zwrose/superheroes/issues/585)) ([#590](https://github.com/zwrose/superheroes/issues/590)) ([01d71e3](https://github.com/zwrose/superheroes/commit/01d71e32e434c9ffceeb3076ec127668cd36a26a))


### Bug Fixes

* **superheroes:** coupling lens — plugin-pinned TypeScript for dependency-cruiser + real-module path normalization ([#575](https://github.com/zwrose/superheroes/issues/575)) ([#595](https://github.com/zwrose/superheroes/issues/595)) ([e4a76ab](https://github.com/zwrose/superheroes/commit/e4a76ab4758d042e3208a3e80aef662cc9dbb289))
* **superheroes:** guardian stack-tags — unknown vocabulary is unverifiable, never mismatched; learn framework tags ([#588](https://github.com/zwrose/superheroes/issues/588)) ([dd0b2aa](https://github.com/zwrose/superheroes/commit/dd0b2aac5087ce62973faab5252df9e8fb5531b1))


### Chores

* **superheroes:** charter hygiene 2 — advisor follow-up-disposition duty; terminal-forfeit-only reviewer fallback; headless-dispatch discipline; [#591](https://github.com/zwrose/superheroes/issues/591) hygiene bundle ([#594](https://github.com/zwrose/superheroes/issues/594)) ([9bd89a5](https://github.com/zwrose/superheroes/commit/9bd89a5c177497edb11847535820d8859218c3c4))
* **superheroes:** workhorse field hardening — preflight write probe, work-order authoring rules, receipt-integrity contract lines ([#591](https://github.com/zwrose/superheroes/issues/591)) ([c4a2054](https://github.com/zwrose/superheroes/commit/c4a2054fb7b23c283c689845e3194d1a5852c3d1))

## [0.19.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.18.0...superheroes-v0.19.0) (2026-07-23)


### Features

* **superheroes:** rated Python advisory source (OSV) — critical-vuln red line fires for Python ([#581](https://github.com/zwrose/superheroes/issues/581)) ([7dd0ef0](https://github.com/zwrose/superheroes/commit/7dd0ef0d7248d950393836937e60f9f1b8c9d83f))


### Bug Fixes

* **superheroes:** canonical string dimension — list-valued dimension crashed _settle_delta ([#583](https://github.com/zwrose/superheroes/issues/583)) ([#586](https://github.com/zwrose/superheroes/issues/586)) ([702d9a1](https://github.com/zwrose/superheroes/commit/702d9a1a0229518b48eb8fa25c82f02dbffbc997))


### Chores

* **superheroes:** charter hygiene bundle — eight ratified conventions into workhorse + showrunner ([#573](https://github.com/zwrose/superheroes/issues/573)) ([8b2078b](https://github.com/zwrose/superheroes/commit/8b2078bd26c4ae10bda3baf32ec3a788f6f8e39e))

## [0.18.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.17.0...superheroes-v0.18.0) (2026-07-22)


### Features

* **superheroes:** delta rounds, one-entrypoint round driver, audit-keyed breaker, stall menu ([#507](https://github.com/zwrose/superheroes/issues/507)) ([#555](https://github.com/zwrose/superheroes/issues/555)) ([d679db5](https://github.com/zwrose/superheroes/commit/d679db58262b47856addc593d4eac21aa333baca))
* **superheroes:** guardian collection-honesty seam — one collect-status design, degradation hardening, per-collector conformance harness ([#558](https://github.com/zwrose/superheroes/issues/558)) ([#560](https://github.com/zwrose/superheroes/issues/560)) ([9bf1042](https://github.com/zwrose/superheroes/commit/9bf1042c58c67a1e5b61432b196d71255a98b1c8))
* **superheroes:** guardian core — sweep shell, lens contract, drift-over-baseline, report writer ([#535](https://github.com/zwrose/superheroes/issues/535)) ([#545](https://github.com/zwrose/superheroes/issues/545)) ([e83618f](https://github.com/zwrose/superheroes/commit/e83618f693bd7989293579d72708405cc74daeed))
* **superheroes:** guardian coupling lens — dependency-cruiser/import-linter data-gatherer, high findings bar ([#538](https://github.com/zwrose/superheroes/issues/538)) ([#548](https://github.com/zwrose/superheroes/issues/548)) ([5ebe07a](https://github.com/zwrose/superheroes/commit/5ebe07a14d5bf19c0b3ddc25bc4f054476564860))
* **superheroes:** guardian invocation-safety seam — shared collector-invocation guard ([#557](https://github.com/zwrose/superheroes/issues/557)) ([#559](https://github.com/zwrose/superheroes/issues/559)) ([cd65fe4](https://github.com/zwrose/superheroes/commit/cd65fe485af7aa7dd87c52b3d20f5d444d8d6b73))
* **superheroes:** guardian lenses A — duplication drift (jscpd) + complexity×churn hotspots (size-normalized) ([#536](https://github.com/zwrose/superheroes/issues/536)) ([#553](https://github.com/zwrose/superheroes/issues/553)) ([6f5f1b2](https://github.com/zwrose/superheroes/commit/6f5f1b2c9a4fe3ea6512c8bbc2ce9fb1a3c14c03))
* **superheroes:** guardian lenses B — dependency freshness, doc freshness, dead code ([#537](https://github.com/zwrose/superheroes/issues/537)) ([#552](https://github.com/zwrose/superheroes/issues/552)) ([f23800b](https://github.com/zwrose/superheroes/commit/f23800b1538b0b581435fdead416ae153b7cd717))
* **superheroes:** guardian memory — dispositions ledger, report card, storage, vitals ([#539](https://github.com/zwrose/superheroes/issues/539)) ([#556](https://github.com/zwrose/superheroes/issues/556)) ([f30b801](https://github.com/zwrose/superheroes/commit/f30b80147085a97edf3558bbc5dc9ddef28173b3))
* **superheroes:** high-noise review-eval fixture — near-miss traps, FP-rate instrument ([#546](https://github.com/zwrose/superheroes/issues/546)) ([#554](https://github.com/zwrose/superheroes/issues/554)) ([c896f6a](https://github.com/zwrose/superheroes/commit/c896f6a5e7f3a9c0ccfba143f937ee0af0645f8f))
* **superheroes:** implementer-escalation policy — demonstrated-fragility, ladder-first, per-order maker-family accounting ([#547](https://github.com/zwrose/superheroes/issues/547)) ([#550](https://github.com/zwrose/superheroes/issues/550)) ([a975f3e](https://github.com/zwrose/superheroes/commit/a975f3e51b6da2a29586c8aec6edf9e13b27ebbd))
* **superheroes:** per-finding verification — 3-state verdicts, location-grouped, repo-grounded ([#506](https://github.com/zwrose/superheroes/issues/506)) ([#543](https://github.com/zwrose/superheroes/issues/543)) ([75a0c46](https://github.com/zwrose/superheroes/commit/75a0c46022269505a1a3d45bd1a5d4a21b93317c))


### Bug Fixes

* **superheroes:** confine guardian duplication census to git-tracked files ([#564](https://github.com/zwrose/superheroes/issues/564)) ([#565](https://github.com/zwrose/superheroes/issues/565)) ([75bb9bf](https://github.com/zwrose/superheroes/commit/75bb9bfd5fcf64295883a1a6e5ceec1e94a0f5d7))
* **superheroes:** guardian seam composition — run_tool production path routes through invoke hardening ([#561](https://github.com/zwrose/superheroes/issues/561)) ([#562](https://github.com/zwrose/superheroes/issues/562)) ([534da5d](https://github.com/zwrose/superheroes/commit/534da5d24a2e8560f6c8b39a05bed4f145c8a127))
* **superheroes:** reconcile JS/Python reviewer-retry-count asymmetry in the parity twins ([#542](https://github.com/zwrose/superheroes/issues/542)) ([cd7833d](https://github.com/zwrose/superheroes/commit/cd7833dbd5ffe2be6de66716a2187906b6ef33a9))

## [0.17.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.16.0...superheroes-v0.17.0) (2026-07-21)


### Features

* **superheroes:** doc lens recast — six doc-native review-spec lenses, roster guard, focus flags ([#531](https://github.com/zwrose/superheroes/issues/531)) ([d9f5ea2](https://github.com/zwrose/superheroes/commit/d9f5ea222074bc6976ae2dafa6169d2eba4ce59d))
* **superheroes:** launch-prompt discipline — command + issue pointer, intake receipts extras & flags conflicts ([#521](https://github.com/zwrose/superheroes/issues/521)) ([8c8632a](https://github.com/zwrose/superheroes/commit/8c8632a8a2da3f05c8ede940a2bea3a80f139682))
* **superheroes:** lens enrichment — deleted-line audit, caller tracing, do-not-flag bar, grounding seat, focus flags ([#511](https://github.com/zwrose/superheroes/issues/511)) ([#532](https://github.com/zwrose/superheroes/issues/532)) ([4dfbdc7](https://github.com/zwrose/superheroes/commit/4dfbdc773d2bf3497064e2234ff003f0ad1d4f7c))
* **superheroes:** provenance pincer — the-architect citation rule + review-spec validator + grounding seat ([#530](https://github.com/zwrose/superheroes/issues/530)) ([3a9d120](https://github.com/zwrose/superheroes/commit/3a9d120392a754f9fe00d2c49b936bd68fc6ff32))
* **superheroes:** role/vendor taxonomy foundation — vendor registry, config ladders, role×vendor matrix, code-fixer/doc-reviser split ([#509](https://github.com/zwrose/superheroes/issues/509)) ([#523](https://github.com/zwrose/superheroes/issues/523)) ([236b69b](https://github.com/zwrose/superheroes/commit/236b69b4c9355ceeb1cb6586b3365c13013fca06))


### Bug Fixes

* **superheroes:** reconcile doc-loop cap contradiction + post-halt-edit tripwire ([#528](https://github.com/zwrose/superheroes/issues/528)) ([747677e](https://github.com/zwrose/superheroes/commit/747677e24298db03483a6400b2b64ce715115a9b))
* **superheroes:** retire panel-level confidence escalation ([#505](https://github.com/zwrose/superheroes/issues/505)) ([#522](https://github.com/zwrose/superheroes/issues/522)) ([a7413a3](https://github.com/zwrose/superheroes/commit/a7413a3e0ecfb2e2bf6d92a10063a3cfd069fb07))

## [0.16.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.15.0...superheroes-v0.16.0) (2026-07-19)


### Features

* **superheroes:** mandate the DoD disposition table in the workhorse ready-PR contract ([#499](https://github.com/zwrose/superheroes/issues/499)) ([69eca53](https://github.com/zwrose/superheroes/commit/69eca538b79f8e4b6656e18b7362f47465aac4f1))


### Bug Fixes

* **superheroes:** launch-mismatch guard — verify session root == target repo before build ([#500](https://github.com/zwrose/superheroes/issues/500)) ([aeeddfb](https://github.com/zwrose/superheroes/commit/aeeddfb23091fc3a6198b05259502e72d656a860)), closes [#496](https://github.com/zwrose/superheroes/issues/496)


### Chores

* **superheroes:** front-half skills v2 prose pass — retire stale plan/tasks framing ([#498](https://github.com/zwrose/superheroes/issues/498)) ([1beac19](https://github.com/zwrose/superheroes/commit/1beac19bd2149985d178b84132d0f358361320b2))

## [0.15.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.14.0...superheroes-v0.15.0) (2026-07-19)


### ⚠ BREAKING CHANGES

* **superheroes:** retire the plan/tasks legs — The Architect narrows to the what ([#479](https://github.com/zwrose/superheroes/issues/479))
* **superheroes:** retire the execution spine ([#478](https://github.com/zwrose/superheroes/issues/478))

### Features

* **superheroes:** add the showrunner and workhorse charter skills ([#481](https://github.com/zwrose/superheroes/issues/481)) ([2e056c0](https://github.com/zwrose/superheroes/commit/2e056c0a4a79de1631bcf2bf728d370bbbc5249e))
* **superheroes:** PHILOSOPHY amendments, the covenant, and SessionStart injection ([#480](https://github.com/zwrose/superheroes/issues/480)) ([a4771b2](https://github.com/zwrose/superheroes/commit/a4771b2e0697a2db8df57d8a45848f27feb36d17))
* **superheroes:** retire the execution spine ([#478](https://github.com/zwrose/superheroes/issues/478)) ([9e11860](https://github.com/zwrose/superheroes/commit/9e11860cf2b79b2264d9025ee8a259280040d407))
* **superheroes:** retire the plan/tasks legs — The Architect narrows to the what ([#479](https://github.com/zwrose/superheroes/issues/479)) ([8680b0e](https://github.com/zwrose/superheroes/commit/8680b0e119672ec8b398c7a31943f8068140b2f9))
* **superheroes:** S1 train 5 — configure trim + v2 model/engine knobs ([#488](https://github.com/zwrose/superheroes/issues/488)) ([d21ba68](https://github.com/zwrose/superheroes/commit/d21ba685badeabab1426e4e471b8c185aa5ed89a))
* **superheroes:** S1 train 5b — minimal owner-authority gate (the never-merge floor) ([#487](https://github.com/zwrose/superheroes/issues/487)) ([bf75305](https://github.com/zwrose/superheroes/commit/bf75305b33b68aa038704605b80127d7dec24c96))
* **superheroes:** S1 train 6 — docs finale; the discipline layer is the product ([#492](https://github.com/zwrose/superheroes/issues/492)) ([cc2fe1e](https://github.com/zwrose/superheroes/commit/cc2fe1e01d174fc408247578d92e27a0a9b16e38))
* **superheroes:** test-pilot-execute becomes observe-and-report — fixes route to the caller ([#486](https://github.com/zwrose/superheroes/issues/486)) ([ef8c07d](https://github.com/zwrose/superheroes/commit/ef8c07d7fd64e63be42896334dbf285a02b78e40))


### Bug Fixes

* **superheroes:** journal truth under courier retries — idempotent external_dispatch appends + loud re-execute-and-discard disclosure ([#459](https://github.com/zwrose/superheroes/issues/459)) ([c920425](https://github.com/zwrose/superheroes/commit/c92042599a2764a2189250dd5677b55a0151c842))
* **superheroes:** launch test-pilot dev server in the build worktree + honor its .env.local PORT ([#451](https://github.com/zwrose/superheroes/issues/451)) ([#454](https://github.com/zwrose/superheroes/issues/454)) ([873d6f8](https://github.com/zwrose/superheroes/commit/873d6f875c58760294d90138fac13fc92162ac70))
* **superheroes:** manual-completion receipt + terminal checkpoint state ([#450](https://github.com/zwrose/superheroes/issues/450)) ([#453](https://github.com/zwrose/superheroes/issues/453)) ([0381a93](https://github.com/zwrose/superheroes/commit/0381a938935e2076144cfbc951c146e2c5470647))
* **superheroes:** post-[#472](https://github.com/zwrose/superheroes/issues/472) calibration nits — degenerate engine dict, cursor probe model, override root threading ([#490](https://github.com/zwrose/superheroes/issues/490)) ([2943a63](https://github.com/zwrose/superheroes/commit/2943a63912c7d34cca531bba7898107d737e298b))
* **superheroes:** post-dispatch primary-repo confinement tripwire for engine subprocesses ([#355](https://github.com/zwrose/superheroes/issues/355)) ([#457](https://github.com/zwrose/superheroes/issues/457)) ([e28b642](https://github.com/zwrose/superheroes/commit/e28b642a69ec8d5a42e5a38752e7b745500f2bb1))
* **superheroes:** register freeze_run_rules + record_deferred at the composed-exact chokepoint, make self-management prompts classifier-benign ([#413](https://github.com/zwrose/superheroes/issues/413), [#449](https://github.com/zwrose/superheroes/issues/449)) ([#455](https://github.com/zwrose/superheroes/issues/455)) ([11cec3d](https://github.com/zwrose/superheroes/commit/11cec3d76edb689e0aa507ab28685fdb7a3c4bae))
* **superheroes:** scrub staging-denial reasons before they journal ([#383](https://github.com/zwrose/superheroes/issues/383)) ([#452](https://github.com/zwrose/superheroes/issues/452)) ([776a504](https://github.com/zwrose/superheroes/commit/776a504ababbc7c8b9a819c1ba6a4856688c1921))


### Chores

* **superheroes:** rip the orphaned legacy engine roles (author/author-plan/planAuthor/builder) ([#491](https://github.com/zwrose/superheroes/issues/491)) ([3eaf143](https://github.com/zwrose/superheroes/commit/3eaf1436395dedc0e710f950712cfb06796c2fc3)), closes [#485](https://github.com/zwrose/superheroes/issues/485)

## [0.14.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.13.2...superheroes-v0.14.0) (2026-07-15)


### Features

* **superheroes:** doc reviews converge — document-altitude severity, three-round ratchet, routed hand-off, legible parks + acceptance ([#397](https://github.com/zwrose/superheroes/issues/397)) ([#431](https://github.com/zwrose/superheroes/issues/431)) ([515e0c1](https://github.com/zwrose/superheroes/commit/515e0c1ddd0ab6f5bb3fd36235a7aee0e69c481a))


### Bug Fixes

* **superheroes:** commit_result handles history-shape engine fixes honestly — empty-diff folds are a named outcome, not a silent failure ([#392](https://github.com/zwrose/superheroes/issues/392)) ([#439](https://github.com/zwrose/superheroes/issues/439)) ([6f2157f](https://github.com/zwrose/superheroes/commit/6f2157fc66950994c4bd4376f3bf04f83ae30315))
* **superheroes:** configure view surfaces rejected codex pins; authz probe respects configured pins ([#409](https://github.com/zwrose/superheroes/issues/409)) ([#438](https://github.com/zwrose/superheroes/issues/438)) ([6a8909e](https://github.com/zwrose/superheroes/commit/6a8909e3d8cab24ac35a29ab954c5187811b07f3))
* **superheroes:** doc-panel reviewer receipts enforced at the schema layer on the receipt-missing retry — schema-minimal answers stop burning the retry budget ([#418](https://github.com/zwrose/superheroes/issues/418)) ([#441](https://github.com/zwrose/superheroes/issues/441)) ([a4725dc](https://github.com/zwrose/superheroes/commit/a4725dc5ef06edb2a013d2cef00ca280d334c577))
* **superheroes:** final-review fix commits carry a Task-Id trailer the UFR-7 gate accepts — resumes no longer fail-closed ([#375](https://github.com/zwrose/superheroes/issues/375)) ([#440](https://github.com/zwrose/superheroes/issues/440)) ([a376f28](https://github.com/zwrose/superheroes/commit/a376f2845f5ba54cebf1ed95bff9fc32dace0407))
* **superheroes:** passed-gate skip records nothing when no round state exists — absent is not unreadable; assumption-parks carry their reason ([#446](https://github.com/zwrose/superheroes/issues/446)) ([#447](https://github.com/zwrose/superheroes/issues/447)) ([18f0e31](https://github.com/zwrose/superheroes/commit/18f0e3121e2eae7b10551abe0ead503b4ca1470a))
* **superheroes:** synthesis folds match on staged ids the judge echoes — unmatched verdicts disclose loudly; doc surfaces get parity or a named exception ([#430](https://github.com/zwrose/superheroes/issues/430)) ([#443](https://github.com/zwrose/superheroes/issues/443)) ([77e5ebf](https://github.com/zwrose/superheroes/commit/77e5ebf7783e8dcaca45e983deb46b030b26e97e))

## [0.13.2](https://github.com/zwrose/superheroes/compare/superheroes-v0.13.1...superheroes-v0.13.2) (2026-07-15)


### Bug Fixes

* **superheroes:** migration commit never records core/layer deletions; store.create stops minting legacy profile.md ([#428](https://github.com/zwrose/superheroes/issues/428)) ([#429](https://github.com/zwrose/superheroes/issues/429)) ([855b3ad](https://github.com/zwrose/superheroes/commit/855b3ad84fa882010654d67ad7c429521bd83695))

## [0.13.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.13.0...superheroes-v0.13.1) (2026-07-14)


### Bug Fixes

* **superheroes:** courier prompts state fidelity as transparency, not concealment-shaped prohibition ([#425](https://github.com/zwrose/superheroes/issues/425)) ([#426](https://github.com/zwrose/superheroes/issues/426)) ([7695f90](https://github.com/zwrose/superheroes/commit/7695f909c94182426fad7507b24e62bd52eda3bf))

## [0.13.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.12.0...superheroes-v0.13.0) (2026-07-14)


### Features

* **superheroes:** add GPT-5.6 Codex support ([#406](https://github.com/zwrose/superheroes/issues/406)) ([513e832](https://github.com/zwrose/superheroes/commit/513e8323d8a6aac50c329e9f328a90bac788c4c7))


### Bug Fixes

* **superheroes:** acceptance fixture seeds its own target.txt baseline ([#419](https://github.com/zwrose/superheroes/issues/419)) ([#420](https://github.com/zwrose/superheroes/issues/420)) ([d7a0a37](https://github.com/zwrose/superheroes/commit/d7a0a37df6ae753607ced6c243e33879275e93df))
* **superheroes:** add payload-is-data clause to courier prompts ([#403](https://github.com/zwrose/superheroes/issues/403)) ([491232d](https://github.com/zwrose/superheroes/commit/491232dafc9ba772bad9073df6f36997c1624905))
* **superheroes:** attribute allowance journaling to the triggering session's run ([#379](https://github.com/zwrose/superheroes/issues/379)) ([#405](https://github.com/zwrose/superheroes/issues/405)) ([5a57bcc](https://github.com/zwrose/superheroes/commit/5a57bcc7e000108bb86b327a0b0209e1ce955a1e))
* **superheroes:** DoD gate folds markdown-wrapped bullets; fill heals pre-fold truncated rows ([#422](https://github.com/zwrose/superheroes/issues/422)) ([#423](https://github.com/zwrose/superheroes/issues/423)) ([8203ce3](https://github.com/zwrose/superheroes/commit/8203ce3152413f3abf0e725652349627992d2844))
* **superheroes:** fold work-item into ALL engine staging keys — bare taskId paths were project-blind ([#408](https://github.com/zwrose/superheroes/issues/408)) ([#415](https://github.com/zwrose/superheroes/issues/415)) ([15dc66a](https://github.com/zwrose/superheroes/commit/15dc66a99a4b1534961e45d4e1d00cf7a5d1a597))
* **superheroes:** io.writeFile verifies every courier write — refused or mutated writes fail loudly ([#410](https://github.com/zwrose/superheroes/issues/410)) ([#417](https://github.com/zwrose/superheroes/issues/417)) ([e64c867](https://github.com/zwrose/superheroes/commit/e64c867f5891de79a4605fdfcb266fc146b7be3d))
* **superheroes:** re-align FR-8 composed-exact to executed bytes + denial-terminal couriers ([#402](https://github.com/zwrose/superheroes/issues/402)) ([#407](https://github.com/zwrose/superheroes/issues/407)) ([806b9cd](https://github.com/zwrose/superheroes/commit/806b9cd2a409e75cc713ade40b02b475bd3f4aaa))
* **superheroes:** test-pilot engine resolves the unified calibration layer ([#412](https://github.com/zwrose/superheroes/issues/412)) ([#416](https://github.com/zwrose/superheroes/issues/416)) ([f14c7e1](https://github.com/zwrose/superheroes/commit/f14c7e11f0c3c4044af502110ba2a163562bb284))
* **superheroes:** test-pilot prepare surfaces the leaf's real park reason ([#411](https://github.com/zwrose/superheroes/issues/411)) ([#414](https://github.com/zwrose/superheroes/issues/414)) ([6892a20](https://github.com/zwrose/superheroes/commit/6892a20d724b0525a8ec9501c8f79a5be09f19d1))

## [0.12.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.11.2...superheroes-v0.12.0) (2026-07-12)


### Features

* **superheroes:** compose real draft-PR bodies ([#219](https://github.com/zwrose/superheroes/issues/219)) ([#376](https://github.com/zwrose/superheroes/issues/376)) ([dff5409](https://github.com/zwrose/superheroes/commit/dff54095ef0536362668a1124302e94848da4681))


### Bug Fixes

* **superheroes:** final-review leg schedules its honest deep tier — no identical escalation re-dispatch ([#394](https://github.com/zwrose/superheroes/issues/394)) ([#398](https://github.com/zwrose/superheroes/issues/398)) ([fcc0318](https://github.com/zwrose/superheroes/commit/fcc031880319c4159c4ea17ec9bc9b93c85e6eab))
* **superheroes:** final-review verify gate runs in the build worktree with an enforced timeout ([#396](https://github.com/zwrose/superheroes/issues/396)) ([#399](https://github.com/zwrose/superheroes/issues/399)) ([87f2e10](https://github.com/zwrose/superheroes/commit/87f2e10fd29f9f60ff9e38563abd40efc4cf5919))

## [0.11.2](https://github.com/zwrose/superheroes/compare/superheroes-v0.11.1...superheroes-v0.11.2) (2026-07-12)


### Bug Fixes

* **superheroes:** journal external dispatch attempts that die at staging/preSHA ([#373](https://github.com/zwrose/superheroes/issues/373)) ([#374](https://github.com/zwrose/superheroes/issues/374)) ([3ca6bca](https://github.com/zwrose/superheroes/commit/3ca6bca5b756c7e430fda0f326091c0a45fb7c64))
* **superheroes:** stage engine dispatch payloads plain-readable with hash-verify ([#257](https://github.com/zwrose/superheroes/issues/257)) ([#377](https://github.com/zwrose/superheroes/issues/377)) ([3321580](https://github.com/zwrose/superheroes/commit/332158084b11e2ee2e63221744ee4cf1b31ea78a))
* **superheroes:** the external-write committer preserves the engine's own commit message ([#386](https://github.com/zwrose/superheroes/issues/386)) ([#387](https://github.com/zwrose/superheroes/issues/387)) ([35a7b6f](https://github.com/zwrose/superheroes/commit/35a7b6f14181fce11950fa2778235f8ef4ad1211))
* **superheroes:** whole-branch final review runs one review + one fix pass and hands off to review-code ([#381](https://github.com/zwrose/superheroes/issues/381)) ([#382](https://github.com/zwrose/superheroes/issues/382)) ([ec158de](https://github.com/zwrose/superheroes/commit/ec158dee50a19f7670fc9eec3c892af8f7b77f77))

## [0.11.1](https://github.com/zwrose/superheroes/compare/superheroes-v0.11.0...superheroes-v0.11.1) (2026-07-10)


### Bug Fixes

* **superheroes:** acceptance verdict requires authentic external dispatch + fix engine-pref store-root read ([#310](https://github.com/zwrose/superheroes/issues/310)) ([#331](https://github.com/zwrose/superheroes/issues/331)) ([ee81602](https://github.com/zwrose/superheroes/commit/ee816025f883ab495fa8606e32d27b9b48528259))
* **superheroes:** bound the watchdog stdout relay + unwrap the stream-json result envelope ([#347](https://github.com/zwrose/superheroes/issues/347)) ([#348](https://github.com/zwrose/superheroes/issues/348)) ([96a30f3](https://github.com/zwrose/superheroes/commit/96a30f355086fec636b1cd34b7e759eb2f75b481))
* **superheroes:** carry the acceptance driver protocol on a repo-local acceptance-driver skill ([#344](https://github.com/zwrose/superheroes/issues/344)) ([#345](https://github.com/zwrose/superheroes/issues/345)) ([b30216d](https://github.com/zwrose/superheroes/commit/b30216d0ff8a18beed1019e18cbaced7f09c81b4))
* **superheroes:** disclose ship-freshen fetch failures, rollup corruption, courier retries, bootstrap breadcrumbs ([#315](https://github.com/zwrose/superheroes/issues/315)) ([#334](https://github.com/zwrose/superheroes/issues/334)) ([3ae11f2](https://github.com/zwrose/superheroes/commit/3ae11f2875561b3a2a39ab0f2d0163d2e20286a5))
* **superheroes:** engine-dispatch couriers use the hardened path + honest courier-declined outcome + per-engine authenticity gate ([#341](https://github.com/zwrose/superheroes/issues/341)) ([#343](https://github.com/zwrose/superheroes/issues/343)) ([abff57c](https://github.com/zwrose/superheroes/commit/abff57c77eeeb04f87a4e0d416a4f05911eb9a06))
* **superheroes:** external fix dispatches state the worker output contract ([#357](https://github.com/zwrose/superheroes/issues/357)) ([#358](https://github.com/zwrose/superheroes/issues/358)) ([f93582c](https://github.com/zwrose/superheroes/commit/f93582c405bcc0033ac8bad01e8a8be90825d6bf))
* **superheroes:** make the [#286](https://github.com/zwrose/superheroes/issues/286) allowance layer operative — emit allows, confine on real exec dir, loud unseeded state ([#311](https://github.com/zwrose/superheroes/issues/311)) ([#335](https://github.com/zwrose/superheroes/issues/335)) ([d685bb2](https://github.com/zwrose/superheroes/commit/d685bb24dd6f7d9681dfddb7768bb8efde3b2f0b))
* **superheroes:** parse engine output from the shell-written capture — never re-stage it through a courier ([#349](https://github.com/zwrose/superheroes/issues/349)) ([#351](https://github.com/zwrose/superheroes/issues/351)) ([7f9166b](https://github.com/zwrose/superheroes/commit/7f9166bc5318fdcc7f86897adc0416f632bb95b7))
* **superheroes:** strictify codex --output-schema at the dispatch staging seam ([#307](https://github.com/zwrose/superheroes/issues/307)) ([#330](https://github.com/zwrose/superheroes/issues/330)) ([04de660](https://github.com/zwrose/superheroes/commit/04de660683129489d65d1c3e6e851dc943ef1962))
* **superheroes:** thread resolved model + role-appropriate timeouts through all external dispatch sites ([#308](https://github.com/zwrose/superheroes/issues/308)) ([#309](https://github.com/zwrose/superheroes/issues/309)) ([#332](https://github.com/zwrose/superheroes/issues/332)) ([1d0429f](https://github.com/zwrose/superheroes/commit/1d0429fbe420d164ec2125c92bc5d41210e0f75d))

## [0.11.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.10.0...superheroes-v0.11.0) (2026-07-08)


### Features

* **superheroes:** add permission_rules.worktree_confined (FR-5, UFR-5) ([#286](https://github.com/zwrose/superheroes/issues/286)) ([e1cc216](https://github.com/zwrose/superheroes/commit/e1cc216063ca8d7433de0ca82097e5f8e79fe4ee))
* **superheroes:** preflight readout confirm gate — dispatch roster, freeze snapshot, per-run overrides ([#162](https://github.com/zwrose/superheroes/issues/162)) ([#285](https://github.com/zwrose/superheroes/issues/285)) ([e49dc99](https://github.com/zwrose/superheroes/commit/e49dc99021c119125c5a04661bf552c6a3008840))


### Bug Fixes

* **superheroes:** bounded verify re-run + honest verify park reason ([#279](https://github.com/zwrose/superheroes/issues/279)) ([#283](https://github.com/zwrose/superheroes/issues/283)) ([c99cdd0](https://github.com/zwrose/superheroes/commit/c99cdd08afd9da4397e70990b7256c2f089d62eb))
* **superheroes:** build gate fails closed on stringy leaf ok ([#275](https://github.com/zwrose/superheroes/issues/275)) ([#280](https://github.com/zwrose/superheroes/issues/280)) ([d2fada5](https://github.com/zwrose/superheroes/commit/d2fada5045a067d09974e96d2e38709a6329fd56))
* **superheroes:** de-flake final-review smokes — pid-unique runDir + surfaced cannot-certify reason ([#290](https://github.com/zwrose/superheroes/issues/290)) ([624d401](https://github.com/zwrose/superheroes/commit/624d40194a20f59c8362f692cebc0040428d2b77))
* **superheroes:** de-flake nine more smokes — pid-unique /tmp state + root-pinned cwd ([#294](https://github.com/zwrose/superheroes/issues/294)) ([44227d5](https://github.com/zwrose/superheroes/commit/44227d50f380389864d45c114c0c23c485486cd1))
* **superheroes:** external-engine dispatch survives the Workflow sandbox ([#277](https://github.com/zwrose/superheroes/issues/277)) ([#282](https://github.com/zwrose/superheroes/issues/282)) ([51abc54](https://github.com/zwrose/superheroes/commit/51abc544553d436d2877e19374d4c37f06302373))
* **superheroes:** make fill-dod leaf schema require the rows payload ([#301](https://github.com/zwrose/superheroes/issues/301)) ([#302](https://github.com/zwrose/superheroes/issues/302)) ([63bd1f0](https://github.com/zwrose/superheroes/commit/63bd1f0c8d55b1ea9dfbd959685f97d5a4fb6a92))
* **superheroes:** parse_result honors external build/fix refusals ([#288](https://github.com/zwrose/superheroes/issues/288)) ([#292](https://github.com/zwrose/superheroes/issues/292)) ([9d2bf02](https://github.com/zwrose/superheroes/commit/9d2bf02900a7566306c76f8fb7381e3c39d2a453))
* **superheroes:** per-task review gates on verdicts + fails closed on unknown severity ([#276](https://github.com/zwrose/superheroes/issues/276)) ([#278](https://github.com/zwrose/superheroes/issues/278)) ([6f0f401](https://github.com/zwrose/superheroes/commit/6f0f401ad3cb760538bfffd6e22507a69916b849))
* **superheroes:** refuse a non-ancestor --root in the acceptance harness + raise the default ceiling ([#298](https://github.com/zwrose/superheroes/issues/298)) ([#304](https://github.com/zwrose/superheroes/issues/304)) ([4683e4a](https://github.com/zwrose/superheroes/commit/4683e4aa1bfc3e70476188176e5678962ca0cf81))
* **superheroes:** startup gather rides the __SR_EXIT proof-of-execution marker ([#281](https://github.com/zwrose/superheroes/issues/281)) ([#289](https://github.com/zwrose/superheroes/issues/289)) ([14f2998](https://github.com/zwrose/superheroes/commit/14f2998f379af5544d153fab668d686024502a4e))
* **superheroes:** strip comments at bundle-emit time to stay under Workflow script-size cap ([#297](https://github.com/zwrose/superheroes/issues/297)) ([bd84ac0](https://github.com/zwrose/superheroes/commit/bd84ac050bc0c9ad4846ae98b90ce93863fd92fd))

## [0.10.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.9.0...superheroes-v0.10.0) (2026-07-06)


### Features

* **superheroes:** acceptance-harness fixture, stamp, and drift check ([#112](https://github.com/zwrose/superheroes/issues/112)) ([#205](https://github.com/zwrose/superheroes/issues/205)) ([ae90976](https://github.com/zwrose/superheroes/commit/ae90976837adfd19d59d88622db24459a85688b7))
* **superheroes:** pre-release evidence gate + release-eval skill; de-distribute acceptance skill ([#241](https://github.com/zwrose/superheroes/issues/241)) ([c2f30a1](https://github.com/zwrose/superheroes/commit/c2f30a1abfc1fcabb9b6b01f510b73c43be36d13))
* **superheroes:** premortem charter interrogates fail-direction + LLM-courier transport contracts ([#188](https://github.com/zwrose/superheroes/issues/188)) ([#239](https://github.com/zwrose/superheroes/issues/239)) ([00cec7f](https://github.com/zwrose/superheroes/commit/00cec7fb9a71ed39abd8afb150d354d8f5734cf0))
* **superheroes:** project-level courier allow-rules via configure (+ revert [#254](https://github.com/zwrose/superheroes/issues/254) prompt clause) ([#256](https://github.com/zwrose/superheroes/issues/256)) ([86c536f](https://github.com/zwrose/superheroes/commit/86c536f3f026d8153044f8d04ed93becae4acda6))
* **superheroes:** ship-phase honesty gates — DoD disposition + no-silent-stubs ([#228](https://github.com/zwrose/superheroes/issues/228)) ([#234](https://github.com/zwrose/superheroes/issues/234)) ([e38d88c](https://github.com/zwrose/superheroes/commit/e38d88cc73a302a1d690fa8e0975d948cfaac90f))


### Bug Fixes

* **superheroes:** acceptance harness --spine-lib pre-release spine override ([#236](https://github.com/zwrose/superheroes/issues/236)) ([11ad3fd](https://github.com/zwrose/superheroes/commit/11ad3fddc9fbbc26f7839ea03ec648d5b29bd963))
* **superheroes:** acceptance harness live seams — 7 findings from the 0.10.0 qualification ([#244](https://github.com/zwrose/superheroes/issues/244)) ([e7cd430](https://github.com/zwrose/superheroes/commit/e7cd43095d57380915ec41eca62c25a2cdb48f52))
* **superheroes:** acceptance verifier waits out pending checks (finding [#14](https://github.com/zwrose/superheroes/issues/14)) ([#264](https://github.com/zwrose/superheroes/issues/264)) ([7600243](https://github.com/zwrose/superheroes/commit/760024368bc4ce1d00ecb26c699f1b56945d756c))
* **superheroes:** argv-shape store writes — sensitive-file guard never fires (finding [#13](https://github.com/zwrose/superheroes/issues/13)) ([#262](https://github.com/zwrose/superheroes/issues/262)) ([da2818e](https://github.com/zwrose/superheroes/commit/da2818ec2ea71644e21005c4ea4f6e4ed91083c4))
* **superheroes:** CLI subprocess tests sweep a throwaway git root, not the real repo ([#247](https://github.com/zwrose/superheroes/issues/247)) ([174a3ff](https://github.com/zwrose/superheroes/commit/174a3ff1bf7f496cbcf4f62017c58d7189ba43aa))
* **superheroes:** declare courier intent in-prompt — classifier false-positive hardening ([#254](https://github.com/zwrose/superheroes/issues/254)) ([c969a4c](https://github.com/zwrose/superheroes/commit/c969a4ca2c14edcd7132bc898d01cbd7212ce45c))
* **superheroes:** DoD disposition-filler leg + ship CI settle-wait (findings [#10](https://github.com/zwrose/superheroes/issues/10)–[#11](https://github.com/zwrose/superheroes/issues/11), 0.10.0 qualification) ([#251](https://github.com/zwrose/superheroes/issues/251)) ([39e44a8](https://github.com/zwrose/superheroes/commit/39e44a8e1a2eb203ecd8d1a6506b05ad1c0513e0))
* **superheroes:** DoD propose leaf must evidence every bullet (finding [#17](https://github.com/zwrose/superheroes/issues/17)) ([#268](https://github.com/zwrose/superheroes/issues/268)) ([e3575bd](https://github.com/zwrose/superheroes/commit/e3575bdf9afcc0712d9553cae2f067a3b7c0be6b))
* **superheroes:** headless acceptance child runs in default permission mode ([#259](https://github.com/zwrose/superheroes/issues/259)) ([a5fcf5a](https://github.com/zwrose/superheroes/commit/a5fcf5aa35cc37bc215c17c3a00514670c13d37c))
* **superheroes:** honest circuit-breaker cap-halt message — actual round + real fix state ([#224](https://github.com/zwrose/superheroes/issues/224)) ([b61e2e0](https://github.com/zwrose/superheroes/commit/b61e2e0bfd936164b73d0bfa96bf56d1e6db7bb8))
* **superheroes:** move terminal-record handoff out of the sensitive tree (finding [#16](https://github.com/zwrose/superheroes/issues/16)) ([#266](https://github.com/zwrose/superheroes/issues/266)) ([8268dec](https://github.com/zwrose/superheroes/commit/8268dec7b5cba42c38211bbc657f5c449f497bfc))
* **superheroes:** normalize head reads + prefix-tolerant compare (finding [#15](https://github.com/zwrose/superheroes/issues/15)) ([#265](https://github.com/zwrose/superheroes/issues/265)) ([0e5590d](https://github.com/zwrose/superheroes/commit/0e5590d58823eac94aa05287af52dd6bb1f29825))
* **superheroes:** real store-base in engine-prefs gather + doc-pointer in workhorse prompts ([#221](https://github.com/zwrose/superheroes/issues/221), [#222](https://github.com/zwrose/superheroes/issues/222)) ([#225](https://github.com/zwrose/superheroes/issues/225)) ([adb9b10](https://github.com/zwrose/superheroes/commit/adb9b10e3caba7cdd5ed60be08a6ffad11a06f65))
* **superheroes:** reap orphaned child group after ungraceful harness death ([#245](https://github.com/zwrose/superheroes/issues/245)) ([#246](https://github.com/zwrose/superheroes/issues/246)) ([f670d79](https://github.com/zwrose/superheroes/commit/f670d798d9e0fc71987e8589b4815330927d7a2c))
* **superheroes:** route full-vs-quick at the framing brief, not up front ([#223](https://github.com/zwrose/superheroes/issues/223)) ([#240](https://github.com/zwrose/superheroes/issues/240)) ([6db6636](https://github.com/zwrose/superheroes/commit/6db6636fee800e73a6c40dbb8b20455b40230196))
* **superheroes:** route libRoot probes through __SR_EXIT marker protocol ([#232](https://github.com/zwrose/superheroes/issues/232)) ([5ca7dfb](https://github.com/zwrose/superheroes/commit/5ca7dfb2074ff2222e001404fecebb56855b587f))
* **superheroes:** settle CI before the DoD proposal leaf (finding [#12](https://github.com/zwrose/superheroes/issues/12)) ([#261](https://github.com/zwrose/superheroes/issues/261)) ([d2fe7de](https://github.com/zwrose/superheroes/commit/d2fe7de798349059dce5f5c48422ecca46e2e578))
* **superheroes:** ship push tolerates a committed CI fix + lag-proof push read-back ([#220](https://github.com/zwrose/superheroes/issues/220)) ([6073c50](https://github.com/zwrose/superheroes/commit/6073c50d57e41e99efabd97c4dbe6b043f62c08c))
* **superheroes:** verifier reads commit statuses via ci_status (finding [#18](https://github.com/zwrose/superheroes/issues/18)) ([#271](https://github.com/zwrose/superheroes/issues/271)) ([52ef686](https://github.com/zwrose/superheroes/commit/52ef686671f2565a27ee11e857b9f47c0269e1fb))


### Chores

* **superheroes:** one-home-per-cross-boundary-fact convention (§11) + roster drift guard ([#238](https://github.com/zwrose/superheroes/issues/238)) ([8827cd4](https://github.com/zwrose/superheroes/commit/8827cd46aa49941947809985c2873b94e1f7b6a6))

## [0.9.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.8.0...superheroes-v0.9.0) (2026-07-05)


### Features

* **superheroes:** quick-discovery the-architect leg — routing, in-session task authoring, alignment probe, gate/launch wiring ([#25](https://github.com/zwrose/superheroes/issues/25) · PR 2) ([#210](https://github.com/zwrose/superheroes/issues/210)) ([ceafd72](https://github.com/zwrose/superheroes/commit/ceafd72a57df7dd9390ac42faa56abddfe57dc64))
* **superheroes:** quick-route showrunner intake — spec-less-but-never-review-less ([#25](https://github.com/zwrose/superheroes/issues/25) · PR 1) ([#200](https://github.com/zwrose/superheroes/issues/200)) ([761e79b](https://github.com/zwrose/superheroes/commit/761e79b1a19437263b5ba36917be8652b510b1be))
* **superheroes:** review-discipline convention — repo rule + portable to calibrated projects ([#190](https://github.com/zwrose/superheroes/issues/190)) ([7d5898a](https://github.com/zwrose/superheroes/commit/7d5898af4e920575f50dcb50358677991a664447))
* **superheroes:** review-loop deciders — decisions up, pointers down ([#211](https://github.com/zwrose/superheroes/issues/211) · PR 1 of 3) ([#214](https://github.com/zwrose/superheroes/issues/214)) ([c7dfd8d](https://github.com/zwrose/superheroes/commit/c7dfd8d508d9bd5b20548551261cf44420ff2f13))
* **superheroes:** review-loop shell cutover — decisions up, pointers down ([#211](https://github.com/zwrose/superheroes/issues/211) · PR 2 of 3) ([#216](https://github.com/zwrose/superheroes/issues/216)) ([d517cc3](https://github.com/zwrose/superheroes/commit/d517cc37e12ad1aa1a594f6c29e37cb23f439299))


### Bug Fixes

* **superheroes:** first test-pilot status write must treat an absent file as apply-needed ([#209](https://github.com/zwrose/superheroes/issues/209)) ([d15dda0](https://github.com/zwrose/superheroes/commit/d15dda09e7f81ff77dab86c29f31a9ed16becd53))
* **superheroes:** raw-text read-chunk fallback + delete the cutover-orphaned machinery ([#211](https://github.com/zwrose/superheroes/issues/211) · PR 3 of 3) ([#217](https://github.com/zwrose/superheroes/issues/217)) ([2ff4b28](https://github.com/zwrose/superheroes/commit/2ff4b280c3dde5d1d909a8edf8d59397e4b27556))
* **superheroes:** review-loop cures receipt-less answers — corrective retry, fix-before-park, honest reasons ([#212](https://github.com/zwrose/superheroes/issues/212)) ([#215](https://github.com/zwrose/superheroes/issues/215)) ([b588ff0](https://github.com/zwrose/superheroes/commit/b588ff09392bafc84727e7be7d4dcd23e22ef285))
* **superheroes:** self-cert gate snippets use the fenced set-gate form ([#213](https://github.com/zwrose/superheroes/issues/213)) ([7894b6b](https://github.com/zwrose/superheroes/commit/7894b6b64c569d02d4a55913394bc3c81a377662))

## [0.8.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.7.0...superheroes-v0.8.0) (2026-07-04)


### Features

* **superheroes:** entry-bootstrap resume decider — ship decisions, not record content ([#193](https://github.com/zwrose/superheroes/issues/193)) ([#199](https://github.com/zwrose/superheroes/issues/199)) ([1d9438c](https://github.com/zwrose/superheroes/commit/1d9438cec480d20660ab196a1d8536401ecd10fa))
* **superheroes:** lean courier agent — cut the ~34k fixed context every one-command leaf pays ([#194](https://github.com/zwrose/superheroes/issues/194)) ([#198](https://github.com/zwrose/superheroes/issues/198)) ([0770830](https://github.com/zwrose/superheroes/commit/0770830539b461f5fea0d6cd8b091ce4fe45047b))


### Bug Fixes

* **superheroes:** de-bait chunk relay payloads + payload-tier read pins ([#192](https://github.com/zwrose/superheroes/issues/192)) ([31e2fa4](https://github.com/zwrose/superheroes/commit/31e2fa459a9f7dc2ef13a755398736cfa28e9617))
* **superheroes:** fall back to default dispatch when the courier agent type is unknown ([#206](https://github.com/zwrose/superheroes/issues/206)) ([44ee2e5](https://github.com/zwrose/superheroes/commit/44ee2e562acf137887eb23adca1d8f0f1a652435))
* **superheroes:** push the build branch before draft-PR creation ([#203](https://github.com/zwrose/superheroes/issues/203)) ([a7ebb84](https://github.com/zwrose/superheroes/commit/a7ebb84c26b3bb5e4b961b82f3f7dcf5fd6040c4))
* **superheroes:** state the engine-dispatch timeout expiry contract (structural via [#204](https://github.com/zwrose/superheroes/issues/204)) ([#202](https://github.com/zwrose/superheroes/issues/202)) ([#207](https://github.com/zwrose/superheroes/issues/207)) ([fe5fc2b](https://github.com/zwrose/superheroes/commit/fe5fc2b2e479130300e1f2f8763d233508fb5d72))
* **superheroes:** structural Bash timeout floor via PreToolUse updatedInput hook ([#204](https://github.com/zwrose/superheroes/issues/204)) ([d220280](https://github.com/zwrose/superheroes/commit/d22028011501cb8e7dc04c88ab4f4a589f489f79))
* **superheroes:** tolerate bare-array reviewer output + state the stdout shape contract ([#196](https://github.com/zwrose/superheroes/issues/196)) ([#201](https://github.com/zwrose/superheroes/issues/201)) ([db08e3e](https://github.com/zwrose/superheroes/commit/db08e3e3dec43abc4a235771b5f077fdfc793e8f))
* **superheroes:** verify read-back must survive a thrown courier ([#195](https://github.com/zwrose/superheroes/issues/195)) ([8802019](https://github.com/zwrose/superheroes/commit/8802019efb1ae779c7932be6a784b776edbe41b5))

## [0.7.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.6.0...superheroes-v0.7.0) (2026-07-04)


### Features

* **superheroes:** confirmation-bar economics for the shared review loop ([#174](https://github.com/zwrose/superheroes/issues/174) · PR 1) ([#181](https://github.com/zwrose/superheroes/issues/181)) ([6c3c76a](https://github.com/zwrose/superheroes/commit/6c3c76affaf40003b7c3759cf675629793eb2b58))
* **superheroes:** fail-closed synthesis pass in standalone review-code + honest review-base rewrite ([#174](https://github.com/zwrose/superheroes/issues/174) · PR 3) ([#185](https://github.com/zwrose/superheroes/issues/185)) ([2b73745](https://github.com/zwrose/superheroes/commit/2b73745c8f3247470b8490ab6039377c7bd78566))
* **superheroes:** script-owned round scheduler for review-code ([#174](https://github.com/zwrose/superheroes/issues/174) · PR 2) ([#182](https://github.com/zwrose/superheroes/issues/182)) ([c7657ff](https://github.com/zwrose/superheroes/commit/c7657ffeb2ea0742bf7a5e653d9858d8bb2de219))
* **superheroes:** token telemetry — per-phase cost in the journal, readout, and a per-work-item trend ([#130](https://github.com/zwrose/superheroes/issues/130)) ([#179](https://github.com/zwrose/superheroes/issues/179)) ([dbb7393](https://github.com/zwrose/superheroes/commit/dbb7393d1b19bdc27f3ae8be49611ecbfbe8360d))


### Bug Fixes

* **superheroes:** courier inline-backtick tolerance + rooted synthesis verification + drop-identity fallback ([#178](https://github.com/zwrose/superheroes/issues/178)) ([034caa7](https://github.com/zwrose/superheroes/commit/034caa7575fdd44e9f0787ec13b102ccd52a2e6f))
* **superheroes:** flag blocking→non-blocking synthesis downgrades like drops ([#186](https://github.com/zwrose/superheroes/issues/186)) ([#187](https://github.com/zwrose/superheroes/issues/187)) ([1e5b643](https://github.com/zwrose/superheroes/commit/1e5b64325ca90fb985a7ef0cf2b937a0af8e738f))
* **superheroes:** harden review dispatch reliability ([#176](https://github.com/zwrose/superheroes/issues/176)) ([7957f5b](https://github.com/zwrose/superheroes/commit/7957f5b218154d79c6ab00ebf53baae5f70f68dd))

## [0.6.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.5.0...superheroes-v0.6.0) (2026-07-03)


### Features

* **superheroes:** common-dir coordination store + guard cleanup (PR 2 of [#170](https://github.com/zwrose/superheroes/issues/170)) ([#172](https://github.com/zwrose/superheroes/issues/172)) ([6bf7d2b](https://github.com/zwrose/superheroes/commit/6bf7d2bf353691591cc4182c9d338da5b24587f0))
* **superheroes:** Fable plan-authoring options — author-plan tier + planAuthor engine ([#168](https://github.com/zwrose/superheroes/issues/168)) ([b2e96f8](https://github.com/zwrose/superheroes/commit/b2e96f89118f688aeb7eba77cb9e358ec155e989))
* **superheroes:** libRoot — portable, version-pinned spine (PR 1 of [#170](https://github.com/zwrose/superheroes/issues/170)) ([#171](https://github.com/zwrose/superheroes/issues/171)) ([746b741](https://github.com/zwrose/superheroes/commit/746b7414ece878fae32bc6396d5c963454e7829c))
* **superheroes:** script-owned review-spec round scheduler ([#164](https://github.com/zwrose/superheroes/issues/164)) ([#167](https://github.com/zwrose/superheroes/issues/167)) ([26c4e15](https://github.com/zwrose/superheroes/commit/26c4e1578348e3cd1c64e7a0b5eb5f8d245cb715))


### Bug Fixes

* **superheroes:** fail closed on synthesized review findings ([#169](https://github.com/zwrose/superheroes/issues/169)) ([d54f9e1](https://github.com/zwrose/superheroes/commit/d54f9e192d9587ef3100dd4dcc1d7c8e0e070e6c))
* **superheroes:** per-task reviewer honors reviewer engine + model tier ([#160](https://github.com/zwrose/superheroes/issues/160)) ([#163](https://github.com/zwrose/superheroes/issues/163)) ([97dafcd](https://github.com/zwrose/superheroes/commit/97dafcdfee4cbbfbdc5113f8a0802b4ca46ecbbf))
* **superheroes:** preserve review loop changed subjects ([#161](https://github.com/zwrose/superheroes/issues/161)) ([26c2f99](https://github.com/zwrose/superheroes/commit/26c2f991797b9ae2d9f47c06102dfbf1bb5cfc1c))

## [0.5.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.4.0...superheroes-v0.5.0) (2026-07-03)


### Features

* **superheroes:** add run_watch live watch CLI ([#155](https://github.com/zwrose/superheroes/issues/155)) ([015d770](https://github.com/zwrose/superheroes/commit/015d770ef137ca87466e0b2a7c6df3576e36657d))
* **superheroes:** add task-scoped labels to build-phase leaves ([#150](https://github.com/zwrose/superheroes/issues/150)) ([#153](https://github.com/zwrose/superheroes/issues/153)) ([8f9effc](https://github.com/zwrose/superheroes/commit/8f9effc52de87c25e601fdcb5621f0c843e8a6bb))
* **superheroes:** close the [#118](https://github.com/zwrose/superheroes/issues/118) courier-collapse acceptance gaps and land the D3 review-round durability rework ([#138](https://github.com/zwrose/superheroes/issues/138)) ([05a1965](https://github.com/zwrose/superheroes/commit/05a1965b70f0a36173375dd239fec0566c198979))
* **superheroes:** record store provenance and add orphan report/sweep ([#134](https://github.com/zwrose/superheroes/issues/134)) ([b153911](https://github.com/zwrose/superheroes/commit/b153911ed2774c965a24dea63328a8b62c0ba0db))


### Bug Fixes

* **superheroes:** build-half resolver bypass + transport hardening ([#146](https://github.com/zwrose/superheroes/issues/146)) ([a705f5a](https://github.com/zwrose/superheroes/commit/a705f5aa78729654a489dcea264b482aba325eb8))
* **superheroes:** collapse the review-loop bookkeeping stretches to the [#118](https://github.com/zwrose/superheroes/issues/118) 0-or-1-leaf bar ([#141](https://github.com/zwrose/superheroes/issues/141)) ([e5b0091](https://github.com/zwrose/superheroes/commit/e5b009168ef4844edf527833fafdb62335d70c65))
* **superheroes:** compose terminal-record Python-side to survive the courier ([#144](https://github.com/zwrose/superheroes/issues/144)) ([4e496c8](https://github.com/zwrose/superheroes/commit/4e496c84161f395b7539c130b325c9a2055b6edc))
* **superheroes:** derive policy subjects from code-fixer file-path shape ([#157](https://github.com/zwrose/superheroes/issues/157)) ([#158](https://github.com/zwrose/superheroes/issues/158)) ([538e883](https://github.com/zwrose/superheroes/commit/538e883219ccc22f3c91a670ed97fb919042f882))
* **superheroes:** descriptive exec-courier labels ([#151](https://github.com/zwrose/superheroes/issues/151)) ([#154](https://github.com/zwrose/superheroes/issues/154)) ([fc256fb](https://github.com/zwrose/superheroes/commit/fc256fb05e9f3ab8d483c8f7b78eb042a6fe737e))
* **superheroes:** drop top-level allOf from FINDINGS_SCHEMA ([#156](https://github.com/zwrose/superheroes/issues/156)) ([2eef51b](https://github.com/zwrose/superheroes/commit/2eef51b7fe3dcea9196dedd7df6103ca24e9c12f))
* **superheroes:** fence-blind runHelper + two-JSON-line persist park (run-8 dogfood) ([#140](https://github.com/zwrose/superheroes/issues/140)) ([a2eb441](https://github.com/zwrose/superheroes/commit/a2eb4413ab574de7e870c7fa98e98b9af959dcf8))
* **superheroes:** finish [#123](https://github.com/zwrose/superheroes/issues/123) unified layout migration for review-code ([#148](https://github.com/zwrose/superheroes/issues/148)) ([476d167](https://github.com/zwrose/superheroes/commit/476d1675d248265f4d7703dcce9ec92e87a6b58a))
* **superheroes:** five showrunner-spine defects from the 2026-07-02 live dogfood run ([#136](https://github.com/zwrose/superheroes/issues/136)) ([d248a29](https://github.com/zwrose/superheroes/commit/d248a295d6cb2eaa0cee08a4f83b58a7fc217e1a))
* **superheroes:** harden run_watch fail-soft + status accuracy ([#159](https://github.com/zwrose/superheroes/issues/159)) ([68a5297](https://github.com/zwrose/superheroes/commit/68a529744d24fc062792f23818c902680c670093))
* **superheroes:** harden showrunner leaf model governance ([#142](https://github.com/zwrose/superheroes/issues/142)) ([c6bb970](https://github.com/zwrose/superheroes/commit/c6bb970e278bf3ebf524abe1161d61f73f81f46d))
* **superheroes:** restore review-loop convergence levers ([#145](https://github.com/zwrose/superheroes/issues/145)) ([c1127b0](https://github.com/zwrose/superheroes/commit/c1127b08792aacc13c0ccfe0db435b8baffc455c))
* **superheroes:** stop fabricating verification receipts + remove dead build_progress_cli.py ([#139](https://github.com/zwrose/superheroes/issues/139)) ([9f29253](https://github.com/zwrose/superheroes/commit/9f29253ad0aff3ca543217d90f42d065e27a5c52))
* **superheroes:** Task-Id body parse + workhorse park lease release ([#147](https://github.com/zwrose/superheroes/issues/147)) ([0034454](https://github.com/zwrose/superheroes/commit/0034454ec3daae370312877d7de27cf75a3ce483))

## [0.4.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.3.0...superheroes-v0.4.0) (2026-07-02)


### Features

* **superheroes:** collapse showrunner haiku-courier surface to one leaf per stretch ([#127](https://github.com/zwrose/superheroes/issues/127)) ([e0fd8b0](https://github.com/zwrose/superheroes/commit/e0fd8b0654d7d29854f00a3c5326d97f9d49d3bd))
* **superheroes:** make the shared review-and-fix loop converge faster ([#125](https://github.com/zwrose/superheroes/issues/125)) ([#129](https://github.com/zwrose/superheroes/issues/129)) ([e3e7b0b](https://github.com/zwrose/superheroes/commit/e3e7b0bbe25ddf045462bb5f66bd211d9fb3a4c7))
* **superheroes:** onboard Codex and Cursor as per-role review and build engines ([#38](https://github.com/zwrose/superheroes/issues/38)) ([#128](https://github.com/zwrose/superheroes/issues/128)) ([10e7134](https://github.com/zwrose/superheroes/commit/10e7134e309514e16af1e740d6c7eb66d42891ce))
* **superheroes:** wire the native showrunner back-half — CI-fix loop, freshen, fence ([#120](https://github.com/zwrose/superheroes/issues/120)) ([#126](https://github.com/zwrose/superheroes/issues/126)) ([c174c28](https://github.com/zwrose/superheroes/commit/c174c2853c531ab4d8fd664a27513fbf5e3ca857))


### Bug Fixes

* **superheroes:** [#121](https://github.com/zwrose/superheroes/issues/121) calibration/storage hardening — confirm path, data-loss guards, store rename, unified-layout reconciliation ([#122](https://github.com/zwrose/superheroes/issues/122)) ([d14961f](https://github.com/zwrose/superheroes/commit/d14961f652aa9699f9a3272a67e925e79e76559f))

## [0.3.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.2.0...superheroes-v0.3.0) (2026-06-29)


### Features

* **superheroes:** add native test-pilot workflow phase ([#109](https://github.com/zwrose/superheroes/issues/109)) ([5a40dab](https://github.com/zwrose/superheroes/commit/5a40dab46658a92484d14d993aea2a80171b84e4))
* **superheroes:** code-execution-native showrunner spine ([#115](https://github.com/zwrose/superheroes/issues/115)) ([#114](https://github.com/zwrose/superheroes/issues/114)) ([f07787a](https://github.com/zwrose/superheroes/commit/f07787aeb42b10a06c664e2a41c8de1f06c8c684))
* **superheroes:** native front-half (plan & tasks phases) on the shared review-and-fix loop ([#88](https://github.com/zwrose/superheroes/issues/88)) ([#108](https://github.com/zwrose/superheroes/issues/108)) ([d7cfd06](https://github.com/zwrose/superheroes/commit/d7cfd06418ad5e8d79bf5b6dff1fde6645d95997))
* **superheroes:** native review-code panel + auto-fix loop ([#89](https://github.com/zwrose/superheroes/issues/89)) ([#106](https://github.com/zwrose/superheroes/issues/106)) ([cf60f5f](https://github.com/zwrose/superheroes/commit/cf60f5ff33b9940da44ed014cd24dc5eba8ef698))
* **superheroes:** native workhorse build phase ([#87](https://github.com/zwrose/superheroes/issues/87)) ([#107](https://github.com/zwrose/superheroes/issues/107)) ([3d4d834](https://github.com/zwrose/superheroes/commit/3d4d834a2ffcd7a979664e474bd6ac0c45bc9734))
* **superheroes:** review-crew + test-pilot honor the storage-mode registry (I2, [#79](https://github.com/zwrose/superheroes/issues/79)) ([#99](https://github.com/zwrose/superheroes/issues/99)) ([559866c](https://github.com/zwrose/superheroes/commit/559866cad7e31b40771745ec4e89e95f4fea6ac2))
* **superheroes:** shared core.md calibration brain + unified profile format ([#81](https://github.com/zwrose/superheroes/issues/81)) ([#113](https://github.com/zwrose/superheroes/issues/113)) ([64880e9](https://github.com/zwrose/superheroes/commit/64880e927f1b46c1d0d74bffb43707cbe5a2434f))
* **superheroes:** shared review-and-fix loop (extract-first, [#104](https://github.com/zwrose/superheroes/issues/104)) ([#105](https://github.com/zwrose/superheroes/issues/105)) ([155692f](https://github.com/zwrose/superheroes/commit/155692feb0922ba7b2764d7f83b1622d6da23910))
* **superheroes:** showrunner per-issue Workflow spine (thin slice) ([#103](https://github.com/zwrose/superheroes/issues/103)) ([4243fef](https://github.com/zwrose/superheroes/commit/4243fef46ef629405d661cfc8a15287839444a5a)), closes [#21](https://github.com/zwrose/superheroes/issues/21)
* **superheroes:** the-architect mode-aware definition-docs + doc-policy (I3) ([#101](https://github.com/zwrose/superheroes/issues/101)) ([f377732](https://github.com/zwrose/superheroes/commit/f377732c55527b4c01751e7d52311085e664df56))
* **superheroes:** unified superheroes:configure — set up, fix, view & tune ([#82](https://github.com/zwrose/superheroes/issues/82), [#83](https://github.com/zwrose/superheroes/issues/83)) ([#116](https://github.com/zwrose/superheroes/issues/116)) ([bc670eb](https://github.com/zwrose/superheroes/commit/bc670ebc4eecf5e7ec70705f5ad208e98f1b7fcb))


### Bug Fixes

* **superheroes:** scope workhorse enforcer to owner-role actions, not generic danger ([#117](https://github.com/zwrose/superheroes/issues/117)) ([d3ed088](https://github.com/zwrose/superheroes/commit/d3ed088b7a75210c50bbacf65744c8a48cd3519b))

## [0.2.0](https://github.com/zwrose/superheroes/compare/superheroes-v0.1.0...superheroes-v0.2.0) (2026-06-21)


### Features

* **superheroes:** fail-closed GitHub-access preflight at workhorse step 0 ([#26](https://github.com/zwrose/superheroes/issues/26)) ([#94](https://github.com/zwrose/superheroes/issues/94)) ([d498815](https://github.com/zwrose/superheroes/commit/d498815990a4675ce4b8462fbb81012906b5be1d))
* **superheroes:** front-load decision context across discovery + escalation, slim discovery's pre-spec gate ([#91](https://github.com/zwrose/superheroes/issues/91)) ([f940baa](https://github.com/zwrose/superheroes/commit/f940baadcfa8aaf894af53bc53036c482710a756))
* **superheroes:** inject session-context bootstrap on SessionStart ([#95](https://github.com/zwrose/superheroes/issues/95)) ([ec9daaf](https://github.com/zwrose/superheroes/commit/ec9daaff28122ce3cb17c7fe60b57ec6a4844166))
* **superheroes:** managed build-worktree lifecycle ([#77](https://github.com/zwrose/superheroes/issues/77)) ([#98](https://github.com/zwrose/superheroes/issues/98)) ([facddba](https://github.com/zwrose/superheroes/commit/facddba305376e6b25c8a08c7e3e283ae5cb4315))
* **superheroes:** reusable review-panel + loop-to-clean building block ([#86](https://github.com/zwrose/superheroes/issues/86)) ([#96](https://github.com/zwrose/superheroes/issues/96)) ([0ce63f7](https://github.com/zwrose/superheroes/commit/0ce63f7f7ab3a0aaef0f9443308e2c0209816215))
* **superheroes:** storage-mode registry, resolver & reconciler foundation (I1) ([#97](https://github.com/zwrose/superheroes/issues/97)) ([23b44e1](https://github.com/zwrose/superheroes/commit/23b44e16cdde0fabed23efed7394be361dd29007))

## 0.1.0 (2026-06-20)


### ⚠ BREAKING CHANGES

* **superheroes:** consolidate the band into one plugin ([#72](https://github.com/zwrose/superheroes/issues/72))

### Features

* **superheroes:** consolidate the band into one plugin ([#72](https://github.com/zwrose/superheroes/issues/72)) ([6a37479](https://github.com/zwrose/superheroes/commit/6a374793fecb67ae9f502b1e924ce933799a99f7))


### Bug Fixes

* **superheroes:** seed release-please baseline at 0.0.0 so the first release computes 0.1.0 ([#74](https://github.com/zwrose/superheroes/issues/74)) ([684f3d8](https://github.com/zwrose/superheroes/commit/684f3d8a18e687b70b94442075be46c5703c825b))

## Changelog — superheroes
